# Deterministic simulation

## Terminology
Determinism: identical initial state plus inputs yields identical state. Fixed point: scaled integer representation. Canonical serialization: stable byte encoding. State hash: checksum for divergence detection.

## Production standards
Fix tick order, arithmetic, rounding, PRNG algorithm and collision ordering. Snapshot all gameplay state including RNG, timers, input buffers, spawn IDs and hit history. Integer math still needs overflow and division conventions across languages.

## Implementation patterns
Use explicit integer widths and saturating/wrapping policy; sort entities by stable IDs. Hash canonical serialized state with schema/build/rules version. Render, audio, wall-clock and thread completion order stay outside gameplay.

## Anti-patterns
Assuming fixed delta makes floating-point physics deterministic; missing RNG in save state; unordered maps; serializing memory padding.

## Practical example
Replay the same input tape in ARM64 release and x86-64 release, compare each tick hash, and dump first divergent entity fields.

## Automated validation
Run arena.py replay on independently captured traces. Add save/load round trips, long runs, debug/release and supported architecture matrices.

## Visual quality gates
During replay, animation phase and hit confirmation agree with deterministic state; render interpolation never alters collisions.

## Measurable acceptance
Zero hash divergence across supported builds and replay corpus; 100% gameplay state survives save/load; external traces required for cross-platform claims.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
