# Dough-Pro archive

Dough-Pro helps people interpret HealthFerm sourdough microbiome reports. The original GPT was publicly accessible to all 660 report recipients and anyone else following its links or QR codes. This archive separates that GPT from its successor plugin. Report generation runs independently and makes no AI calls.

| Version | Preserved material |
| --- | --- |
| [Report-era GPT](versions/gpt-report-era/README.md) | Original RTF prompt and matching text; copies of the report QR image and indicator JSONs. The project owner confirms that the archived knowledge files match the original uploads one-to-one. |
| [Plugin 0.21.2](versions/plugin-0.21.2/README.md) | Original ZIP and byte-identical extracted package: instructions, manifests, literature-service configuration and 15 reference files. |

The project owner specified **11 December 2026** as the original GPT's planned retirement date. As of **2 December 2026**, the successor **Dough-Pro** plugin is under OpenAI review, with public installation in ChatGPT planned after approval. Existing report links still point to the original GPT.

## Inspect or reuse

Use the versioned ZIP as the distribution artifact and `versions/plugin-0.21.2/package/` to inspect its contents. A compatible host and access to the remote literature service are separate requirements. See the [version guide](versions/plugin-0.21.2/README.md) for files and dependencies.

For new reports, update the assistant links in [the template](../tutorials/templates/report_english.html.j2) and its [QR image](../tutorials/assets/custom_gpt_qr.png) to the same confirmed destination. The literature-service endpoint is a backend URL. Existing templates retain the historical GPT destination.

For another project, revise audience, classes, figure guides, examples, branding, privacy statements and feedback links together. Keep participant identifiers and report contents out of external literature queries. Validate the assistant against the revised reports and references.

## Provenance

[PROVENANCE.json](PROVENANCE.json) records file origins, SHA-256 hashes and known gaps. The historical prompt and plugin 0.21.2 are preserved unchanged; place future revisions in a new version directory. The project owner confirmed the historical knowledge-file match and demonstration version on 2 December 2026. The GPT used the newest model available at the time; a single model version was not pinned.

Code uses the repository [license](../LICENSE); the ZIP has no separate license declaration. Check attribution and reuse rights for included documents, example reports, logos and third-party material.

## Demonstration

Watch the [video page](https://bokulich-publications.github.io/personalized-microbiome-reporting/) or [MP4](https://bokulich-publications.github.io/personalized-microbiome-reporting/dough-pro-demo.mp4). Recorded on **2 December 2026** using the archived **plugin 0.21.2**, the video demonstrates a literature question. Source files are in [demo/](demo/).

### GitHub Pages deployment

The demo is hosted from the root of the `gh-pages` branch. In [Settings → Pages](https://github.com/bokulich-publications/personalized-microbiome-reporting/settings/pages), use **Deploy from a branch**, select **gh-pages**, and select **/ (root)**. See [GitHub's publishing-source guide](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site).

Keep the source assets in `demo/` on `main`. To publish an update, copy `index.html`, `dough-pro-demo.mp4`, and `.nojekyll` into the root of `gh-pages`, then commit and push that branch. Changes on `main` alone do not update the live demo. The player and MP4 must stay in the same directory because the video links are relative. The page needs no build step.

Check the [Pages deployment runs](https://github.com/bokulich-publications/personalized-microbiome-reporting/actions/workflows/pages/pages-build-deployment) after publishing, then verify the video page and direct MP4 link above. If the repository moves to a different owner or name, update the public links and settings/actions links here to match its new Pages address.

## Acknowledgments

The literature service was forked and adapted from **cyanheads' [pubmed-mcp-server](https://github.com/cyanheads/pubmed-mcp-server)**. The adapted source is maintained in [anninameyer/pubmed-mcp-server](https://github.com/anninameyer/pubmed-mcp-server); the [version guide](versions/plugin-0.21.2/README.md#literature-service) records the inspected revision.
