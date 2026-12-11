# yt-dlp

- **Verdict:** SHIP — proven here, public analytics
- **Tested:** 2026-12-08, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/yt-dlp/yt-dlp
- **License:** Unlicense

## What it is
Downloads media and, more importantly for us, reads public metadata: views, likes, duration, full channel listings.

## What we measured
Full metadata for a Short in about 9 s; flat-playlist listing of a channel's Shorts with per-video view counts. No key, no account.

## Pitfalls
Public counters only: no shares, retention, or revenue — that still needs platform analytics. Comment counts can come back empty on Shorts. Respect platform terms and copyright; we use it for our own channels' public numbers and competitor watch-lists.

## We use it for
Channel tracking without opening Studio; research.
