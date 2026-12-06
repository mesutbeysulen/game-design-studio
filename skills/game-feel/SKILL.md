---
name: game-feel
description: "Use when asked to improve input response, movement, impact, camera and reward feedback without changing game identity."
---

# Game Feel

## Purpose and triggers
Improve input response, movement, impact, camera and reward feedback without changing game identity.

## Required inputs
Input/state code, baseline capture, frame-time distribution, mechanic intent and comfort preferences.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Event-to-feedback timing map, focused implementation, settings and before/after runtime evidence.

## Execution workflow
Measure the current interaction. Identify the smallest meaningful timing change. Tune buffering/coyote time only when genre-appropriate. Coordinate animation, hit stop, camera, VFX, sound and haptics by event priority. Keep feedback independent from simulation clocks. Evaluate at normal play speed with effects reduced or off.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/feel-audio.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Responsiveness improved without unintended mechanic changes; no excessive shake/flash; paused visuals do not corrupt simulation.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Shake on every action; feedback delaying input; fighter timing reused unchanged in a calm puzzle.

## Practical example
A puzzle match resolves logically immediately while a brief reward animation can be skipped by the next valid input.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [impact](../../references/arena/impact.md), [movement](../../references/arena/movement.md). Keep the existing workflow; do not load unrelated arena material.
