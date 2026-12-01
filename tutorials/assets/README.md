# Static report assets

The template references these PNGs by filename. The renderer embeds them, including the CSS background, so generated HTML has no external image dependencies.

| File | Use |
| --- | --- |
| `HF_logo.png` | HealthFerm project logo. |
| `eth_logo_kurz_pos.png` | ETH header logo. |
| `Logo_FSB_original.png` | Partner header logo. |
| `SD_bubbles.png` | Decorative background. |
| `custom_gpt_qr.png` | QR code for the original Dough-Pro assistant. |
| `learn_more.png` | Learn-more footer artwork. |

For another project, replace branding and QR images and update links, alt text and filenames in `../templates/report_english.html.j2`. Keep the QR destination consistent with the clickable assistant link. Report generation does not create or deploy an assistant; see [Dough-Pro documentation](../../sourdough-production-notebooks/DOUGH_PRO.md).
