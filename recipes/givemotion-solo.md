# givemotion solo (daily Short)

The default recipe for a new coded-motion piece.

1. Write the piece as one HTML/CSS/JS page: hook in the first 2 seconds, typed scenes, a dedicated subtitle band that never overlaps scene text.
2. Palette is researched per video theme — never one house palette imposed on everything.
3. Voice first (Kokoro), timings from the audio, word-by-word subtitles with the keyword in a theme color.
4. Run the built-in `check` before rendering; fix contrast/rhythm warnings.
5. Render, mux with loudnorm to about -14 LUFS.
6. QC: extract frames at 1 fps into contact sheets, inspect for overlap/cut text; transcribe the final audio with Whisper and compare dates, numbers, names against the subtitles.
7. Corrections are cheap: fingerprinted parts re-render only what changed (measured: 17.8 s for a one-word fix at the end of a 25.4 s film).

Measured: 75.7 s full render for a 25.4 s 1080x1920 piece on a loaded no-GPU VM.
