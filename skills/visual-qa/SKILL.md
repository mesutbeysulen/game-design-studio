---
name: visual-qa
description: "Use when asked to audit assets and actual gameplay visuals"
---

# Visual Qa

## Purpose and triggers
Audit assets and actual gameplay visuals; produce evidence-based comparisons and quality scores.

## Required inputs
Target build/device, canonical references, registered assets, acceptance criteria and reproducible scenarios.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Turkish quality report
For every quality audit, run `python3 <plugin>/scripts/gds.py audit <project> <evidence.json>`. It automatically saves a Turkish HTML report and JSON snapshot. Use `--before <previous-evidence.json>` for a comparable baseline; `--genre` overrides the auto-selected weighting profile. Read [report rules](../../references/quality-report.md) only when auditing. Missing evidence stays unassessed; never infer P0 from a low score.

## Expected outputs
Static report, contact sheets/previews, runtime captures, discrepancy list and evidence-linked audit.

## Execution workflow
Run registry validation and identity drift check. Select changed assets and affected scenes. Inspect contact sheets at native scale and animation loops. Capture real gameplay across state transitions, resolutions and worst-case density. Classify objective measurements separately from subjective ratings. Hash evidence and include scenario/build/device. Score only applicable assessed categories using the rubric.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/visual-qa.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No missing evidence scored zero or perfect; stale screenshots rejected; actual gameplay inspection required for implementation completion.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Headless smoke test called visual verification; generated mockup passed off as screenshot; screenshot diff mistaken for aesthetic judgment.

## Practical example
A clipped sword is a defect with a frame/path reference; an untested controller layout remains unassessed.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [readability](../../references/arena/readability.md), [regression](../../references/arena/regression.md). Keep the existing workflow; do not load unrelated arena material.
