#!/usr/bin/env python3
"""Extract 1 fps frames and build contact sheets for visual QC.

Usage: python3 qc_frames.py <video.mp4> [out_dir] [cols] [rows]
Requires ffmpeg on PATH. Inspect every sheet for text overlap, cut text,
watermarks in the four corners, and stacked subtitle bands.
"""
import os, subprocess, sys

def main():
    if len(sys.argv) < 2:
        sys.exit("usage: python3 qc_frames.py <video.mp4> [out_dir] [cols] [rows]")
    video = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else "qc"
    cols = int(sys.argv[3]) if len(sys.argv) > 3 else 5
    rows = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    os.makedirs(out, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", video,
                    "-vf", "fps=1,scale=360:640:force_original_aspect_ratio=decrease,pad=360:640:(ow-iw)/2:(oh-ih)/2", f"{out}/f%04d.png"], check=True)
    frames = sorted(f for f in os.listdir(out) if f.startswith("f") and f.endswith(".png"))
    per = cols * rows
    for i in range(0, len(frames), per):
        batch = frames[i:i + per]
        inputs = []
        for f in batch:
            inputs += ["-i", os.path.join(out, f)]
        layout = "|".join(f"{(j % cols) * 360}_{(j // cols) * 640}" for j in range(len(batch)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs,
                        "-filter_complex", f"xstack=inputs={len(batch)}:layout={layout}",
                        f"{out}/sheet{i // per:02d}.png"], check=True)
    print(f"{len(frames)} frames, {(len(frames) + per - 1) // per} sheets in {out}/")

if __name__ == "__main__":
    main()
