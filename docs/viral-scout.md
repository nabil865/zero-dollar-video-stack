# viral-scout

- **Verdict:** SHIP — proven here, outlier research
- **Tested:** 2026-12-10, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/disit-tech/viral-scout
- **License:** MIT

## What it is
YouTube outlier study: views/day, multiple of creator median (3x outlier, 10x fire), SQLite history, hooks/transcripts from public captions, comment questions, Markdown + JSON reports.

## What we measured
41 posts analyzed in about 2m40, zero errors; the top video's view count verified exactly against raw yt-dlp. A broad hashtag profile was noisy (AI edits, disguised ads); the value is a curated competitor watch-list plus seed videos, run weekly.

## Pitfalls
Keep telemetry off (DO_NOT_TRACK=1 and the project's own opt-out), never feed it account cookies, no keys. Free tier is public YouTube only; other platforms need paid APIs we do not use. Python HTTP stacks may ignore your proxy CA — append it to the venv certifi bundle if SSL verification fails.

## We use it for
Weekly content research before planning a week of videos.
