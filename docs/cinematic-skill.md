# Cinematic Skill

- **Verdict:** SHIP — proven here, weekly long-form
- **Tested:** 2026-12-10 to 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/Moh4696/cinematic-skill
- **License:** MIT

## What it is
16:9 evidence-wall documentaries (corkboard, red string, stamps, maps, word-synced counters) rendered by Skia code. Assets come from Wikimedia Commons with license checks and a generated credits file.

## What we measured
89.2 s 720p example: 32m13 on 1 worker. 78.4 s French mini-doc: 13m55 on 2 workers. A corrected 6m05 long documentary shipped with word karaoke at -14.67 LUFS. Probes render in 1-2 s per still. Rule of thumb: about 14 min of 720p render per 80 s of film on 2 workers, ~0.6 GB RAM per worker. 1080p not yet measured — do not promise it.

## Pitfalls
Skia import needs a system EGL library (libegl1 on Debian/Ubuntu). Never pipe an installer script into a shell; install the Python deps yourself. Keep accents out of big display type with narrow fonts. Launch long renders detached so a session restart cannot kill them.

## We use it for
Weekly long documentaries and evidence-style explainers.
