# Run and adapt the reporting workflow

Install the environment using the [repository instructions](../README.md#start-with-a-working-report). Run each notebook with **Python 3 (healthferm-reporting)** using **Restart Kernel and Run All Cells**. Start Jupyter from the repository root or `tutorials/`; otherwise set `project_dir` to the absolute `tutorials/` directory.

| Notebook | Workflow | Default output |
| --- | --- | --- |
| [01: single report](tutorial_01_reuse_workflow.ipynb) | Validate inputs → select sample → six figures → HTML and provenance. | `outputs/single/english/1efe0.html` |
| [02: batch and PDF](tutorial_02_batch_generation_and_pdf_conversion.ipynb) | Select samples → execute 01 in fresh kernels → check HTML → print PDFs. | Two reports in `outputs/batch/english/` |

Tutorial 02 runs independently: it executes Tutorial 01 for each selected sample. The tutorials use prepared HealthFerm observations and existing five-class assignments. Sequencing analysis, taxonomy annotation, class inference and indicator analysis happen upstream.

## Parameters

Edit the tagged parameters cell before running.

| Parameter | Meaning |
| --- | --- |
| `identifier` (01) | Sample key; default `"1efe0"`. Preserve leading zeroes. |
| `project_dir` | Tutorial directory; `None` discovers it from the working directory. |
| `input_dir`, `asset_dir` | Input/PNG directories; `None` uses bundled folders. |
| `output_dir` | Output root; defaults to `outputs/single` (01) or `outputs/batch` (02). Reports go into `english/`. |
| `language`, `hub` (02) | Select metadata rows; only `"English"` is supported. `hub=None` includes all sites. |
| `max_reports` (02) | Default `2`; `None` selects the complete group. |
| `convert_pdf` (02) | `False` skips PDF conversion. |
| `carto_api_key` | Your CARTO key; empty runs without background tiles. |
| `basemap_path` | Optional local raster/NPZ background; `None` uses the asset cache if present, otherwise online tiles with your key. |
| `chromium_executable` (02) | Optional absolute path to compatible Chrome/Chromium. |

Use quoted absolute paths for overrides; on Windows, use raw strings such as `r"C:\Users\YourName\my-inputs"`. Relative filenames in [input_files.json](input_files.json) resolve against `input_dir`; the manifest itself stays in `project_dir`.

## Production fidelity

The English [template](templates/report_english.html.j2) is extracted verbatim from production. Plot cells retain the original calculations, dimensions, labels and colors:

| Panel | Method |
| --- | --- |
| A: relatives | Bray–Curtis on stored combined features; six closest samples; EPSG:3857 map. |
| B: practices | Per-axis scaling against cohort and same-flour medians. |
| C/D: measurements | Original shaded pH, age and log10(CFU/g) distribution strips, including filling/clipping conventions. |
| E/F: composition | Class-mean thresholds 0.00608 (bacteria) / 0.0045 (yeasts), retained-taxa normalization and original legends. |

Class summaries preserve production thresholds, averaging and rounding on the stored combined table. The manifest selects the **March class table**; the April alternative changes assignments. See the [input dictionary](input_data/README.md) for weighting, units and missing-data handling. Exact historical reproduction also depends on input versions, fonts and browser environment.

## Adapting the workflow to your own project

1. **Run the bundled example.** Inspect the HTML/PDF and verify its sample key, name and class against the inputs.
2. **Export your data to the [documented schema](input_data/README.md).** Match unique string keys across both workbooks, both feature tables and class assignments. Map your filenames in `input_files.json`. Start by changing one name in a copied workbook and confirming the report changes.
3. **Define the reference cohort and calculations.** Filter inputs consistently. Review marker weighting, class assignments, thresholds and missing-data conventions. CFU inputs are already log10(CFU/g). A single-marker study or different class count requires changes to validation, figures, indicators and narrative together.
4. **Edit the report.** Update the template, figure labels, units, [branding assets](assets/README.md), URLs and QR destination. Plain metadata are escaped; reserve `| safe` for deliberately constructed HTML containing escaped data. Replace HealthFerm-specific interpretations with claims supported by your study.
5. **Validate, then scale.** Generate two reports, inspect representative names/classes and missing values, then increase `max_reports`. A PDF page-count check cannot detect every overlap or clipping issue. Reruns replace files for the same IDs; use a new output directory to preserve earlier runs.
6. **Add translations separately.** Port text and figure labels from the [seven production workflows](../sourdough-production-notebooks/README.md), validate layout, and add an explicit language/template mapping.

## Outputs and provenance

Generated files are ignored by Git:

```text
outputs/
  single/english/<sample_id>.html
  single/english/<sample_id>.provenance.json
  batch/english/<sample_id>.html
  batch/english/<sample_id>.provenance.json
  batch/english/<sample_id>.pdf
  batch/batch_status.json
  batch/executed_notebooks/report_<sample_id>.ipynb
```

HTML embeds figures and static images. Provenance records the sample, package versions and SHA-256 hashes of inputs, notebook, helper code, template and assets. A supplied local map background is also hashed; online tiles are not archived.

Batch status records notebook-generation attempts; failures retain tracebacks and make the batch fail. Subsequent output and PDF checks raise errors separately. Completion is checked against the requested IDs, including when a batch is limited to two samples.

## Map background

Enter your own key in `carto_api_key` to request **CartoDB.PositronNoLabels** tiles. An empty key makes no tile requests; the map keeps its projection, dimensions, markers and legend. Rejected keys or failed downloads fall back to the same point-only map with a notebook notice.

Keys entered as literals are saved in notebooks and batch execution records. Clear them before sharing. No key or background snapshot is bundled. For offline use, provide a local background covering the cohort; NPZ snapshots require `image`, `extent` (left/right/bottom/top in EPSG:3857) and `attribution`. See [asset details](assets/README.md).

## Troubleshooting

| Symptom | Resolution |
| --- | --- |
| Missing kernel | Activate the environment and repeat kernel registration from the root README. |
| Cannot find helpers or inputs | Check `project_dir`, directory overrides and the manifest; extract the complete repository. |
| Duplicate/missing IDs or invalid abundances | Match unique text keys; export finite nonnegative fractions, distance rows summing to 1, and both annotated marker blocks. |
| Unsupported classes/language | This tutorial expects classes 1–5 and renders English. Adapt validation and report content together. |
| Map has no background | Expected without a key. Supply your key or a local background; inspect the notebook notice if loading fails. |
| Browser missing | Run `python -m playwright install chromium`; on Linux, use `--with-deps` for missing system libraries. |
| Multiple PDF pages | Inspect HTML and adjust long text, CSS or figures; conversion rejects this result. |
| Empty selection or failed batch | Check language/hub filters, `batch_status.json` and executed notebooks. Fix the cause and rerun. |
