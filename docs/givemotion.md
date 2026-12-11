# givemotion

- **Verdict:** SHIP — proven here, daily default for coded motion
- **Tested:** 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://www.npmjs.com/package/givemotion
- **License:** MIT

## What it is
HTML/CSS/JS video engine built for agents. You write a web page, it renders deterministic frames to MP4.

## What we measured
Install: 5 s, 2.6 MB, zero npm dependencies, no postinstall, no telemetry found by grep. Same 25.4 s 1080x1920 piece, identical voice: full render 75.7 s vs HyperFrames 3m40-4m26 in our VM. One-word fix at the end of the film re-rendered only 162/762 frames in 17.8 s (fingerprinted parts). Pre-render `check` caught contrast/rhythm/glyph issues (12 warnings to 0 errors) but NOT stacked subtitle bands — frame QC stays mandatory. Output 3.4 MB vs 4.1 MB.

## Pitfalls
Young project (v0.1.8 tested, solo author): pin the version, re-test before upgrading. Do not run its Chrome installer if a headless Chromium already exists; it auto-detects one. Network use is localhost plus an optional Chrome-for-Testing download.

## We use it for
Vertical Shorts, explainer inserts, animated cards, and above all iterative corrections.
