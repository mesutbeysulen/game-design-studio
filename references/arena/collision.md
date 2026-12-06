# Hitboxes, hurtboxes, stun, stop and knockback

## Terminology
Hitbox: offensive volume. Hurtbox: vulnerable volume. Hitstun: action restriction after contact. Hitstop: freeze used for impact. Knockback: launch velocity. DI: permitted directional influence. Disjoint: attack volume outside vulnerable body.

## Production standards
Separate pushbox, hitbox and hurtbox. Define teams, invulnerability, armor, clash, trades, multihit rehit delay and hit priority. Freeze policy must specify counters, projectiles and network tick progression.

## Implementation patterns
Collect contacts from pre-resolution state, sort by stable IDs, apply declared trade rules. Deduplicate by attack-instance/target/hit-index. Use swept collision for fast travel. Use deterministic integer math or verified deterministic physics.

## Anti-patterns
Deriving damage volumes from sprite bounds; applying damage every render frame; nondeterministic callback order; freezing the transport clock during hitstop.

## Practical example
Illustrative launch magnitude = base + damage_milli * growth / 1000, with explicit integer rounding and cap; direction comes from a lookup table and bounded DI. This is an original example, not a franchise formula.

## Automated validation
Test invulnerability boundaries, crossing volumes, simultaneous trades, multiple hurtboxes, high-speed tunneling, launch caps and damage monotonicity.

## Visual quality gates
Overlay volumes on startup/contact/recovery and both facings; perceived contact must agree with collision without disguising intentional disjoints.

## Measurable acceptance
One hit per eligible attack-instance/target/hit-index; no NaN/overflow; documented launch vectors match golden fixtures exactly.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
