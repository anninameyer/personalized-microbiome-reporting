# Personalized microbiome reporting

A computational workflow for returning personalized HealthFerm sourdough microbiome results to citizen-science participants, with a detailed tutorial for adapting the reports to another project or dataset.

**please cite: DOI**

The DOI placeholder will be replaced when the preprint is available.

## Start with a working report

Download this repository (GitHub **Code → Download ZIP**, then extract it), or clone it. Open a terminal in the repository directory. Use Python 3.10–3.12 (3.12 recommended) (`python3` if your system does not provide a `python` command):

```bash
python -m venv .venv
```

Activate the environment on macOS/Linux:

```bash
source .venv/bin/activate
```

Or in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

The plotting packages are pinned to the original production versions. If you previously created a Python 3.13 environment, create a new environment using Python 3.12 before continuing.

Then install the packages, register the notebook kernel, and install the PDF browser:

```bash
python -m pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name healthferm-reporting --display-name "Python 3 (healthferm-reporting)"
python -m playwright install chromium
```

On Linux, missing browser system libraries can be installed with `python -m playwright install --with-deps chromium` (may require administrator privileges). HTML generation needs no browser installation, QIIME 2 environment or chatbot account. To include the original CARTO background, enter your own key in the notebook’s `carto_api_key` parameter. Leaving it empty runs the complete tutorial with the original projected point plot, markers and legend, without background tiles; the notebook prints an explanatory notice.

Launch Jupyter:

```bash
python -m jupyterlab
```

Open [Tutorial 01](tutorials/tutorial_01_reuse_workflow.ipynb), select **Python 3 (healthferm-reporting)** and run all cells. Then open [Tutorial 02](tutorials/tutorial_02_batch_generation_and_pdf_conversion.ipynb), select the same kernel and run all cells to generate two batch reports and their PDFs. Tutorial 02 runs the single-report notebook automatically for each selected sample.

Open `tutorials/outputs/single/english/4fed9.html` in a browser. Batch HTML, PDFs and provenance records are in `tutorials/outputs/batch/english/`, with executed sample notebooks in `tutorials/outputs/batch/executed_notebooks/`. Each PDF should be one A4 page. For HTML only, set `convert_pdf = False` in Tutorial 02's parameters cell.

## Where things live

| Location | Purpose |
| --- | --- |
| [Tutorial guide](tutorials/README.md) | Walkthrough, customization, output conventions and troubleshooting. |
| [Tutorial 01](tutorials/tutorial_01_reuse_workflow.ipynb) | Complete portable English report: inputs → validation → six figures → HTML. |
| [Tutorial 02](tutorials/tutorial_02_batch_generation_and_pdf_conversion.ipynb) | Metadata selection → batch execution → output checks → actual PDF conversion. |
| [Input dictionary](tutorials/input_data/README.md) | File roles, sample keys, units, normalization and adaptation examples. |
| [Report template](tutorials/templates/report_english.html.j2) | Editable report wording, layout, links and print CSS. |
| [Shared helpers](tutorials/report_helpers.py) | Input validation, class summaries, asset embedding, provenance and PDF conversion. |
| [Production index](sourdough-production-notebooks/README.md) | Original HTML and batch/PDF notebooks for English, German, Dutch, Romanian, Finnish, French and Italian. |
| [Dough-Pro documentation](sourdough-production-notebooks/DOUGH_PRO.md) | Original system prompt, referenced knowledge files and reuse guidance. |

The production notebooks preserve the project-specific workflows and translated reports. They depend on historical paths, upstream files and hand-curated selections; consult their index and annotations before using them. The tutorials provide the portable execution path with bundled inputs. The separate feedback-survey notebook is an analysis, not a report-generation step.

## Reuse

Start with [the adaptation guide](tutorials/README.md#adapting-the-workflow-to-your-own-project). The workflow consumes **preprocessed** microbiome tables and existing class assignments; it does not process sequencing reads or infer new community classes. The English tutorial retains the original production plotting code and exact HTML/CSS template. Core plotting dependency versions are pinned to the original environment to preserve sizing and text placement. The seven translated production workflows are separate from the tutorials and retain their historical dependencies.

[requirements.txt](requirements.txt) lists the packages needed to run the tutorials. The notebooks check input compatibility and generated outputs as part of execution.

Code is distributed under the [BSD 3-Clause license](LICENSE). HealthFerm, ETH and partner branding and Dough-Pro links identify the original project; replace them when adapting a report for another project.
