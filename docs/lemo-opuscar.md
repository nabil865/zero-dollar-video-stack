# Lemo-Opuscar

- **Verdict:** SHIP — proven here, quality reserve
- **Tested:** 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/lemomo-ai/lemo-opuscar
- **License:** Code MIT; docs/prompts CC BY-NC 4.0 with explicit commercial-film permission

## What it is
99 code-animated video styles (canvas/WebGL), rendered frame-by-frame in headless Chromium, offline Kokoro voice, no watermark, commercial films allowed without credit.

## What we measured
Sparse install 27 MB; core deps 88 s. Test film 1080x1920, 35.2 s, 845 frames rendered in 94 s on 2 workers on a loaded VM; loudnorm -14.4 LUFS; 35 QC frames, zero overlap; Whisper audio audit exact. With our brief kit (JSON brief, one command): a 29.9 s film went brief-to-QC in about 5 min wall time, render 81 s. The real cost is writing film code — the kit removes that by using typed scenes.

## Pitfalls
Audit before installing anything from social-media recommendations: no own postinstall, no telemetry, network limited to npm/PyPI/Playwright CDN in our audit. Skip the third-party voice/music extras; use your own Kokoro. Heavy 3D/WebGL styles are unproven on software rendering (SwiftShader) — expect slow renders without a GPU.

## We use it for
Premium one-off animated films where style matters more than speed.
