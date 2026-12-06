---
name: multiplayer-netcode
description: "Use when asked to implement or diagnose server authority, deterministic simulation, rollback, input prediction, reconciliation or desynchronization."
---

# Multiplayer Netcode

## Purpose and triggers
Implement or diagnose server authority, deterministic simulation, rollback, input prediction, reconciliation or desynchronization. Extend the existing production pipeline; preserve the game's rules and visual identity.

## Required inputs
Repository root, requested change, engine/build/platform, authoritative rules, tick rate, identity documents, available runtime and evidence. Inspect unknowns; do not invent measurements.

## Expected outputs
A scoped implementation plan, versioned contracts or patches, reproducible checks, evidence links, remaining blockers and updated project knowledge.

## Execution workflow
Identify authority and transport first. Document tick and input acceptance rules, snapshot completeness, confirmation frontier and late-input policy. Add canonical hashes and stable event IDs. Implement correction with bounded history. Run delay fixtures, then target-engine packet loss/jitter/reorder tests and cross-platform replay comparisons. Keep visual smoothing in multiplayer-animation.

## Production practices and tool selection
Load only the relevant reference below; use existing game-director routing, asset tools and engine adapter. Run `python3 <plugin>/scripts/arena.py --help` without reading its entire source. Tool absence blocks the affected result. Never substitute generic art or synthetic metrics for production evidence.
- [authority](../../references/arena/authority.md) for authority tasks.
- [determinism](../../references/arena/determinism.md) for determinism tasks.
- [rollback](../../references/arena/rollback.md) for rollback tasks.

## Engine considerations
Read [engine integration](../../references/arena/engine-integration.md) only for implementation. Reuse the detected engine adapter. Physics callbacks, animation events and render delta must not silently become gameplay authority. Fixed tick does not prove cross-platform determinism.

## Quality gates and validation
Run the applicable CLI and target-engine scenarios in [workflows](../../references/arena/workflows.md). Require exact replay agreement where determinism is claimed. Inspect actual gameplay, two team palettes, both facings and worst-case overlap for visual work. Use [rubric](../../references/arena/rubric.md) for audits; missing evidence remains unassessed.

## Common failure patterns
Copying franchise assets or formulas; importing all references; changing unrelated rules; claiming a synthetic fixture validates shipping netcode or balance; accepting screenshots without build/scenario metadata.

## Practical example
A client repeats a KO after correction: record event IDs and confirmation frontier, test replay delivery and irreversible outcome deduplication. Do not change physics to hide the effect.

## Definition of done
Authorized implementation and reusable artifacts exist; relevant tests pass; identity and architecture are preserved; runtime evidence supports the result. State blocked/unverified portions explicitly. Save only changed knowledge and validate only affected areas plus required regressions.
