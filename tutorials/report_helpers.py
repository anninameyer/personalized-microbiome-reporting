"""Small, reusable I/O and validation helpers; scientific plots stay in Tutorial 01."""

from pathlib import Path
import base64
import hashlib
import importlib.metadata
import json
import re
import sys

import numpy as np
import pandas as pd
from jinja2 import Environment, FileSystemLoader, StrictUndefined


RADAR_COLUMNS = [
    "r_temp_feeding", "r_temp_storage", "r_time_feeding", "dough_yield",
    "r_dough_size_feeding", "r_backslop_freq", "r_ph_value_citizen",
    "r_bread_ph", "bread_density",
]
NUMERIC_COLUMNS = ["latitude", "longitude", "pH_laboratory", "cfu_lab",
                   "cfu_yeasts", "dough_age", *RADAR_COLUMNS]


def normalize_ids(values, label):
    """Keep leading zeroes and reject ambiguous sample keys before joining."""
    series = pd.Series(values, dtype="string").str.strip()
    if series.isna().any() or series.eq("").any():
        raise ValueError(f"{label}: sample IDs must not be missing or blank.")
    if series.duplicated().any():
        duplicates = series[series.duplicated()].tolist()[:5]
        raise ValueError(f"{label}: duplicate sample IDs: {duplicates}")
    return series.astype(str).tolist()


def safe_identifier(identifier):
    value = str(identifier).strip()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", value):
        raise ValueError("identifier must contain only letters, digits, '_' or '-'.")
    return value


def require_columns(frame, columns, label):
    missing = sorted(set(columns) - set(frame.columns))
    if missing:
        raise ValueError(f"{label}: missing required columns: {missing}")


def validate_abundances(table, label):
    if table.empty or table.columns.duplicated().any():
        raise ValueError(f"{label}: expected a nonempty table with unique feature names.")
    try:
        table = table.apply(pd.to_numeric, errors="raise")
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label}: abundances must be numeric.") from exc
    if not np.isfinite(table.to_numpy()).all() or (table < 0).any().any():
        raise ValueError(f"{label}: abundances must be finite and nonnegative.")
    if (table.sum(axis=1) <= 0).any():
        raise ValueError(f"{label}: every sample must have a positive row total.")
    return table


def load_inputs(input_dir, manifest_path):
    """Load report-ready inputs and validate schema, units, and sample alignment.

    Returns metadata, translated metadata, distance features, annotated features,
    cluster assignments, aligned sample IDs, and resolved source paths.
    Metadata may contain additional samples; all microbiome samples must have
    both metadata rows and a class. Extra metadata rows are explicitly excluded.
    """
    files = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    paths = {key: Path(input_dir) / name for key, name in files.items()}
    required = {"metadata", "language_metadata", "distance_features",
                "annotated_features", "clusters", "positive_indicators",
                "negative_indicators"}
    if required - paths.keys():
        raise ValueError(f"Input manifest is missing keys: {sorted(required - paths.keys())}")
    for path in paths.values():
        if not path.is_file():
            raise FileNotFoundError(f"Missing input file: {path}")

    data = pd.read_excel(paths["metadata"], dtype={"sample_id": str})
    data1 = pd.read_excel(paths["language_metadata"], dtype={"sample_id": str})
    for label, frame in [("metadata", data), ("language_metadata", data1)]:
        require_columns(frame, ["sample_id"], label)
        frame["sample_id"] = normalize_ids(frame["sample_id"], label)
    require_columns(data, ["r_flour_type", "p_name_sourdough", *NUMERIC_COLUMNS], "metadata")
    require_columns(data1, ["hub", "language", "p_name_sourdough", "r_flour_type_lang"],
                    "language_metadata")
    # Missing measurements remain NaN. Never substitute a cohort mean for a
    # participant's unmeasured value. Non-numeric strings are schema errors.
    for label, frame in [("metadata", data)]:
        for column in NUMERIC_COLUMNS:
            try:
                frame[column] = pd.to_numeric(frame[column], errors="raise")
            except (ValueError, TypeError) as exc:
                raise ValueError(f"{label}.{column}: expected numeric values or empty cells.") from exc
            present = frame[column].dropna()
            if not np.isfinite(present).all():
                raise ValueError(f"{label}.{column}: infinite values are invalid.")

    tables = {}
    for key in ["distance_features", "annotated_features", "clusters"]:
        # pandas may still infer a numeric index with index_col=0 + dtype=str.
        # Read the ID as an ordinary string column before making it the index.
        table = pd.read_csv(paths[key], dtype=str)
        table = table.set_index(table.columns[0])
        table.index = normalize_ids(table.index, key)
        tables[key] = table
    features = validate_abundances(tables["distance_features"], "distance_features")
    annotated = validate_abundances(tables["annotated_features"], "annotated_features")
    if set(features.index) != set(annotated.index):
        raise ValueError("Distance and annotated feature tables must contain the same sample IDs.")
    for marker in ["16S", "ITS"]:
        block = annotated.loc[:, annotated.columns.str.endswith(f" ({marker})")]
        if block.empty or (block.sum(axis=1) <= 0).any():
            raise ValueError(f"annotated_features: every sample needs a positive {marker} block.")
        # Historical combined inputs sum to 1, with variable marker totals.
        # Within-marker proportions are needed for composition and 5% counts.
        annotated.loc[:, block.columns] = block.div(block.sum(axis=1), axis=0)
    if not annotated.columns.str.endswith((" (16S)", " (ITS)")).all():
        raise ValueError("Annotated feature names must end in ' (16S)' or ' (ITS)'.")
    if not np.allclose(features.sum(axis=1), 1, atol=1e-5):
        raise ValueError("distance_features: combined relative-abundance rows must sum to 1.")

    md = tables["clusters"]
    require_columns(md, ["cluster"], "clusters")
    md["cluster"] = pd.to_numeric(md["cluster"], errors="raise")
    if md["cluster"].isna().any() or not md["cluster"].isin(range(1, 6)).all():
        raise ValueError("clusters: this HealthFerm template requires integer classes 1 to 5.")
    md["cluster"] = md["cluster"].astype(int)
    ids = features.index
    for label, available in [("metadata", data.sample_id),
                             ("language_metadata", data1.sample_id), ("clusters", md.index)]:
        missing = sorted(set(ids) - set(available))
        if missing:
            raise ValueError(f"{label}: missing microbiome samples: {missing[:10]}")
    data = data.set_index("sample_id").loc[ids].reset_index(names="sample_id")
    data1 = data1.set_index("sample_id").loc[ids].reset_index(names="sample_id")
    # The historical language workbook already contains mean-filled laboratory
    # values. Use original measurements from the primary metadata instead, so
    # an unmeasured sample is never presented with an imputed personal result.
    for column in ["pH_laboratory", "cfu_lab", "cfu_yeasts", "dough_age"]:
        data1[column] = data[column]
    annotated, md = annotated.loc[ids], md.loc[ids]
    if set(md.cluster) != set(range(1, 6)):
        raise ValueError("The five-class example needs at least one sample in every class (1–5).")
    return data, data1, features, annotated, md, set(ids), paths


