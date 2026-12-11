# Graphify

- **Verdict:** SHIP — proven here, code navigation
- **Tested:** 2026-12-11, on a small VM with no GPU (see README for the test bench)
- **Upstream:** https://github.com/Graphify-Labs/graphify
- **License:** Apache-2.0

## What it is
Local knowledge graph of a codebase (tree-sitter): definitions, callers, callees, impact analysis. No key for code, no telemetry.

## What we measured
Indexed an 18-file Python project in 23 s: 478 nodes, 1,103 edges. Navigation answers cost 104-1,823 characters vs 74,656 to read the main engine file. Proven offline under a no-network sandbox.

## Pitfalls
Indexing writes a graph output folder into the target directory — index a copy if that bothers you. The docs/images layer needs a model key; we do not use it. For one small known file, plain grep is still simpler.

## We use it for
Understanding unfamiliar or large codebases before editing.
