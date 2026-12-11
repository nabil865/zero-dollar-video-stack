# HyperFrames

- **Verdict:** SHIP — proven here, signature inserts and existing projects
- **Tested:** 2026-12-05 to 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/heygen-com/hyperframes
- **License:** Apache-2.0

## What it is
HTML/GSAP composition framework that renders web animations to video, with a block registry.

## What we measured
Same 25.4 s piece as givemotion: 3m40-4m26 full-frame in our VM (screenshot capture path; no BeginFrame in our setup — that gap is ours, not a general law). As a 952x760 signature insert inside a givemotion skeleton: 22.3 s render. QC zero text overlap, audio audit exact.

## Pitfalls
Headless Chrome needs a private cache directory and a roomy temp dir in restricted VMs. Registry `add` needs network; hand-written GSAP inserts avoid it. Full-frame renders are the slow path — use it for inserts.

## We use it for
Signature effects (rings, equalizers, kinetic type), registry blocks, existing projects.
