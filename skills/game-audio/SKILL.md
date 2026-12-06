---
name: game-audio
description: "Use when asked to create, select and integrate music, ambience and event sound feedback."
---

# Game Audio

## Purpose and triggers
Create, select and integrate music, ambience and event sound feedback.

## Required inputs
Audio guidelines, event map, licenses, target mix, middleware/engine and available authoring tools.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Editable sources/stems where available, licensed runtime cues, bus routing, variation/concurrency rules and capture.

## Execution workflow
Check existing cues and provenance. Use available audio tools or report missing capability. Assign mix priorities and bus control. Trim clicks with appropriate fades, align transients, limit concurrent voices and avoid accidental repetition. Test mute, pause, resume, transitions and device speakers/headphones.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/feel-audio.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No clipping or harsh transient accumulation; important gameplay cues audible; file rights recorded; loops and transitions clean.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
File existence called audio QA; music drowning out telegraphs; normalization applied blindly to all cues.

## Practical example
A puzzle combo layers bounded variations without increasing total loudness on every chain.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [impact](../../references/arena/impact.md), [readability](../../references/arena/readability.md). Keep the existing workflow; do not load unrelated arena material.
