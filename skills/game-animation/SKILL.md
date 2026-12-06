---
name: game-animation
description: "Use when asked to create or improve sprite, skeletal, procedural or 3D animation clips and transitions."
---

# Game Animation

## Purpose and triggers
Create or improve sprite, skeletal, procedural or 3D animation clips and transitions.

## Required inputs
Animation bible, gameplay state graph, frame/tick timing, rig or frames, key poses and interruption rules.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Clip/event table, editable clips, transition graph, preview and runtime validation.

## Execution workflow
Choose method from art and engine constraints. Block readable keys, then anticipation, contact and recovery. Apply timing, spacing, arcs, squash/stretch, overlap, follow-through and secondary motion without obscuring gameplay. Tune transitions and interruption cases. Separate loops and one-shots; record durations and loop points. Test at normal, slow and variable frame rates.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/animation.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Foot contacts and root motion coherent; strong silhouettes; no loop pop or transition snap; gameplay events match simulation timing.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Every clip uniformly retimed; anticipation adding unrequested input delay; animation callbacks driving multiplayer damage.

## Practical example
An arcade jump has distinct takeoff, apex and landing states and can interrupt into hurt without a pose discontinuity.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [character-art](../../references/arena/character-art.md), [frame-data](../../references/arena/frame-data.md). Keep the existing workflow; do not load unrelated arena material.
