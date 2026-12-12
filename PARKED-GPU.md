# Parked for GPU reasons (conditional, not SKIP)

SKIP means the promise was not kept. These tools keep their promise — the hardware decides. Each entry states the entry price so anyone with a GPU knows exactly what to run. None of these were integrated on our no-GPU VM; verdicts are from documentation plus the measurements noted.

## ComfyUI
- Upstream: https://github.com/comfyanonymous/ComfyUI — License: GPL-3.0
- Node-based image/video generation, no account locally. Official floor: 8 GB RAM; models from ~4.3 GB (SD1.5) to ~70 GB (Wan 14B). CPU mode means minutes per image at 2022 quality.
- **Entry price:** a GPU with 12 GB+ VRAM to be worth it. Verdict: conditional SHIP for GPU owners.
- **Update, 11 Dec 2026:** tested on a free Google Colab T4 (no subscription, no payment): SDXL vertical 832x1216 in 22 s then 14 s, about 4 images/minute warm, 9.8/15 GB GPU memory, ~2 min 30 cold to first image. Still parked locally; now our proven hosted image-volume engine — see [HOSTED-SERVICES.md](HOSTED-SERVICES.md).

## Wan2GP
- Upstream: see the Wan2GP project (Pinokio distribution tested as a lead only).
- Local Wan video generation with aggressive VRAM optimizations.
- **Entry price:** a real GPU test on your own card before believing any claim. Verdict: parked until tested on GPU hardware.
- **Update, 11 Dec 2026:** reduced test on a free Google Colab T4 produced a valid coherent 480x832 clip of about 4 s, but at about 21 minutes of compute (311 s per second of video) plus ~12 GB of models re-downloaded per session. Functional proof of concept, not a production engine on a free T4 — see [HOSTED-SERVICES.md](HOSTED-SERVICES.md).

## FreeVideo (MiniMax H3 local)
- Local video generation. Requirements at test time: RTX 30xx or better, 8 GB+ VRAM, 16 GB+ RAM.
- **License warning:** the model license excluded the EU, UK, and US, including displaying outputs — read it before any public use.
- **Entry price:** the GPU above plus a jurisdiction where the license allows you. Verdict: conditional, license first.

## Z-Image / ERNIE-Image
- Upstream: Z-Image and ERNIE-Image model releases — License: Apache-2.0
- 6B/8B image models; official guidance 16/24 GB VRAM. Best documented CPU peak was 6.42 GB RAM on a 48-thread Xeon — not a small VM.
- **Entry price:** 16 GB+ VRAM for comfort. Verdict: conditional SHIP subject for GPU owners (Z-Image-Turbo especially).
- **Update, 11 Dec 2026:** Z-Image-Turbo tested on a free Google Colab T4 with 4-bit quantization (float16 gave black images): 30.6 GB download in 6 min 40, ~13 min cold to first image, then 220-232 s per 832x1216 image, about 16x slower than SDXL on the same card. Judged more realistic than SDXL side-by-side on identical prompts, both professional quality. Still parked locally; hosted hero-image reserve, not a volume engine — see [HOSTED-SERVICES.md](HOSTED-SERVICES.md).

## Qwen3-TTS
- License: Apache-2.0. French/English, no Arabic.
- Smallest model 2.50 GB; measured RAM 3.1-5.3 GB — too heavy next to a loaded production VM.
- **Entry price:** 4 GB+ free RAM or a GPU. Verdict: quality candidate when the machine allows.
- **Update, 11 Dec 2026:** tested on a free Google Colab T4 (no subscription, no payment): 0.6B model, 4.7 GB GPU memory, French/English samples generated at roughly 3-4x slower than real time, float32 required. Still parked locally; now a proven hosted quality reserve — see [HOSTED-SERVICES.md](HOSTED-SERVICES.md).

## NeuTTS Nano
- GGUF build is tiny (195 MB), French/English.
- Blocker is not hardware: weights are gated on Hugging Face (account plus a license with a revenue cap).
- **Entry price:** accepting the gated license. Verdict: parked on a human decision, not on merit.
