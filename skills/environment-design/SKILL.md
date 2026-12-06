---
name: environment-design
description: "Use when asked to create environments, backgrounds, props and tilesets with genre-appropriate readability."
---

# Environment Design

## Purpose and triggers
Create environments, backgrounds, props and tilesets with genre-appropriate readability.

## Required inputs
Art bible, camera projection, level metrics, collision conventions, lighting and device budgets.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Modular kit or layers, editable sources, tiling/edge rules, collision separation, material settings and scene captures.

## Execution workflow
Identify gameplay planes and visual hierarchy. Plan modular dimensions and reuse. Produce one representative section; inspect silhouette/value separation. Test seams and adjacency for tiles, parallax for layers, LOD/lightmaps for 3D. Keep decorative detail separate from collision. Validate in crowded and low-contrast scenes.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/world-ui.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Clear traversable space; no unintended collision gaps; tiling and parallax correct; texture/memory budgets met.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Backgrounds competing with hazards; procedural scatter blocking routes; decorative meshes treated as collision truth.

## Practical example
Build a roguelike room kit whose exits align on the same grid and whose decorations never hide attack telegraphs.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [arena-levels](../../references/arena/arena-levels.md), [readability](../../references/arena/readability.md). Keep the existing workflow; do not load unrelated arena material.
