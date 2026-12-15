# Rejected after testing (SKIP, with receipts)

Each of these was checked against its own claims in December 2026. Dates matter: a tool can fix itself later — re-verify before trusting either direction.

## Cal.com — went closed-source
- Passed to closed-source in April 2026. The MIT Cal.diy edition is individual, non-production, without Teams/workflows, and ships no published Docker image. If you need scheduling, the free cloud tier beats self-hosting this. Priority truth-telling subject.

## Chatterbox TTS — retired project
- MIT, French/English/Arabic, 3.21 GB of weights — and the project was withdrawn/unmaintained as of August 2026. Videos still recommend it without knowing. Do not build on it.

## Qwen Chat — non-commercial terms
- Free and multimodal, but its Service Agreement (effective 2026-09-10) limits use to private, non-commercial purposes. Incompatible with monetized channels. Fine to evaluate; do not generate published assets with it.

## ToolFK — "free, no signup" that was not
- Guest check hit an ad wall ("View a short ad"), an unstated daily limit, and a VIP "No watermark" banner implying a watermark on the free tier. No commercial-use license found; tools provided "as is" for education/testing. Not a production engine.

## FreeLLM API / OmniRoute family — free-tier aggregation
- MIT router across 87 providers' free tiers: an account and key per provider, your prompts rotating through third parties, terms-of-service grey zone ("personal experimentation only"), a paid premium catalogue on top. "Unlimited Claude" is false: it is a routing alias and a free model answers. Do not integrate without understanding exactly whose terms you are bending.

## Y2A-Auto — re-upload pipeline
- YouTube-to-AcFun/bilibili re-upload automation (GPL-3.0). Copyright and platform-terms problems, account cookies inside a third-party tool, and no audience on the target platforms for us. Rejected on principle and practicality.

## SerpBear — rank tracking without data
- MIT, but the free scrapers are dead ("Doesn't work anymore" per its own community); real data means a paid API (about 1 USD per 1,000 queries) plus an account. SKIP unless you already pay for SERP data.

## OpenWhispr — good tool, wrong machine
- MIT, free local dictation, no account. But it is a desktop GUI that needs a microphone; a 486 MB package with no headless path. faster-whisper already covers headless transcription. SHIP subject for desktop users, rejected for our VM.

## AppFlowy — conditional
- Client is AGPL-3.0 and the local desktop app is free without an account; the sync server went closed/paid (6 USD/month) and the self-host stack is far too heavy for a small VM. No local CLI. Conditional SHIP subject, not integrated.

## Chatwoot / OpenProject — server weight
- Chatwoot: open-core MIT, unlimited free agents, but the AI layer is paid plus your own API key, and the server wants 4 GB+ RAM. OpenProject: GPLv3, free Community edition, but a 4-core/4 GB/20 GB server with a 9-container Docker stack. Both are fine products solving problems we do not have; parked until a dedicated VPS and a real team/support need exist.

## Eliminated 2026-12-13 → 15 (tested, with receipts in ARSENAL-2026-12-15.md)
- **Grok X Search** — needs paid SuperGrok/X Premium or an xAI key; free tier returns no search tool.
- **Freebuff** — login required, targeted ads on code/prompts.
- **Magic Hour** — 480p watermark, non-commercial without $19/month.
- **Golpo ("Goldpocket" in videos)** — free tier is one watermarked minute; commercial from $39.99/month.
- **GeminiGen/SnapGen** — promise not kept in our test.
- **Speechma for Arabic** — eliminated; English reserve only.
- **Third-party Instagram MCP with password/Advanced access** — never on real accounts.
