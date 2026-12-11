# MoneyPrinterTurbo

- **Verdict:** SHIP — proven here, volume engine
- **Tested:** 2026-12-06, updated 1.3.12 on 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/harry0703/MoneyPrinterTurbo
- **License:** MIT

## What it is
Automated short-video pipeline: script, stock or local footage, voice, subtitles, music, vertical MP4.

## What we measured
Installed from the official PyPI package `mpt` (direct git clone was too slow here). Real test: 35 s 1080x1920 video in about 8 min once caches were warm, on a modest VM, no GPU. Zero-cost mode works: supply your own script and local images, no LLM key, no stock key.

## Pitfalls
Cloud Edge TTS can fail behind strict egress proxies; inject local narration (Piper/Kokoro) via the custom-audio option instead. Pin the subtitle model to Whisper `base` and pre-download it; the large default model can stall a first run. Watch dependency warnings after upgrades and smoke-test the CLI.

## We use it for
Volume Shorts where speed beats bespoke motion design.
