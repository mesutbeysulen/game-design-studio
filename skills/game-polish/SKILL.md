---
name: game-polish
description: "Use when asked to coordinate final targeted polish and release readiness after core gameplay works."
---

# Game Polish

## Purpose and triggers
Coordinate final targeted polish and release readiness after core gameplay works.

## Required inputs
Current audit, known defects, release scope, device matrix, performance budgets and identity lock.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Turkish quality report
For every quality audit, run `python3 <plugin>/scripts/gds.py audit <project> <evidence.json>`. It automatically saves a Turkish HTML report and JSON snapshot. Use `--before <previous-evidence.json>` for a comparable baseline; `--genre` overrides the auto-selected weighting profile. Read [report rules](../../references/quality-report.md) only when auditing. Missing evidence stays unassessed; never infer P0 from a low score.

## Expected outputs
Prioritized polish checklist, completed fixes, regression evidence and explicit unresolved release blockers.

## Execution workflow
Prioritize player-visible defects over new decoration. Route each issue to only its relevant discipline. Check onboarding, interruption, retry, victory, defeat, loading and exit. Retest affected assets and runtime scenarios. Aggregate evidence without hiding unassessed categories. Freeze approved outputs and record remaining risks.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/production.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No new identity drift or performance regression; all claimed fixes reproduced in runtime; missing devices/tools remain visible blockers.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Polish used to expand scope indefinitely; all-green report despite missing evidence; adding VFX to conceal poor timing.

## Practical example
A casual mobile release fixes safe-area clipping and resume audio before adding optional reward sparkle.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [regression](../../references/arena/regression.md), [impact](../../references/arena/impact.md). Keep the existing workflow; do not load unrelated arena material.
