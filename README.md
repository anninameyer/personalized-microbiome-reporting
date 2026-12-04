# Personalized microbiome reporting

Generate personalized HealthFerm sourdough microbiome reports from prepared data. The tutorials provide a portable English workflow; the original production notebooks preserve all seven report languages.

**Citation:** publication DOI pending. To identify the exact materials used, record the repository commit.

## Start with a working report

Download and extract this repository, or clone it. Open a terminal in its root directory. Use **Python 3.10–3.12 (3.12 recommended)**; use `python3` if needed.

```bash
python -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate           # macOS/Linux
```

```powershell
.venv\Scripts\Activate.ps1          # Windows PowerShell
```

Install dependencies and register the notebook kernel:

```bash
python -m pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name healthferm-reporting --display-name "Python 3 (healthferm-reporting)"
python -m playwright install chromium
python -m jupyterlab
```

On Linux, use `python -m playwright install --with-deps chromium` if browser libraries are missing; this may require administrator privileges. Chromium is needed only for PDFs.

1. Open [Tutorial 01](tutorials/tutorial_01_reuse_workflow.ipynb), select **Python 3 (healthferm-reporting)**, and **Restart Kernel and Run All Cells**.
2. Open `tutorials/outputs/single/english/1efe0.html` in a browser.
3. Run [Tutorial 02](tutorials/tutorial_02_batch_generation_and_pdf_conversion.ipynb) with the same kernel. It generates two batch reports, provenance records and one-page A4 PDFs in `tutorials/outputs/batch/english/`.

For HTML only, set `convert_pdf = False` in Tutorial 02. Both tutorials run without QIIME 2 or a map key. Enter your own `carto_api_key` to add the original CARTO background; an empty key produces the projected map markers and legend without tiles. Core plotting versions are pinned to preserve the production layout; create a Python 3.12 environment if an existing environment uses Python 3.13 or newer.

## Repository guide

| Location | Contents |
| --- | --- |
| [Tutorial guide](tutorials/README.md) | Parameters, adaptation, outputs and troubleshooting. |
| [Input dictionary](tutorials/input_data/README.md) | File roles, sample keys, units and normalization. |
| [Report template](tutorials/templates/report_english.html.j2) | Original English wording, layout and print CSS. |
| [Shared helpers](tutorials/report_helpers.py) | Validation, asset embedding, provenance and PDF conversion. |
| [Production index](sourdough-production-notebooks/README.md) | Seven historical language workflows and the separate feedback-survey analysis. |
| [Dough-Pro archive](dough-pro-plugin/README.md) | Report-era GPT prompt, successor plugin 0.21.2, knowledge files and [demo video](https://bokulich-publications.github.io/personalized-microbiome-reporting/). |

## Reuse and scope

Follow the [adaptation guide](tutorials/README.md#adapting-the-workflow-to-your-own-project). Inputs are **preprocessed observations and existing class assignments**: this repository does not process sequencing reads or infer new classes. The English tutorial retains the production plotting blocks and HTML/CSS template. Historical notebooks depend on external inputs and local paths; use the tutorials for a fresh execution.

Code uses the [BSD 3-Clause license](LICENSE). Replace project branding, links and QR images when adapting reports. Generated reports, caches, environments and maintainer notes are excluded by `.gitignore`.
