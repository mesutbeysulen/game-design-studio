---
name: game-vfx
description: "Use when asked to generate and integrate gameplay particles, impact effects, trails, shaders and reward VFX."
---

# Game Vfx

## Purpose and triggers
Generate and integrate gameplay particles, impact effects, trails, shaders and reward VFX.

## Required inputs
Event meaning, art palette, timing, camera, blend mode, performance and accessibility budgets.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Editable effect source, event/lifetime map, runtime resources, pooled lifecycle and reduced-effect variant.

## Execution workflow
Define what the effect communicates. Choose particles, sprite flipbooks, shader or mesh from the existing renderer. Align onset and peak with gameplay events. Bound emission, lifetime, screen coverage and stacking. Pool only where useful; verify reset. Test reduced motion, crowded combat and paused/replayed events.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/feel-audio.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Telegraphs readable under stacking; alpha/blending correct; no leaking emitters; GPU cost measured on target.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Particles hiding opponents; bloom washing out UI; client prediction spawning duplicate permanent impacts.

## Practical example
Create a confirmed-hit spark that differs from a blocked-hit effect and despawns correctly during replay.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [combat-vfx](../../references/arena/combat-vfx.md), [readability](../../references/arena/readability.md). Keep the existing workflow; do not load unrelated arena material.
