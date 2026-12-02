# Dough-Pro: report-era GPT

This is the historical assistant linked from the HealthFerm reports: [original GPT destination](https://chatgpt.com/g/g-67e4694ec434819187e29796da40ebd0-dough-pro). The project owner specified **11 December 2026** as its planned retirement date.

`gpt-report-era` is an archive label. According to the project owner, the GPT used the newest model available at the time, rather than a fixed model version. A date-resolved model history is not recorded.

## Access and feedback

The GPT was public: access links and QR codes were provided to all **660 report recipients**, and non-participants could also use it. This recipient count does not establish the number of chatbot users.

Feedback collection ran continuously from the GPT's first publication. The chatbot invited users to complete the survey; the survey link was also available through the HealthFerm webpage and report-distribution emails. These details were confirmed by the project owner on **2 December 2026**.

## Preserved materials

| Material | Provenance |
| --- | --- |
| [Original RTF prompt](Dough-pro-system-prompt.rtf) and [UTF-8 copy](Dough-pro-system-prompt.txt) | Moved from `sourdough-production-notebooks/` without changing bytes. RTF conversion matches the text copy. |
| [QR image](assets/custom_gpt_qr.png) | Exact copy of the tutorial report asset. |
| [Positive indicators](knowledge/positive_indicator_taxa_by_cluster.json) and [negative indicators](knowledge/negative_indicator_taxa_by_cluster.json) | Copied from tutorial inputs during archiving; identical to the successor files. The project owner confirms that their contents match the historical GPT uploads. |
| Example reports and figure guides | Recovered in the [successor package](../plugin-0.21.2/README.md#knowledge-inventory); the project owner confirms a one-to-one match with the original knowledge base. |

The prompt records language selection, participation/data-use wording, report interpretation, combined bacterial/yeast classes, evidence use and feedback links. Its historical wording is preserved as source material. The [successor instructions](../plugin-0.21.2/package/skills/instructions/SKILL.md) revise safety/data-use wording and add a literature workflow.

The prompt uses historical aliases `negative_indicators_by_cluster.json` and `Figure_interpretation_reports.docx`. Available files have different names; see the successor inventory. That collection includes six named report languages and no Finnish example, although production covers seven languages.

## Reproduction limits

The [production notebooks](../../../sourdough-production-notebooks/README.md) and [tutorials](../../../tutorials/README.md) generate reports without calling an assistant. The archived knowledge matches the original knowledge base according to the project owner; it is not a full export of historical platform settings or conversations. Prompts and references do not reproduce model responses.

[PROVENANCE.json](../../PROVENANCE.json) records hashes, original locations and owner confirmations and remaining historical gaps.
