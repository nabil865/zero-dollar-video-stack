# Lemo-Opuscar: brief to film

Premium animated film without hand-writing scene code.

1. Write a short JSON brief: theme-adapted palette, voice lines, typed scenes (hook / statement / cards / checks / alert / verdict / cta / timeline / counter), dedicated subtitle band. See `examples/brief.example.json`.
2. One command drives the chain: Kokoro voice, ducked mix, frame-by-frame render, loudnorm mux to -14 LUFS, preview + SRT, QC frames at 1 fps, Whisper audit of the final audio, per-step timings.
3. Inspect the QC sheets; fix the brief, not generated code.

Note: our internal brief-kit is not published in this repo yet — this recipe documents the formula and the brief shape (see the example), not a turnkey command.

Measured: 29.9 s film, brief-to-QC about 5 min wall time (render 81 s) vs 30-60 min announced for hand-written film code. Heavy 3D/WebGL styles remain unproven without a GPU.
