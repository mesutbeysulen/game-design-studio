---
name: combat-testing
description: "Use when asked to create combat regression suites, replay comparisons, telemetry budget checks or release evidence for arena games."
---

# Combat Testing

## Purpose and triggers
Create combat regression suites, replay comparisons, telemetry budget checks or release evidence for arena games. Extend the existing production pipeline; preserve the game's rules and visual identity.

## Required inputs
Repository root, requested change, engine/build/platform, authoritative rules, tick rate, identity documents, available runtime and evidence. Inspect unknowns; do not invent measurements.

## Expected outputs
A scoped implementation plan, versioned contracts or patches, reproducible checks, evidence links, remaining blockers and updated project knowledge.

## Execution workflow
Validate frame contracts; capture independent engine input tapes, canonical per-tick hashes and event streams. Test phase boundaries, trades, immunity, multihits, KO, render-rate and cosmetic invariance. Compare compatible traces and fail on first divergence. Profile approved device budgets; inspect runtime videos before closing visual findings. Produce rubric coverage with unassessed gaps.

## Production practices and tool selection
Load only the relevant reference below; use existing game-director routing, asset tools and engine adapter. Run `python3 <plugin>/scripts/arena.py --help` without reading its entire source. Tool absence blocks the affected result. Never substitute generic art or synthetic metrics for production evidence.
- [regression](../../references/arena/regression.md) for regression tasks.
- [profiling](../../references/arena/profiling.md) for profiling tasks.
- [collision](../../references/arena/collision.md) for collision tasks.

## Engine considerations
Read [engine integration](../../references/arena/engine-integration.md) only for implementation. Reuse the detected engine adapter. Physics callbacks, animation events and render delta must not silently become gameplay authority. Fixed tick does not prove cross-platform determinism.

## Quality gates and validation
Run the applicable CLI and target-engine scenarios in [workflows](../../references/arena/workflows.md). Require exact replay agreement where determinism is claimed. Inspect actual gameplay, two team palettes, both facings and worst-case overlap for visual work. Use [rubric](../../references/arena/rubric.md) for audits; missing evidence remains unassessed.

## Common failure patterns
Copying franchise assets or formulas; importing all references; changing unrelated rules; claiming a synthetic fixture validates shipping netcode or balance; accepting screenshots without build/scenario metadata.

## Practical example
A collision change passes a final-state test but misses an intermediate trade: compare per-tick hashes/events and inspect the first divergent frame with hitbox overlay.

## Definition of done
Authorized implementation and reusable artifacts exist; relevant tests pass; identity and architecture are preserved; runtime evidence supports the result. State blocked/unverified portions explicitly. Save only changed knowledge and validate only affected areas plus required regressions.
