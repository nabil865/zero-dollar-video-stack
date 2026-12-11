# Real-CUGAN (ncnn)

- **Verdict:** SHIP — proven here, quality reserve only
- **Tested:** 2026-12-08, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/nihui/realcugan-ncnn-vulkan
- **License:** MIT (models: see upstream)

## What it is
AI upscaler tuned for animation/cartoon frames, CPU-capable via ncnn. We tested it through the `realcugan-ncnn-py` Python wrapper (CPU mode), not the Vulkan binary linked above.

## What we measured
CPU mode, tilesize=256 mandatory: a 480x864 frame upscaled to 960x1728 in 45 s per frame. Quality verified visually: clean contours, no artifacts, faithful color. The Vulkan/software-GL path worked but was about 4.4x slower. Math: 45 s/frame is roughly 2h24 for an 8 s clip at 24 fps — hero frames and overnight batches only.

## Pitfalls
Without tiling it gets OOM-killed on a ~6 GB RAM machine. Needs the system OpenMP runtime (libomp). Daily upscaling stays FFmpeg Lanczos + unsharp; Real-CUGAN 2x plus a final Lanczos pass is for shots that matter.

## We use it for
Hero frames, thumbnails, short premium clips.
