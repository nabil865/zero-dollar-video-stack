# zero-dollar-video-stack

A free, local-first video production stack, tested for real on a small VM with **no GPU** in December 2026. The 16 sheets below are tools we installed and used here, with the numbers we measured. Parked and rejected entries were checked against their own claims and documentation — where a tool was not integrated, its entry says so.

No paid APIs. No accounts where avoidable. No "unlimited free" claims repeated without checking. If a tool needs a GPU, it says so with the entry price. If a tool broke its promise, it is in [REJECTED.md](REJECTED.md) with receipts.

**Updated 2026-12-20:** [ARSENAL-2026-12-20.md](ARSENAL-2026-12-20.md) — standards chain (DFBI → DFBI-VIDEO → Storytelling → Production → Performance), quality lock, cinematic storytelling mechanism, and fresh verdicts: OpenMontage sandbox-only, VoiceStudio reserve, Agent-Reach, Anime.js, the 12-tool production chain, WhisperX Arabic alignment, logo-design skill, Colab free CPU/T4/TPU v5e-1, Flow/SnapGen/GenV honest hosted verdicts. Previous update: [ARSENAL-2026-12-15.md](ARSENAL-2026-12-15.md). History: [CHANGELOG.md](CHANGELOG.md). Want an AI to install this stack for you? Copy the ready-made prompt in [INSTALL-PROMPT.md](INSTALL-PROMPT.md).

## The test bench

- Small Linux VM, about 8 GB RAM, 4 shared cores, **no GPU**, software rendering only
- Everything local unless stated; cloud TTS and stock APIs deliberately avoided
- Our QC standard for every published piece: frame sheets at 1 fps checked for text overlap, plus a Whisper transcription audit of the final audio (dates, numbers, names vs subtitles)

## The stack at a glance

| Job | Tool | Verdict |
|---|---|---|
| Coded motion Shorts (daily) | [givemotion](docs/givemotion.md) | SHIP — 75.7 s render for a 25.4 s film; 17.8 s one-word fix |
| Signature effects | [HyperFrames](docs/hyperframes.md) | SHIP — as inserts, not full-frame |
| Premium animated film | [Lemo-Opuscar](docs/lemo-opuscar.md) | SHIP — brief to film in ~5 min |
| Long documentary | [Cinematic Skill](docs/cinematic-skill.md) | SHIP — evidence-wall, ~14 min render per 80 s |
| Volume Shorts | [MoneyPrinterTurbo](docs/moneyprinterturbo.md) | SHIP — zero-cost mode, no keys |
| Clipping | [SupoClip](docs/supoclip.md) | SHIP — local 9:16 karaoke |
| Finishing editor | [Concat](docs/concat.md) | SHIP — scriptable, MCP included |
| Voice | [Kokoro](docs/kokoro.md) + [Piper](docs/piper.md) | SHIP — offline narration |
| Upscaling | [Real-CUGAN](docs/real-cugan.md) | SHIP — hero frames only, 45 s/frame CPU |
| Public analytics | [yt-dlp](docs/yt-dlp.md) | SHIP — no account needed |
| Publishing | [youtubeuploader](docs/youtubeuploader.md) | SHIP — scheduled API uploads |
| Code navigation | [Graphify](docs/graphify.md) | SHIP — offline code graph |
| Screen recording | [Cap](docs/cap.md) | CONDITIONAL — read the binary license |
| Emergency images | [Pollinations](docs/pollinations.md) | BACKUP — logo and caps measured |
| Outlier research | [viral-scout](docs/viral-scout.md) | SHIP — weekly watch-list |

Parked because of GPU, with entry prices: [PARKED-GPU.md](PARKED-GPU.md) — ComfyUI, Wan2GP, FreeVideo, Z-Image/ERNIE-Image, Qwen3-TTS, NeuTTS.
Rejected after testing: [REJECTED.md](REJECTED.md) — Cal.com, Chatterbox, Qwen Chat, ToolFK, FreeLLM/OmniRoute, Y2A-Auto, SerpBear, and more.
Hosted free services, tested but quota-dependent: [HOSTED-SERVICES.md](HOSTED-SERVICES.md) — There's An AI For That (100 videos/day observed, 480x864, no watermark) and the Google Colab free tier (CPU, Tesla T4 and TPU v5e-1 selectable at $0; Qwen3-TTS, ComfyUI/SDXL, Z-Image-Turbo, LTX-Video and HeartMuLa proven on the T4, Wan2GP proof of concept only), Google Flow stills at 0 displayed credits — and SnapGen web, whose 0-credit models produced nothing in our test, kept deliberately separate from the local stack.

Counting, honestly: 34 entries in the original sheets — 16 proven sheets above (14 SHIP, 1 conditional, 1 backup), 6 parked-GPU entries, 10 rejected entries, 2 hosted services — plus the dated arsenal updates (2026-12-15 and 2026-12-20), which add verdicts without inflating the sheet count. A few entries pair two related tools (for example Chatwoot / OpenProject) and count as one case, not two.

## Recipes

- [givemotion solo](recipes/givemotion-solo.md) — the daily Short
- [Hybrid givemotion x HyperFrames](recipes/hybrid-givemotion-hyperframes.md) — skeleton plus signature insert
- [Lemo brief to film](recipes/lemo-brief-to-film.md) — premium animated film from a JSON brief
- [Cinematic long](recipes/cinematic-long.md) — weekly evidence-wall documentary
- [MoneyPrinterTurbo volume](recipes/moneyprinterturbo-volume.md) — zero-cost volume Shorts
- [Clipping with SupoClip](recipes/clipping-supoclip.md) — vet the campaign, then render

## Helper scripts

Our own generic helpers (MIT): frame-QC contact sheets, final-audio transcription audit, loudness normalization, environment check. See [scripts/](scripts/).

## Rules we test by

1. **Tested means installed and used** on a real piece, not read about.
2. **SKIP is for broken promises.** A GPU tool whose promise holds is *conditional*, with the hardware entry price stated.
3. **Verify claims against the source** — mechanism included — before repeating them. Star counts, "free", "no signup", "unlimited": all checked, several were wrong in both directions.
4. **Palette is researched per video theme.** No house palette imposed on everything.
5. **QC before publish, every time:** dense frame audit for overlap, one text system at a time, transcription audit of the final audio.

## What this repo is not

It does not contain the source code of the tools above — each keeps its own license and home; follow the upstream links. This repo is our layer: verdicts, measurements, pitfalls, recipes, and small generic scripts. Test dates are December 2026; tools change, so re-verify licenses and free tiers before building on any single claim.

## License

Documentation and scripts in this repository: MIT (see [LICENSE](LICENSE)). Every tool listed keeps its own license, stated on its sheet in docs/, PARKED-GPU.md, REJECTED.md, and HOSTED-SERVICES.md.
