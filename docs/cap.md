# Cap

- **Verdict:** CONDITIONAL — proven, license decision required
- **Tested:** 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/CapSoftware/Cap
- **License:** AGPLv3 (some camera crates MIT); free binaries personal-use only

## What it is
Open-source screen recorder (Loom alternative) with an agent-friendly JSON CLI.

## What we measured
Headless recording proven under Xvfb at 720p30 with no account. MP4 export is slow on CPU; the raw display recording is usable as-is.

## Pitfalls
License guardrail: the free official binaries are for personal use. Published commercial use needs the paid license (58 USD at test time) or building from AGPL source. Decide before monetized use; FFmpeg x11grab remains our daily driver.

## We use it for
Reserve for screen-capture demos and tutorials, pending the license decision above. FFmpeg x11grab is the daily driver.
