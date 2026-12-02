# Dough-Pro plugin 0.21.2

Continuation snapshot supplied for Dough-Pro, by Annina Meyer. Both manifests identify version **0.21.2** and package **`gpt-eb2abe6736e5222e82c50e4df1805deb`**. The package name does not identify its host model. As of **2 December 2026**, **Dough-Pro** is under OpenAI review; public installation in ChatGPT is planned after approval.

## Package

- [Original ZIP](Dough-Pro-0.21.2-PUBLIC.zip) and [byte-identical extracted files](package/).
- [Instructions](package/skills/instructions/SKILL.md) and [knowledge index](package/skills/instructions/lookup/knowledge-index.json). Index paths resolve relative to `skills/instructions/`.
- [Main manifest](package/plugin.json) and [connection configuration](package/mcp.json).
- [Compatibility manifest](package/.codex-plugin/plugin.json) and [connection file](package/.mcp.json).

ZIP SHA-256: `c5244d38991404e9187d63c627cedc6e35ab5c797b0ae1709f427fdf43e04b7d`. [PROVENANCE.json](../../PROVENANCE.json) records sizes and hashes of every file. This is the archived submission package; approval is pending.

## Knowledge inventory

All knowledge files are under [package/skills/instructions/references/](package/skills/instructions/references/).

| Role | Exact files |
| --- | --- |
| English and German figure explanations | [Figure_interpretations_reports_english.docx](package/skills/instructions/references/Figure_interpretations_reports_english.docx), [Figure_interpretations_reports_german.docx](package/skills/instructions/references/Figure_interpretations_reports_german.docx) |
| Positive and negative class indicators | [positive_indicator_taxa_by_cluster.json](package/skills/instructions/references/positive_indicator_taxa_by_cluster.json), [negative_indicator_taxa_by_cluster.json](package/skills/instructions/references/negative_indicator_taxa_by_cluster.json) |
| Dutch example | [test_dutch_1.pdf](package/skills/instructions/references/test_dutch_1.pdf) |
| English example | [test_english_1.pdf](package/skills/instructions/references/test_english_1.pdf) |
| French examples | [test_french_1.pdf](package/skills/instructions/references/test_french_1.pdf), [test_french_2_class5.pdf](package/skills/instructions/references/test_french_2_class5.pdf) |
| German examples | [test_german_1.pdf](package/skills/instructions/references/test_german_1.pdf), [test_german_3_class4.pdf](package/skills/instructions/references/test_german_3_class4.pdf) |
| Italian examples | [test_italian_1.pdf](package/skills/instructions/references/test_italian_1.pdf), [test_italian_2_class2.pdf](package/skills/instructions/references/test_italian_2_class2.pdf) |
| Romanian examples | [test_romanian_1.pdf](package/skills/instructions/references/test_romanian_1.pdf), [test_romanian_2_class3.pdf](package/skills/instructions/references/test_romanian_2_class3.pdf), [test_romanian_3_class1.pdf](package/skills/instructions/references/test_romanian_3_class1.pdf) |

There are **11 example PDFs, two DOCX guides, and two JSON files**. The filenames explicitly label examples for classes 1–5, across the collection; they do not establish a full language-by-class matrix. No Finnish example PDF is supplied. The original report workflows cover seven languages, whereas this reference collection contains PDFs named for six.

The instructions retain aliases `negative_indicators_by_cluster.json` and `Figure_interpretation_reports.docx`. Use the actual negative-indicator JSON and English/German figure guides listed above. The archived instructions are unchanged.

## Literature service

The package configures the read-only `dough-pro-literature` connection at `https://dough-pro-literature.meyeanni.workers.dev/mcp`, using Streamable HTTP and authentication `none`. This is a backend endpoint; live availability and deployed revision are unverified.

The service was forked and adapted from **cyanheads' [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server)**. The separately maintained [adapted service source](https://github.com/anninameyer/pubmed-mcp-server/tree/bb99763abc1aa94ec0dac1f172a23b9a758f713e) was recorded at commit `bb99763abc1aa94ec0dac1f172a23b9a758f713e`, package version **2.12.4**. This source reference does not attest the live deployment. See its [Worker definitions](https://github.com/anninameyer/pubmed-mcp-server/blob/bb99763abc1aa94ec0dac1f172a23b9a758f713e/src/worker-tools.ts) for exact tools and bounds.

The recorded Worker supports PubMed/Europe PMC search, metadata and abstracts, citation metrics/formatting, identifier conversion, MeSH, spelling and citation lookup. Most batches/pages are limited to five records; citation lookup accepts 25 citations. Retrieval has a 12,000-character default budget (20,000 maximum), deferring records whole when needed. Full-text extraction and related-article traversal are not exposed.

The instructions require non-identifying scientific queries, verified citations, distinctions between evidence and inference, and explicit handling of unavailable services. Report interpretation uses the bundled references.

## Reuse

Use the ZIP or extracted `package/` with a compatible plugin host, preserving hidden files and reference paths. Remote-service access is required for literature retrieval. Following approval, the plugin is intended to be publicly installable in ChatGPT under the name **Dough-Pro**.

The manifest records [project information](https://www.healthferm.eu/blog/dough-pro), [support](https://dough-pro-info.tinklingnoodle33.chatgpt.site/#support), [privacy](https://dough-pro-info.tinklingnoodle33.chatgpt.site/#privacy) and [terms](https://dough-pro-info.tinklingnoodle33.chatgpt.site/#terms). Verify these destinations and inherited survey links before deploying an adaptation.

The [demonstration video](../../README.md#demonstration) was recorded on **2 December 2026** using this archived version, as confirmed by the project owner.
