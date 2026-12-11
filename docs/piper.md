# Piper TTS

- **Verdict:** SHIP — proven here, lightweight voice
- **Tested:** 2026-12-06 to 2026-12-10, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/rhasspy/piper
- **License:** MIT

## What it is
Fast local neural TTS with small per-language voice models (FR, EN, AR tested here).

## What we measured
French fr_FR-siwis-medium narrated the Cinematic Skill mini-doc; English en_US-lessac-medium fed MoneyPrinterTurbo when cloud TTS was unreachable. Runs anywhere, trivial footprint.

## Pitfalls
The upstream rhasspy/piper repo is archived (development moved to OHF-Voice/piper1-gpl) — pin what works and re-check before building new work on it. The piper binary must be on PATH or subprocess calls fail with spawn ENOENT. Quality is a step below Kokoro; use it for speed, fallback, and languages Kokoro covers poorly.

## We use it for
Fallback narration, quick drafts, extra languages.
