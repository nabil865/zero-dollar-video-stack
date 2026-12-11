# Hosted services we actually tested

The core stack in this repo runs locally, on your machine. This page is the deliberate exception for hosted generation: free **hosted** services we tested in real production. They are useful today and can change tomorrow — quota, watermark, terms, or existence. Treat them as a bonus engine, never as the foundation. The local stack is the foundation.

## There's An AI For That (TAAFT) — video generator

- **Verdict:** SHIP, hosted — our main engine for one kids' series, with eyes open
- **Tested:** daily in production, December 2026
- **Upstream:** https://theresanaiforthat.com
- **License/terms:** the service's own terms; re-check before commercial reliance

### What we measured
- Free tier observed in production: up to **100 videos/day**, no watermark on the output we received
- Output resolution **480x864** (vertical) — usable after upscale for hero frames, not native 1080x1920
- Works from a fixed character descriptor repeated in every prompt; consistency is good enough for a kids' series when the descriptor never changes
- Human pace matters: we generate like a person, not a bot farm

### Pitfalls
- **Account and quota dependency.** The free tier is a policy decision by the service, not a property of your machine. It can shrink or vanish; that is why this page exists separately from the local stack.
- **Audit every clip before use:** we check eight instants and all four corners at full size on every generated clip. This rule exists because a watermark once slipped past a casual look on another free generator.
- Resolution ceiling: plan the upscale path (see [Real-CUGAN](docs/real-cugan.md) for hero frames) or design around 480x864.
- Do not build a channel that dies if this service changes its mind. Pair it with a local engine from the main stack.

### We use it for
Short character scenes for a kids' channel (15 scenes x 8 s per episode), voiced locally with [Kokoro](docs/kokoro.md), QC'd frame by frame.

## Candidates not yet tested as production engines

- **Dreamina** — roughly 120 free credits/day reported; account creation is the owner's gesture, not yet done, so no verdict. It joins this page only after a real test.
