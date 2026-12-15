# Concat

- **Verdict:** SHIP — proven here, scriptable finishing editor
- **Tested:** 2026-12-06, on a small VM with no GPU (see README for the test bench); updated to 0.2.14 on 2026-12-14, checksum re-verified, MCP answering with 50 tools
- **Upstream:** https://github.com/jub0t/Concat
- **License:** AGPL-3.0-or-later

## What it is
Open-source non-linear video editor, local-first, with an MCP server (project_create, timeline_read, export_start) so agents can drive it.

## What we measured
Official AppImage, checksum verified. Real MP4 export proven at 1080p, about 11.6 fps render on CPU — fine for Shorts, slow for long/4K. MCP handshake and tool list verified headless.

## Pitfalls
No FUSE in many VMs: extract the AppImage and run the binary directly. No GPU: install software Vulkan drivers (mesa-vulkan-drivers / llvmpipe) or export refuses. GUI needs a virtual display (xvfb) headless; MCP/CLI modes are natively headless. AI models (captions, voice, cutout) download on demand — untested here.

## We use it for
Candidate scriptable finishing pass for Shorts and agent-driven timeline edits — proven to export and answer MCP here, not yet validated on a real published episode.
