# Original HealthFerm production notebooks

**please cite: DOI**

This folder preserves the report-generation workflows used for the HealthFerm citizen-science project in all seven languages, plus a separate feedback-survey analysis and the original Dough-Pro system prompt. For a portable, executable example with bundled inputs, start with [the tutorials](../tutorials/README.md).

## Language pairs

Each HTML notebook generates one personalized report, controlled by its cell tagged `parameters` and the `identifier` variable. Its batch partner selects participants and invokes it repeatedly using papermill, then records output checks and PDF conversion commands.

| Language | Single-sample HTML | Batch / PDF |
| --- | --- | --- |
| English | [HTML notebook](1_reports_with_all_visuals_html_english_update.ipynb) | [Batch notebook](1_reports_batch_pdf_english.ipynb) |
| German | [HTML notebook](2_reports_with_all_visuals_html_german_update.ipynb) | [Batch notebook](2_reports_batch_pdf_german.ipynb) |
| Dutch | [HTML notebook](3_reports_with_all_visuals_html_dutch_update.ipynb) | [Batch notebook](3_reports_batch_pdf_dutch.ipynb) |
| Romanian | [HTML notebook](4_reports_with_all_visuals_html_romanian_update.ipynb) | [Batch notebook](4_reports_batch_pdf_romanian.ipynb) |
| Finnish | [HTML notebook](5_reports_with_all_visuals_html_finnish_update.ipynb) | [Batch notebook](5_reports_batch_pdf_finnish.ipynb) |
| French | [HTML notebook](6_reports_with_all_visuals_html_french_update.ipynb) | [Batch notebook](6_reports_batch_pdf_french.ipynb) |
| Italian | [HTML notebook](7_reports_with_all_visuals_html_italian_update.ipynb) | [Batch notebook](7_reports_batch_pdf_italian.ipynb) |

The [feedback-survey notebook](8_metadata_overview_distribution_plots_HF_feedback_survey.ipynb) analyzes survey responses about the reports and Dough-Pro. It is independent of report generation and depends on a separate survey export.

## Execution status and original environment

These notebooks retain their original code, paths, outputs and historical notes for traceability. They are **not a run-all demonstration** on a fresh clone. Their stored output does not certify a new successful execution. Added introductory annotations explain how to navigate each notebook; the portable tutorials and shared helpers implement the maintained reusable path.

The original notebooks identify the `qiime2-amplicon-2024.10` environment. Imports include QIIME 2, pandas, NumPy, SciPy, Matplotlib, Seaborn, GeoPandas, Shapely, contextily, Folium, Jinja2, papermill and openpyxl. Some QIIME taxonomy transformations are historical preprocessing rather than requirements for rendering from prepared tables. The repository's root `requirements.txt` supports the **portable tutorials**, not this full historical environment.

Before rerunning an original production notebook, resolve these actual dependencies in its code:

- Absolute `/Users/.../SourdoughFlow/.../LP5_LP7_integration/` working/input/output paths, including repeated `os.chdir` cells.
- External SILVA/UNITE `.qza` taxonomy artifacts and `taxa_mapping_16S_s.pkl` / `taxa_mapping_ITS_s.pkl` files. These are not bundled.
- Historical `20250306_dada_cleaned6_with_5_clusters.csv` references. The tutorial bundles a later `20250424_...` class table; do not silently substitute versions when reproducing a historical run.
- Separate abundance-table preprocessing, indicator objects created inside the notebook, and intermediate files assumed to exist from earlier analyses.
- Relative `assets/...` image URLs, language/hub output folders and browser-specific PDF paths. Original HTML is not automatically self-contained.
- Manually curated IDs, rerun lists, debug cells and, in Italian, additional participant-ID reconciliation workbooks. These are historical operational records, not generic defaults.

## How to follow an HTML notebook

1. **Parameters and input setup:** `identifier` selects one sample. Metadata supply names, language, practice measurements and lab results. Feature tables and class assignments must align by sample key, not row order.
2. **Historical data preparation:** code loads/renames taxonomy, normalizes or reorders marker tables and prepares distance/indicator objects. Some steps require external intermediates. When adapting prepared data, follow the tutorial's explicit loader instead.
3. **Location/practice/measurement figures:** nearest relatives use Bray–Curtis similarity; practice plots compare individual and cohort values; distributions contextualize pH, age and culturable abundance. CFU inputs are log10(CFU/g). Stored outputs may reflect earlier runs.
4. **Class summaries and composition figures:** bacterial/yeast profiles share a combined-community class. Thresholds, normalization and cohort choice are study-specific. Original calculations remain unchanged; the tutorial explicitly normalizes within markers, counts only taxon columns and retains rare taxa as Other. Use the tutorial for new adaptations.
5. **Rendering:** translated narrative and print CSS are embedded in the final large Jinja template cell. A context dictionary connects sample values and base64 figure strings to template fields. Plain metadata and generated HTML fragments must be handled appropriately when porting.

## How to follow a batch notebook

Load metadata → filter by language/hub → select identifiers → invoke the matching HTML notebook → check expected files → convert/review PDFs. Historical manual reruns and commented alternatives should be reviewed individually; running every cell can repeat work or target old folders. Inspect the executed notebook and fail the batch if any sample fails. Tutorial 02 provides this behavior and actual portable PDF conversion.

To make a new translated reusable report, first validate Tutorial 01, extract the chosen language's narrative into a separate template, translate its figure labels, and route it using an explicit language mapping. Keep parameters, input validation and output conventions shared. Validate long names, missing values and representative classes in HTML and PDF before scaling up.

## Dough-Pro

See [DOUGH_PRO.md](DOUGH_PRO.md) for the assistant's role, the authoritative [RTF system prompt](Dough-pro-system-prompt.rtf), a readable text copy and the additional knowledge files referenced by the original deployment. Report generation does not deploy or call the assistant.
