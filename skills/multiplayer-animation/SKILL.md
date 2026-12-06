---
name: multiplayer-animation
description: "Use when asked to keep multiplayer visual animation coherent with server authority, prediction and correction."
---

# Multiplayer Animation

## Purpose and triggers
Keep multiplayer visual animation coherent with server authority, prediction and correction.

## Required inputs
Server tick/event protocol, client prediction model, snapshot interpolation, clip timing and reproducible network conditions.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Presentation contract, event identifiers, correction rules, replay/dedup tests and two-client runtime evidence.

## Execution workflow
Locate simulation ownership. Drive presentation from state/tick/event IDs. Predict reversible local feedback; reconcile authoritative snapshots. Deduplicate one-shot cues with stable IDs, handle late/out-of-order events and reset on respawn. Keep root motion, damage and cooldowns in simulation. Test latency/jitter/loss, correction, reconnect and variable render rate.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/multiplayer.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Animation cannot authorize damage; no duplicate irreversible cues; clients agree on authoritative outcomes; correction remains readable.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Animation end callback advances server state; local hit stop changes network tick; old events replay on reconnect.

## Practical example
Two clients see one confirmed hit cue for event match7:tick480:entity2:hit3 despite snapshot retransmission.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [rollback](../../references/arena/rollback.md), [impact](../../references/arena/impact.md). Keep the existing workflow; do not load unrelated arena material.
