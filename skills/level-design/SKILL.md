---
name: level-design
description: "Use when asked to design or improve encounters, puzzle progression, platform routes and simulation/strategy spaces."
---

# Level Design

## Purpose and triggers
Design or improve encounters, puzzle progression, platform routes and simulation/strategy spaces.

## Required inputs
Core mechanics, player metrics, goals, difficulty targets, camera and current level evidence.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Annotated layout, encounter/puzzle rules, difficulty sequence, traversal metrics and playtest findings.

## Execution workflow
Define the skill or decision each section tests. Use measured movement ranges or puzzle rules. Prototype topology with clearly labeled blockout assets. Validate reachability/solvability with deterministic tests; then playtest readability and pacing. Include checkpoints, recovery paths and accessibility. Art pass follows validated layout.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/world-ui.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No softlocks; spawn/goal paths valid; difficulty progression justified by playtest; procedural seeds reproducible.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Art-first unplayable spaces; solver success presented as enjoyable design; identical pacing for puzzle and fighter.

## Practical example
A mobile puzzle introduces one rule, reinforces it, then combines it; preserve a deterministic solution replay.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [arena-levels](../../references/arena/arena-levels.md). Keep the existing workflow; do not load unrelated arena material.
