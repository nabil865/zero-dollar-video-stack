# Helper scripts

Small generic helpers from our pipeline (MIT). They wrap FFmpeg and, for the audio audit, a local Whisper install if you have one. No accounts, no keys. The audio audit downloads its Whisper model on first run if it is not cached; everything else is offline.

- `qc_frames.py` — extract frames at 1 fps and build contact sheets for overlap inspection.
- `audit_audio.py` — transcribe the final audio with faster-whisper (if installed) and print it next to your expected script lines for a dates/numbers/names check.
- `loudnorm.sh` — two-pass loudness normalization to about -14 LUFS.
- `check_env.sh` — report ffmpeg/node/python versions and free RAM before a render.
