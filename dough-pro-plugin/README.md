# Dough-Pro plugin demonstration

The public demonstration is hosted by GitHub Pages:

- Page: https://anninameyer.github.io/personalized-microbiome-reporting/
- MP4: https://anninameyer.github.io/personalized-microbiome-reporting/dough-pro-demo.mp4

Only the contents of `demo/` are published on the separate `gh-pages` branch. The main repository stays private. No reporting notebooks, participant data, plugin packages, or other repository files are included in the Pages site. Pages uses the owner's existing GitHub Pro entitlement; no new subscription or paid hosting service is enabled.

## Recording and encoding

The untouched original remains locally at `how-dough-pro-responds-to-literature-questions.mov`. It is ignored by Git to avoid uploading the 74 MB source recording. Keep a separate backup if needed.

Original SHA-256: `558a1b86ef8c3c3447e38c4a41adbbce77c57f5f2eb8fedb2ce0befb7c193775`.

The source is **1204 × 1280**, rather than 720p, and has no audio. The MP4 preserves these exact dimensions and the complete recording, with H.264 High profile, browser-compatible `yuv420p`, 30 fps, and fast-start metadata. Two-pass encoding targets 1500 kbit/s to retain readable text. The resulting file is **29,116,435 bytes (29.1 MB)** and runs for 160.97 seconds.

MP4 SHA-256: `1156354cf6c6a48342cc29afe83c195439cc4994ad75d2b530b35b405074f395`.

To reproduce from this directory with FFmpeg installed, choose an unused output filename if the MP4 already exists:

```sh
ffmpeg -nostdin -i how-dough-pro-responds-to-literature-questions.mov \
  -map 0:v:0 -an -map_metadata -1 -c:v libx264 -preset slow \
  -tune stillimage -b:v 1500k -r 30 -fps_mode cfr -pix_fmt yuv420p \
  -profile:v high -level:v 4.0 -pass 1 \
  -passlogfile /tmp/dough-pro-demo-encode -f null /dev/null

ffmpeg -nostdin -n -i how-dough-pro-responds-to-literature-questions.mov \
  -map 0:v:0 -an -map_metadata -1 -c:v libx264 -preset slow \
  -tune stillimage -b:v 1500k -r 30 -fps_mode cfr -pix_fmt yuv420p \
  -profile:v high -level:v 4.0 -pass 2 \
  -passlogfile /tmp/dough-pro-demo-encode -movflags +faststart \
  demo/dough-pro-demo.mp4
```

## Publishing updates

Commit updates to `dough-pro-plugin/demo/` on `main`. From the repository root, publish only that directory:

```sh
git subtree push --prefix=dough-pro-plugin/demo origin gh-pages
```

GitHub repository **Settings → Pages** uses **Deploy from a branch**, branch **gh-pages**, directory **/ (root)**. The `.nojekyll` file serves the HTML and MP4 directly. No custom Actions workflow or reporting pipeline changes are required. Do not switch Pages to the main branch or publish the repository root.
