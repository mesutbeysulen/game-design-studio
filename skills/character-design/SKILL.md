---
name: character-design
description: "Use when asked to create original character concepts, reference sheets, turnarounds, weapons and modular parts."
---

# Character Design

## Purpose and triggers
Create original character concepts, reference sheets, turnarounds, weapons and modular parts.

## Required inputs
Role, silhouette, canonical art bible, gameplay scale, equipment, views, animation method and available generation/editing tool.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Editable approved master, front/side/back and action references, proportion landmarks, equipment attachment map and registry records.

## Execution workflow
Define role and silhouette tests. Check existing assets before generating. Use character prompt template with actual reference inputs. Generate a small concept batch within budget, review one master, then derive views. Separate limbs and equipment only when needed for the rig; paint occluded areas. Register source, provenance, pivots and runtime export.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/art-production.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Consistent proportions and costume landmarks across views; original design; readable weapon pose; no fused limbs or hidden missing anatomy.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Independent generations for every view; turnaround labels treated as proof of geometric consistency; flattened art advertised as editable layers.

## Practical example
Create a water fighter with the established head/body ratio and droplet horns, then inspect side and back views before rigging.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [character-art](../../references/arena/character-art.md), [archetypes](../../references/arena/archetypes.md). Keep the existing workflow; do not load unrelated arena material.
