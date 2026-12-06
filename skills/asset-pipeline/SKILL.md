---
name: asset-pipeline
description: "Use when asked to build or maintain asset import, provenance, cache, naming, atlas and source/runtime workflows."
---

# Asset Pipeline

## Purpose and triggers
Build or maintain asset import, provenance, cache, naming, atlas and source/runtime workflows.

## Required inputs
Engine/version, existing importer, editable sources, registry, budgets and build reproducibility requirements.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Asset registry, generation specs, deterministic runtime exports, import settings and validation results.

## Execution workflow
Inspect current pipeline before adding tools. Keep editable sources and runtime outputs distinct. Hash source/reference/provider/version/settings to reserve generation once. Leave uncertain provider jobs pending. Validate alpha, dimensions, dependencies, pivots and provenance. Pack with the smallest suitable existing tool. Check changed assets plus dependents, then import and inspect the affected scenes.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/production.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Rebuild traceable; duplicate generation prevented; dependency closure checked; files contain no embedded credentials.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Cache keyed only by prompt; source overwritten by compression; atlas format mislabeled as Unity/Spine export.

## Practical example
Changing a hero reference invalidates its generation key and dependent atlas while unrelated backgrounds remain reusable.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [cosmetics-store](../../references/arena/cosmetics-store.md). Keep the existing workflow; do not load unrelated arena material.
