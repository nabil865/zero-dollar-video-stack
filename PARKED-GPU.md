# Parked for GPU reasons (conditional, not SKIP)

SKIP means the promise was not kept. These tools keep their promise — the hardware decides. Each entry states the entry price so anyone with a GPU knows exactly what to run. None of these were integrated on our no-GPU VM; verdicts are from documentation plus the measurements noted.

## ComfyUI
- Upstream: https://github.com/comfyanonymous/ComfyUI — License: GPL-3.0
- Node-based image/video generation, no account locally. Official floor: 8 GB RAM; models from ~4.3 GB (SD1.5) to ~70 GB (Wan 14B). CPU mode means minutes per image at 2022 quality.
- **Entry price:** a GPU with 12 GB+ VRAM to be worth it. Verdict: conditional SHIP for GPU owners.

## Wan2GP
- Upstream: see the Wan2GP project (Pinokio distribution tested as a lead only).
- Local Wan video generation with aggressive VRAM optimizations.
- **Entry price:** a real GPU test on your own card before believing any claim. Verdict: parked until tested on GPU hardware.

## FreeVideo (MiniMax H3 local)
- Local video generation. Requirements at test time: RTX 30xx or better, 8 GB+ VRAM, 16 GB+ RAM.
- **License warning:** the model license excluded the EU, UK, and US, including displaying outputs — read it before any public use.
- **Entry price:** the GPU above plus a jurisdiction where the license allows you. Verdict: conditional, license first.

## Z-Image / ERNIE-Image
- Upstream: Z-Image and ERNIE-Image model releases — License: Apache-2.0
- 6B/8B image models; official guidance 16/24 GB VRAM. Best documented CPU peak was 6.42 GB RAM on a 48-thread Xeon — not a small VM.
- **Entry price:** 16 GB+ VRAM for comfort. Verdict: conditional SHIP subject for GPU owners (Z-Image-Turbo especially).

## Qwen3-TTS
- License: Apache-2.0. French/English, no Arabic.
- Smallest model 2.50 GB; measured RAM 3.1-5.3 GB — too heavy next to a loaded production VM.
- **Entry price:** 4 GB+ free RAM or a GPU. Verdict: quality candidate when the machine allows.

## NeuTTS Nano
- GGUF build is tiny (195 MB), French/English.
- Blocker is not hardware: weights are gated on Hugging Face (account plus a license with a revenue cap).
- **Entry price:** accepting the gated license. Verdict: parked on a human decision, not on merit.
