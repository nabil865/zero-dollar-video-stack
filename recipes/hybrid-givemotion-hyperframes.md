# Hybrid: givemotion skeleton x HyperFrames insert

For pieces where one signature effect deserves the overhead.

1. givemotion carries the skeleton: hook, scenes, subtitle band, and an empty framed window at known coordinates.
2. HyperFrames renders only the signature insert, at the exact window size (measured example: 952x760, 3.25 s of rotating rings / equalizer / kinetic type in GSAP).
3. Composite with FFmpeg overlay plus an alpha fade; mix to about -14 LUFS.
4. Same QC as solo: frame sheets plus final-audio transcription audit.

Measured on a 25.4 s piece: skeleton 100.0 s (loaded VM), insert 22.3 s, compositing 29.4 s — about 52 s overhead vs givemotion solo, about 2.5x faster than full-frame HyperFrames. Daily work stays solo; hybrid is for the effect that earns it.
