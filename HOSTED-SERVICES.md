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

## Google Colab free tier — borrowed GPU test bench

- **Verdict:** SHIP, hosted and conditional — a free GPU test bench, not a production engine
- **Tested:** 11 December 2026, on a free account with no subscription and no payment requested
- **Upstream:** https://colab.research.google.com

### What we measured

- Free runtime granted: **Tesla T4, 15 GB GPU memory**, 12.7 GB RAM, 112 GB disk, session estimated up to about 4 h 30. The Resources panel stated no subscription and no compute units.
- Premium GPUs (H100, G4 / RTX PRO 6000, A100, L4) were visible but greyed out behind a paid-plan upsell. A viral claim that a paid AI plan includes a free 96 GB GPU did not survive checking: that card is officially reserved to a higher Colab tier, and the plan itself is not free.
- First parked tool unlocked on the free T4: **Qwen3-TTS 0.6B** (Apache-2.0). Install 27 s, model load 21 s including download, 4.7 GB GPU memory used. A 6.3 s French sample took 24 s of compute; a 5.9 s English sample took 19 s — roughly 3-4x slower than real time, so batch voice work, not live. Float16 failed; float32 was stable. Perceived voice quality was not yet judged at test time; our local Kokoro/Piper remain the daily voice engines.
- **ComfyUI + SDXL**: official install 37 s, official SDXL model (6.5 GB) downloaded in 66 s with no account. Vertical 832x1216 images: 22 s for the first, 14 s for the second — about 4 images/minute once warm, 9.8 GB of 15 GB GPU memory, roughly 2 min 30 cold start to first image. Server/API proven; the graphical interface was not tested, which is fine for batch use.
- **Z-Image-Turbo**: runs on the free T4 only with 4-bit quantization (float16 produced black images). The 30.6 GB model took 6 min 40 to download, cold start to first image was about 13 minutes, then 220-232 s per 832x1216 image — about 16x slower than SDXL in ComfyUI on the same card. Side-by-side on identical prompts, both were judged high professional quality, with Z-Image visibly more realistic. Role split: SDXL for fast volume, Z-Image for the occasional hero image where realism is worth 4 minutes.
- **Wan2GP (reduced)**: a valid, coherent vertical clip (480x832, about 4 s) was produced, but it cost about 21 minutes of compute — 311 s per second of video — plus roughly 12 GB of models to re-download every session. Memory was ample; T4 compute is the ceiling. Proof of concept only, not a production engine on a free T4.

### Pitfalls

- **Availability is not guaranteed.** Free GPU type, quota, and session length vary by account, region, and load; resources can be withdrawn.
- Sessions are ephemeral: download outputs before the runtime ends, and keep nothing sensitive in the notebook.
- Interactive use only in spirit and in terms: no mining, proxies, hosted services, or multi-account quota evasion. A permanent production server does not belong here.
- This unlocks *testing* GPU-parked tools (see [PARKED-GPU.md](PARKED-GPU.md)); it does not make them local, and each still needs its own verdict on the borrowed card.

## Candidates not yet tested as production engines

- **Dreamina** — roughly 120 free credits/day reported; account creation is the owner's gesture, not yet done, so no verdict. It joins this page only after a real test.
