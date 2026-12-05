---
name: sprite-generation
description: "Use when asked to produce or process sprite sheets, icons, tilesets and frame animation when raster art is appropriate."
---

# Sprite Generation

## Purpose and triggers
Produce or process sprite sheets, icons, tilesets and frame animation when raster art is appropriate.

## Required inputs
Approved master, frame/clip specification, canvas, palette, pivots, target engine import settings and provider availability.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Editable source, ordered transparent PNG frames, atlas metadata, contact sheet, preview and registry entries.

## Execution workflow
Check cache and canonical frames. Generate only missing frames through an available image/video tool; never fabricate production art with geometric placeholders. Review key poses before in-betweens. Export same-size canvases with stable pivots, correct alpha and per-frame durations. Use assets.py for bounded fixed-cell packing or an installed proven packer for trimming/rotation/multipage. Import and inspect at gameplay scale.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/art-production.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No clipped limbs, baked checkerboard, halos, jitter or misordered frames. Pixel art uses nearest-neighbor filtering. Runtime import must match atlas origin and pivot conventions.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Large composite image assumed to be animation; automatic background removal erasing translucent characters; arbitrary equal timing.

## Practical example
Build a 12-frame run from approved frames; preserve foot contact and verify loop seam before atlas export.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.
