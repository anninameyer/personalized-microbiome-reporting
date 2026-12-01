# Dough-Pro: prompt and report integration

**please cite: DOI**

Dough-Pro is the optional assistant linked from the original HealthFerm sourdough reports. It supports interpretation of report figures, fermentation practices, bacterial/yeast compositions and community classes. Report generation is deterministic Python/Jinja code; it makes no AI API calls and requires no chatbot account.

## Source of the instructions

[Dough-pro-system-prompt.rtf](Dough-pro-system-prompt.rtf) is the authoritative original system prompt. [Dough-pro-system-prompt.txt](Dough-pro-system-prompt.txt) is a plain UTF-8 copy for reading, searching and adapting. The copy preserves the original wording. If editing the original, update the text copy too; on macOS it can be regenerated with:

```bash
textutil -convert txt -stdout sourdough-production-notebooks/Dough-pro-system-prompt.rtf > sourdough-production-notebooks/Dough-pro-system-prompt.txt
```

The prompt describes language selection, an introductory participation/data-use statement, tone, report interpretation, class-specific explanations, use of evidence and feedback-survey links. Its claims and external-service wording record the original deployment; review them when deploying your own assistant. This file is reference material, not an instruction for running the repository.

## Referenced knowledge is separate from the prompt

The original prompt refers to example PDFs spanning the available languages and five classes, indicator JSON files, and `Figure_interpretation_reports.docx`. The repository does **not** contain the original uploaded example-PDF collection or that Word document. The tutorial's annotations explain its implemented figure calculations; generated tutorial PDFs are English examples, not the full historical assistant knowledge collection.

The positive/negative indicator JSONs are available under [tutorials/input_data](../tutorials/input_data/README.md). The prompt calls one file `negative_indicators_by_cluster.json`; the bundled filename is **`negative_indicator_taxa_by_cluster.json`**. Use the actual name and update references in your adapted prompt.

Providing the prompt alone does not reproduce the original assistant deployment, its attached knowledge, settings or responses. No assistant configuration, model choice, credentials or deployment automation is included.

## Reuse with a new project

Copy and adapt the instructions to your study's audience, languages, measurements, class definitions and evidence. Supply appropriate example reports and explanations as separate knowledge resources. Update participant-facing statements, study/feedback links and referenced filenames for your deployment. Do not present example samples as an individual user's results; the original prompt explicitly distinguishes them.

Update both the clickable assistant URLs in the report template and `tutorials/assets/custom_gpt_qr.png` to the intended destination. Replace the study branding and learn-more resources as appropriate. Test that the QR code and links agree, and that the assistant can explain each revised figure without assuming access to a participant's data.
