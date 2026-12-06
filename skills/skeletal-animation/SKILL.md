---
name: skeletal-animation
description: "Use when asked to rig and animate layered 2D or 3D characters when deformation and reuse suit the style."
---

# Skeletal Animation

## Purpose and triggers
Rig and animate layered 2D or 3D characters when deformation and reuse suit the style.

## Required inputs
Layered or mesh source, rest pose, pivot/joint map, target engine/version, clip list and license constraints.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Editable rig, bone naming and hierarchy, weights/constraints, clip exports, deformation tests and runtime import evidence.

## Execution workflow
Select native Godot skeletons, Unity 2D Animation, Blender or licensed Spine based on existing stack. Inspect coverage behind joints. Build hierarchy, constrain degrees of freedom and establish rest pose. Weight and test extremes before animating. Bake unsupported constraints only on export copy. Verify bind pose, scale, handedness, IK and attachment alignment in the engine.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/animation.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No limb tearing at extremes; weights normalized; constraints export correctly; skeleton/editor/runtime versions match; source rig remains editable.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
JSON bone list called a working rig; unsupported constraints silently dropped; Spine compatibility claimed without licensed runtime testing.

## Practical example
Rig a modular RPG character and test two-handed weapon reach and costume swaps before exporting walk clips.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [character-art](../../references/arena/character-art.md). Keep the existing workflow; do not load unrelated arena material.
