# SupoClip

- **Verdict:** SHIP — proven here, clipping renderer
- **Tested:** 2026-12-09, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/FujiwaraChoki/Supoclip
- **License:** SupoClip Noncommercial Source License 1.1 (source-available, not OSI open source) — individual creators may self-host for their own monetized channels; companies, agencies, teams, client work, and paid hosting need written permission

## What it is
Source-available clipper: 9:16 reframe with karaoke subtitles, fully local in our setup, no token required for reframing.

## What we measured
Proven on a real campaign clip (9:16, karaoke) that was approved and published. Our division of labor: a human/agent picks the moment, SupoClip renders, faster-whisper transcribes. A competing tool was rejected the same week because its reframing needed a gated model token — SupoClip does it locally without one.

## Pitfalls
Moment detection quality is on you: do not trust auto-picks blindly. Check all four corners of every rendered clip at full size before publishing (watermarks and cropped text hide there).

## We use it for
Turning long streams/podcasts into vertical clips.