def class_taxa_counts(features, classes, marker):
    """Count only taxa, then average counts per class (≥5% vs 0–5%)."""
    taxa = features.loc[:, features.columns.str.endswith(f" ({marker})")]
    high = taxa.ge(0.05).sum(axis=1).groupby(classes).mean().round().astype(int)
    low = (taxa.gt(0) & taxa.lt(0.05)).sum(axis=1).groupby(classes).mean().round().astype(int)
    return high, low, high + low


def render_report(template_dir, context, asset_dir):
    """Autoescape metadata; embed images and the background for portable HTML."""
    env = Environment(loader=FileSystemLoader(template_dir),
                      autoescape=True, undefined=StrictUndefined)
    html = env.get_template("report_english.html.j2").render(context)

    def embed(match):
        path = Path(asset_dir) / match.group(1)
        if not path.is_file():
            raise FileNotFoundError(f"Missing report asset: {path}")
        return "data:image/png;base64," + base64.b64encode(path.read_bytes()).decode("ascii")

    return re.sub(r"assets/([A-Za-z0-9_.-]+\.png)", embed, html)


def write_provenance(path, identifier, input_paths, template_path, asset_dir):
    """Record inputs and dependency versions alongside each generated report."""
    sources = {**input_paths, "template": Path(template_path)}
    sources.update({f"asset:{p.name}": p for p in sorted(Path(asset_dir).glob("*.png"))})
    packages = ["numpy", "pandas", "scipy", "matplotlib", "seaborn", "Jinja2",
                "openpyxl", "papermill", "playwright", "pypdf"]
    record = {
        "identifier": identifier, "language": "English", "python": sys.version,
        "packages": {name: importlib.metadata.version(name) for name in packages},
        "inputs": {key: {"file": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()}
                   for key, p in sources.items()},
    }
    Path(path).write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")


def convert_reports_to_pdf(html_paths, executable_path=None):
    """Print local HTML; fail for broken images, panel overflow or non-A4 output.

    Run outside an asyncio event loop (normal Python or a papermill kernel).
    Jupyter's loop is handled by using a separate worker thread.
    """
    from concurrent.futures import ThreadPoolExecutor
    from playwright.sync_api import sync_playwright
    from pypdf import PdfReader

    def convert():
        results = []
        with sync_playwright() as playwright:
            options = {"executable_path": str(executable_path)} if executable_path else {}
            with playwright.chromium.launch(**options) as browser:
                page = browser.new_page()
                for source in map(Path, html_paths):
                    if not source.is_file():
                        raise FileNotFoundError(source)
                    page.goto(source.resolve().as_uri(), wait_until="load")
                    page.evaluate("document.fonts.ready")
                    broken = page.locator("img").evaluate_all(
                        "images => images.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.alt)"
                    )
                    if broken:
                        raise ValueError(f"{source.name}: broken report images: {broken}")
                    overflowing = page.locator(".panel").evaluate_all(
                        "panels => panels.filter(p => p.scrollHeight > p.clientHeight + 2 || "
                        "p.scrollWidth > p.clientWidth + 2).map(p => "
                        "p.querySelector('h2')?.textContent.trim() || 'report panel')"
                    )
                    if overflowing:
                        raise ValueError(f"{source.name}: content overflows panel(s): {overflowing}. "
                                         "Shorten text or adjust the template before printing.")
                    target = source.with_suffix(".pdf")
                    page.pdf(path=str(target), format="A4", print_background=True,
                             prefer_css_page_size=True, display_header_footer=False)
                    reader = PdfReader(target)
                    if len(reader.pages) != 1:
                        raise ValueError(f"{target.name}: expected one A4 page, got {len(reader.pages)}.")
                    width, height = map(float, (reader.pages[0].mediabox.width,
                                               reader.pages[0].mediabox.height))
                    if abs(width - 595.28) > 2 or abs(height - 841.89) > 2:
                        raise ValueError(f"{target.name}: unexpected page size {width} × {height} points.")
                    results.append(target)
        return results

    with ThreadPoolExecutor(max_workers=1) as executor:
        return executor.submit(convert).result()
