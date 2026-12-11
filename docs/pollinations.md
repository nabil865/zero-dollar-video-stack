# Pollinations.ai (anonymous image API)

- **Verdict:** BACKUP ONLY — hard limits measured
- **Tested:** 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://pollinations.ai
- **License:** Per-model license; no blanket commercial grant

## What it is
Anonymous image generation endpoint, no key, no signup.

## What we measured
Measured limits: the anonymous tier serves one model (sana) whatever you request; long side capped around 1024 px (1080x1920 request returned 576x1024); a logo sits bottom-right even with nologo=true; about 45 s between requests per IP; intermittent 503s (2 failures in 6 calls, retry worked); generation itself 5-6 s. Quality: usable mood/background, weak characters.

## Pitfalls
Never publish its output as a hero image: logo, resolution, and quality all say no. Prompts may be public. Commercial use follows the underlying model's license, not a platform grant.

## We use it for
Moodboards and subtitle-covered backgrounds in a pinch.
