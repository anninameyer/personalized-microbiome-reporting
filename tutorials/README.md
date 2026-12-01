# Run, understand and adapt the reporting workflow

**please cite: DOI**

These tutorials turn prepared HealthFerm observations into complete English sourdough microbiome reports. Begin with the [repository installation instructions](../README.md#start-with-a-working-report).

## The two notebooks

| Notebook | What to learn | Default output |
| --- | --- | --- |
| [01: single report](tutorial_01_reuse_workflow.ipynb) | Validate inputs, select one sample, generate six figures and render HTML. | `outputs/single/english/4fed9.html` and `.provenance.json`. |
| [02: batch and PDF](tutorial_02_batch_generation_and_pdf_conversion.ipynb) | Select samples, execute 01 repeatedly, check results and print PDFs. | Two reports in `outputs/batch/english/`, executed notebooks and `batch_status.json`. |

Run cells in order in a fresh **Python 3 (healthferm-reporting)** kernel. Both notebooks can start at the repository root or `tutorials/`. If starting elsewhere, set `project_dir` to the absolute `tutorials/` directory. The downloaded repository can have any folder name.

Launch Jupyter from the repository root:

```bash
python -m jupyterlab
```

Open Tutorial 01 and choose **Restart Kernel and Run All Cells**. Open the generated HTML, then run Tutorial 02 in the same way to generate two batch reports and PDFs. Tutorial 02 executes Tutorial 01 automatically for each selected sample.

Customize the parameters cell at the top of each notebook before rerunning:

| Parameter | Use |
| --- | --- |
| `identifier` (Tutorial 01) | Choose a sample, e.g. `"0180e"`. |
| `input_dir`, `asset_dir` | Use your own input data or PNG assets; `None` selects the bundled folders. |
| `output_dir` | Choose an output directory; `None` uses the default for that notebook. |
| `max_reports` (Tutorial 02) | Default `2`; use `None` for the complete selected group. |
| `hub` (Tutorial 02) | Restrict selection to one site/delivery group. |
| `convert_pdf` (Tutorial 02) | Set `False` for HTML only. |
| `chromium_executable` (Tutorial 02) | Optional absolute path to an existing compatible Chrome/Chromium. |

Use quoted absolute paths for directory overrides, including paths containing spaces. On Windows use a raw string such as `r"C:\Users\YourName\my-inputs"`. Batch selection is independent of Tutorial 01's `identifier`.

## What happens where

| Tutorial 01 stage | Inputs and method | Outputs used next |
| --- | --- | --- |
| Parameters/setup | Choose sample and input/asset/output directories; no author-specific absolute paths. | `PROJECT_DIR`, `INPUT_DIR`, `ASSET_DIR`, `OUTPUT_DIR`. |
| Input validation | `input_files.json` maps file roles to names; shared loader checks schema, values, IDs, marker coverage and classes. Extra metadata rows are excluded. | `data` (practices), `data1` (names, with original lab values copied from `data`), `combined_features`, `combined_both`, `md`. |
| Selection | Match one sample key across inputs; prepare grammatical name variants. | `chosen_sample`, `sourdough_name*`, `sample_cluster`. |
| Figure A | Bray–Curtis on stored combined features; choose six closest samples; plot available coordinates offline. | `fig_base64`. |
| Figure B | Compare practice values with cohort/same-flour medians using per-axis scaling. | `fig_base65`. |
| Figures C/D | Histograms of pH, age and log10 CFU/g; missing personal values explicitly labeled. | `fig_base67`, `fig_base68`. |
| Class summaries | Count taxa only, dominant ≥5%, supporting >0 and <5%, using within-marker proportions. Average within classes and round each category. Load supplied indicators. | Class count series and indicator text. |
| Figures E/F | Class means plus personal profile for bacteria/yeasts, up to 12 named taxa and remaining taxa grouped as Other. | `fig_base69`, `fig_base70`, escaped top-taxa HTML. |
| Rendering | Context dictionary → Jinja template; embed PNGs; write UTF-8 HTML and provenance. | `<sample_id>.html`, `<sample_id>.provenance.json`. |

The template retains the HealthFerm content areas in a simplified A4 grid, with explicit figure captions and class-summary definitions. The tutorial uses an offline coordinate plot, explicit missing values and clarified taxa summaries. It is an adaptation, not a byte-for-byte reproduction of distributed reports. In particular, the stored distance weights are preserved, while the annotated profiles are normalized **within each marker** for percentages and thresholds. See the [input dictionary](input_data/README.md).

Tutorial 02 validates the same cohort, filters by `language` and optionally `hub`, limits selection using `max_reports`, and executes Tutorial 01 in a fresh kernel per sample. Failures retain tracebacks in executed notebooks and appear in `batch_status.json`; any failed attempt makes the batch fail. Checking exactly the requested IDs avoids expecting the entire cohort after only generating two examples.

PDF conversion is executable Python using Playwright's local Chromium. It waits for images/fonts, checks panel overflow, prints with backgrounds and CSS page size, and uses pypdf to verify one A4 page. The helper uses a worker thread so it also works inside Jupyter's event loop. Visually inspect representative PDFs too: page count alone cannot detect all overlap or clipping.

## Adapting the workflow to your own project

1. **Run the bundled example unchanged.** Inspect the HTML/PDF and match the sample ID with metadata. Keep a working reference copy.
2. **Make a controlled edit.** Copy `input_data/` outside the repository, set `input_dir` to its absolute path, change one name in the language/name workbook, and rerun that ID. Confirm the report changes. Keep sample keys as strings, especially those with leading zeroes.
3. **Prepare your own cohort.** Write an adapter exporting your data to the [documented schema](input_data/README.md). Translate your column names once in this adapter rather than throughout the plot cells. You only need the documented metadata fields. All feature samples require one matching row in both metadata files and the class CSV.
4. **Map filenames.** Edit `input_files.json` in your copy of the tutorial project to match your exports. Relative manifest paths resolve against `input_dir`. The historical supplementary tables are not required. Combined distance rows must sum to 1; annotated columns need the marker suffixes and a positive total for each marker. The loader normalizes each annotated marker block for composition and counts.
5. **Define your reference population.** All validated microbiome samples contribute to cohort statistics and nearest relatives. If a subset is scientifically appropriate, filter all files consistently before loading. This example uses both markers and five existing classes; assigning new samples to classes is an upstream decision. Different class counts or a single-marker study require coordinated changes to validation, figures, indicators and narrative.
6. **Adapt calculations and labels.** Change practice variables/units together in the notebook and `RADAR_COLUMNS` in `report_helpers.py`. CFU inputs must be log10(CFU/g). Review missing-data policies, the 5% count threshold, 0.5% display threshold and 12-taxon legend limit. Replace the coordinate panel if locations are irrelevant. Add a panel by encoding a figure, adding its key to `context` and referencing that key in the template.
7. **Rewrite the report.** Edit `templates/report_english.html.j2`: study name, interpretation, labels, URLs, QR destination and print CSS. Replace PNGs in `assets/` and update references as needed. Review all HealthFerm-specific claims and class descriptions for your study. Plain metadata are escaped; use `| safe` only for HTML deliberately built from escaped data.
8. **Add a language after validating English.** The seven [production HTML notebooks](../sourdough-production-notebooks/README.md) contain translated text and figure labels. Port both into your portable workflow, set the HTML `lang` attribute and add an explicit language-to-template mapping. Tutorial 02 currently rejects non-English batches to prevent mislabeled English reports. Check longer translated text in PDF before batching.
9. **Scale deliberately.** Select metadata filters, generate two reports, review them, then set `max_reports=None` for the full group. Check status records, executed notebooks and HTML/PDF/provenance outputs. Reruns replace files for the same IDs, so choose a new output directory to preserve a previous run.
10. **Adapt Dough-Pro separately if desired.** Its [documentation](../sourdough-production-notebooks/DOUGH_PRO.md) identifies the prompt and additional referenced knowledge. Generation makes no AI calls. Replace the QR code and assistant links if deploying your own assistant.

## Inputs, assets and outputs

The [input dictionary](input_data/README.md) documents all bundled files and units; [asset documentation](assets/README.md) maps images to their uses. The bundled dataset contains prepared HealthFerm observations, not random synthetic values. Additional metadata columns are unused by the tutorial.

Generated artifacts are ignored by Git:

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

Tutorial 01's `output_dir` is the single-report root; Tutorial 02's is the batch root. Each writes reports into an `english/` subfolder. Self-contained HTML can be moved without an assets folder. Provenance records sample, package versions and SHA-256 hashes of input files, notebook, helper code, template and assets; it does not embed the source tables.

## Troubleshooting

| Symptom | Resolution |
| --- | --- |
| `No such kernel: healthferm-reporting` | Activate the environment and rerun the kernel-registration command. Launch Jupyter from this environment. |
| Cannot find `report_helpers.py` | Start from the repository root or `tutorials/`, or set `project_dir` to the absolute tutorial directory. |
| Missing file/asset | Extract the whole repository; check the manifest and directory parameters. |
| Duplicate/missing IDs | Correct the adapter. Match by unique sample keys, never positional row order. |
| Invalid marker/abundance input | Export finite nonnegative fractions, normalize combined distance rows to 1, preserve suffixes and ensure both marker blocks are present. |
| Unsupported classes | This template expects all classes 1–5. Adapt validation, figures and narrative together. |
| Playwright executable missing | Run `python -m playwright install chromium` using the active environment; optionally supply `chromium_executable`. |
| Missing Linux browser libraries | Use `python -m playwright install --with-deps chromium`. |
| More than one PDF page | Inspect the HTML; long names, changed fonts/text or extra taxa can overflow. Adjust CSS/figure sizes and review again. Conversion fails visibly instead of accepting this result. |
| No samples selected | Check language/hub spelling and availability of microbiome inputs. |
| Batch error | Inspect `batch_status.json` and the failed executed notebook, fix the cause and rerun. Old files do not make a failed run successful. |

