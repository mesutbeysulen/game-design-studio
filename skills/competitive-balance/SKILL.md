---
name: competitive-balance
description: "Use when asked to evaluate matchup fairness, counterplay, character tuning, bot self-play or automated balance simulations."
---

# Competitive Balance

## Purpose and triggers
Evaluate matchup fairness, counterplay, character tuning, bot self-play or automated balance simulations. Extend the existing production pipeline; preserve the game's rules and visual identity.

## Required inputs
Repository root, requested change, engine/build/platform, authoritative rules, tick rate, identity documents, available runtime and evidence. Inspect unknowns; do not invent measurements.

## Expected outputs
A scoped implementation plan, versioned contracts or patches, reproducible checks, evidence links, remaining blockers and updated project knowledge.

## Execution workflow
State the balance hypothesis and affected cohorts. Check counterplay before aggregate win rates. Establish engine adapter and multiple legal-observation policies. Run paired seeds with swapped sides and held-out scenarios. Report wins, draws, uncertainty and policy gaps. Propose the smallest tuning change; verify in expert playtests and target-game captures.

## Production practices and tool selection
Load only the relevant reference below; use existing game-director routing, asset tools and engine adapter. Run `python3 <plugin>/scripts/arena.py --help` without reading its entire source. Tool absence blocks the affected result. Never substitute generic art or synthetic metrics for production evidence.
- [balance](../../references/arena/balance.md) for balance tasks.
- [bots](../../references/arena/bots.md) for bots tasks.
- [archetypes](../../references/arena/archetypes.md) for archetypes tasks.

## Engine considerations
Read [engine integration](../../references/arena/engine-integration.md) only for implementation. Reuse the detected engine adapter. Physics callbacks, animation events and render delta must not silently become gameplay authority. Fixed tick does not prove cross-platform determinism.

## Quality gates and validation
Run the applicable CLI and target-engine scenarios in [workflows](../../references/arena/workflows.md). Require exact replay agreement where determinism is claimed. Inspect actual gameplay, two team palettes, both facings and worst-case overlap for visual work. Use [rubric](../../references/arena/rubric.md) for audits; missing evidence remains unassessed.

## Common failure patterns
Copying franchise assets or formulas; importing all references; changing unrelated rules; claiming a synthetic fixture validates shipping netcode or balance; accepting screenshots without build/scenario metadata.

## Practical example
Compare heavy recovery before/after using whiff-punish frequency and matchup cohorts. A first-move-only synthetic bot report is a harness smoke test, not evidence to nerf a character.

## Definition of done
Authorized implementation and reusable artifacts exist; relevant tests pass; identity and architecture are preserved; runtime evidence supports the result. State blocked/unverified portions explicitly. Save only changed knowledge and validate only affected areas plus required regressions.
