---
name: combat-design
description: "Use when asked to design and validate combat readability, frame data, hit/hurt volumes and counterplay."
---

# Combat Design

## Purpose and triggers
Design and validate combat readability, frame data, hit/hurt volumes and counterplay.

## Required inputs
Existing combat rules, tick rate, input buffering, character roles, hitbox data and network authority model.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Attack timing tables, telegraph/counterplay rules, debug hitbox captures and deterministic combat tests.

## Execution workflow
Record startup/active/recovery in simulation ticks. Define interruption, invulnerability, hit stop and cancel windows. Keep collision and damage authoritative. Match visual contacts to hit volumes without deriving simulation from art bounds. Test simultaneous hits, whiffs, trades, multi-hit deduplication and latency.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/multiplayer.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Every attack has readable intent and documented counters; collision/timing deterministic; no client animation authority.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Animations secretly changing frame advantage; effects hiding hitbox mismatch; balancing from a single demonstration.

## Practical example
A platform fighter heavy attack starts its hitbox on tick 12 regardless of render frame rate or client playback speed.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [frame-data](../../references/arena/frame-data.md), [collision](../../references/arena/collision.md), [archetypes](../../references/arena/archetypes.md), [readability](../../references/arena/readability.md). Keep the existing workflow; do not load unrelated arena material.
