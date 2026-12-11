# youtubeuploader

- **Verdict:** SHIP — proven here, API publishing
- **Tested:** 2026-12-08, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/porjo/youtubeuploader
- **License:** Apache-2.0

## What it is
Go CLI for YouTube Data API uploads: title, description, tags, privacy, thumbnail, playlists, captions, scheduled publishAt.

## What we measured
Official release binary, checksum verified against the project's checksums file. End-to-end uploads proven for two channels, including scheduled publication and playlist placement.

## Pitfalls
You need your own Google Cloud project and OAuth consent for the channel account — that setup is a human step. In Testing mode, refresh tokens expire about every 7 days; plan re-consent or complete app verification. Check current API quota rules before promising volume.

## We use it for
Programmatic, scheduled YouTube publishing.
