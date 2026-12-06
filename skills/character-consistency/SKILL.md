---
name: character-consistency
description: "Use when asked to compare and repair identity drift across poses, skins, animations or sessions."
---

# Character Consistency

## Purpose and triggers
Compare and repair identity drift across poses, skins, animations or sessions.

## Required inputs
Approved character master and hashes, candidate views/frames, landmark and palette tolerances.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Comparison contact sheet, per-frame discrepancy list, repaired candidates and updated provenance.

## Execution workflow
Load only the relevant character bible entry. Normalize inspection scale without altering authored proportions. Compare silhouette, face landmarks, accessories, outline weight, light direction and palette. Use objective pixel checks only for applicable invariant features. Repair failing frames against the same master; inspect transitions after repair.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/visual-qa.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Canonical landmarks remain identifiable; intentional deformation is documented; reviewer explicitly approves identity preservation.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Pixel similarity presented as identity proof; rejecting squash/stretch because pixels differ; silently replacing the canonical reference.

## Practical example
Repair a disappearing belt buckle in attack frames 4–6 without regenerating approved idle frames.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [character-art](../../references/arena/character-art.md), [cosmetics-store](../../references/arena/cosmetics-store.md). Keep the existing workflow; do not load unrelated arena material.
