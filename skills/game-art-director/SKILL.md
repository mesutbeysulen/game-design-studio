---
name: game-art-director
description: "Use when asked to establish or refine art direction when requested, or resolve observed style drift"
---

# Game Art Director

## Purpose and triggers
Establish or refine art direction when requested, or resolve observed style drift; preserve approved identity.

## Required inputs
Existing screenshots and source art, target audience, camera, device constraints and explicit redesign authorization if changing identity.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Art bible with approved reference hashes, visual rules, material/lighting palette, asset brief and review criteria.

## Execution workflow
Inventory canonical references. Compare silhouette, value grouping and composition at gameplay scale. Propose constrained alternatives only for unresolved areas. Obtain identity decisions, then record measurable proportion/palette/outline rules. Produce one representative approved sample before scaling. Review against gameplay backgrounds and UI.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/art-production.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Readability at target camera distance; characters separate from backgrounds; approved palette and lighting; no silent identity changes.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Mood boards without production rules; copying another game identity; presentation renders that hide gameplay-scale problems.

## Practical example
A puzzle retains its flat warm palette while adding distinct shape coding for color-blind players.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.
