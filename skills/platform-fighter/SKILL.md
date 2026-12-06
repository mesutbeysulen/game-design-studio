---
name: platform-fighter
description: "Use when asked to design, audit or implement platform fighters, action arenas, recovery systems, movement physics, archetypes and competitive stages."
---

# Platform Fighter

## Purpose and triggers
Design, audit or implement platform fighters, action arenas, recovery systems, movement physics, archetypes and competitive stages. Extend the existing production pipeline; preserve the game's rules and visual identity.

## Required inputs
Repository root, requested change, engine/build/platform, authoritative rules, tick rate, identity documents, available runtime and evidence. Inspect unknowns; do not invent measurements.

## Expected outputs
A scoped implementation plan, versioned contracts or patches, reproducible checks, evidence links, remaining blockers and updated project knowledge.

## Execution workflow
Inspect rules, identity and movement code. Map neutral/advantage/recovery and existing counterplay. Choose stock or health rules from the project, not genre assumptions. Version a moveset contract, run static validation, then implement a small authorized slice and replay it in the target engine. Route art, HUD and VFX to existing skills only when needed.

## Production practices and tool selection
Load only the relevant reference below; use existing game-director routing, asset tools and engine adapter. Run `python3 <plugin>/scripts/arena.py --help` without reading its entire source. Tool absence blocks the affected result. Never substitute generic art or synthetic metrics for production evidence.
- [platform-design](../../references/arena/platform-design.md) for platform design tasks.
- [archetypes](../../references/arena/archetypes.md) for archetypes tasks.
- [movement](../../references/arena/movement.md) for movement tasks.
- [arena-levels](../../references/arena/arena-levels.md) for arena levels tasks.

## Engine considerations
Read [engine integration](../../references/arena/engine-integration.md) only for implementation. Reuse the detected engine adapter. Physics callbacks, animation events and render delta must not silently become gameplay authority. Fixed tick does not prove cross-platform determinism.

## Quality gates and validation
Run the applicable CLI and target-engine scenarios in [workflows](../../references/arena/workflows.md). Require exact replay agreement where determinism is claimed. Inspect actual gameplay, two team palettes, both facings and worst-case overlap for visual work. Use [rubric](../../references/arena/rubric.md) for audits; missing evidence remains unassessed.

## Common failure patterns
Copying franchise assets or formulas; importing all references; changing unrelated rules; claiming a synthetic fixture validates shipping netcode or balance; accepting screenshots without build/scenario metadata.

## Practical example
An existing fighter has unreliable ledge recovery: inspect jump resources, select movement and arena-levels references, replay both sides at resource boundaries; preserve server authority.

## Definition of done
Authorized implementation and reusable artifacts exist; relevant tests pass; identity and architecture are preserved; runtime evidence supports the result. State blocked/unverified portions explicitly. Save only changed knowledge and validate only affected areas plus required regressions.
