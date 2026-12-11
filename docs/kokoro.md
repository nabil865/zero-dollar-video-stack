# Kokoro TTS

- **Verdict:** SHIP — proven here, main voice
- **Tested:** 2026-12-08 to 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/hexgrad/kokoro
- **License:** Apache-2.0

## What it is
Open-weight local text-to-speech. Our daily narrator for English and French pieces.

## What we measured
Carried full episodes and films: English voice for Shorts and kids' content, French ff_siwis for documentaries (6m05 long at speed 1.12). Offline, no account, no per-character cost. Final-audio Whisper audits match the script, including numbers, when lines are kept short.

## Pitfalls
Keep sentences short and spell out numbers you need pronounced exactly; audit the final audio by transcription before publishing — dates and figures are where TTS silently drifts. Voice choice is per scene, not per channel.

## We use it for
Narration for Shorts, documentaries, kids' series.
