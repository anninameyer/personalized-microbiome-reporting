# Original production notebooks

Historical HealthFerm workflows for seven report languages and a separate feedback-survey analysis. Use the [portable tutorials](../tutorials/README.md) for a fresh execution with bundled inputs.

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

The [feedback-survey notebook](8_metadata_overview_distribution_plots_HF_feedback_survey.ipynb) analyzes participant feedback using a separate, unbundled survey export. It is independent of report generation.

## Reproduction limits

These notebooks preserve original code, paths, saved outputs and operational notes. They require adaptation before execution on another machine; stored output does not establish a new successful run. The root `requirements.txt` supports the tutorials, not the full historical environment.

The original environment is `qiime2-amplicon-2024.10`, with plotting/geospatial libraries, Jinja2, papermill and openpyxl. Resolve these dependencies before rerunning:

- Absolute `/Users/.../SourdoughFlow/.../LP5_LP7_integration/` paths and repeated working-directory changes.
- External SILVA/UNITE taxonomy artifacts, taxonomy mapping pickles and preprocessing intermediates; these are not bundled.
- Versioned inputs: the tutorial manifest selects the original March class table. The bundled April alternative changes assignments.
- Relative image paths, language/hub output folders, PDF browser paths, manual rerun lists and Italian participant-ID reconciliation workbooks.

## Reading and adapting

HTML notebooks follow sample selection → data preparation → location/practice/measurement figures → class summaries/composition → translated Jinja template. Match sample keys across files. CFU inputs are log10(CFU/g); the [input dictionary](../tutorials/input_data/README.md) explains marker weighting and missing-data handling.

Batch notebooks filter metadata by language/hub and invoke the matching HTML notebook using papermill. Review manual selections and commented PDF commands before execution; Tutorial 02 provides portable execution, failure records and PDF conversion.

For a reusable translation, first validate Tutorial 01, then port the selected production template and figure labels. Set the HTML language attribute, add an explicit template mapping, and inspect long text in PDF before batching.
