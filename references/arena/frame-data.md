# Combat design and frame data

## Terminology
Startup: ticks before first active hit. Active: collision-enabled interval. Recovery: commitment after active ends. Hit confirm: choose follow-up after confirming contact. Frame advantage: defender actionable tick minus attacker actionable tick.

## Production standards
Use zero-based half-open intervals [start,end). Separate simulation ticks from render frames and hitstop from move duration. Declare contact tick, whiff, block/parry, armor and cancel conditions.

## Implementation patterns
Drive move phases from an integer tick counter. Author animation markers against this timeline; do not allow an animation event to deal authoritative damage. For hit at tick h, compare both actionable ticks including asymmetric freezes.

## Anti-patterns
Off-by-one inclusive intervals; claiming a combo from hitstun alone; treating startup as the first-active frame number across conflicting conventions.

## Practical example
startup=5, active=3, recovery=12 means active ticks 5,6,7 and first actionable tick 20 without cancels/freezes. Hitstun 14 on contact tick 5 does not by itself establish safety.

## Automated validation
Run arena.py validate and frames. Add target-engine first/last-active and cancel-boundary tests at tick−1, tick, tick+1.

## Visual quality gates
Frame-step contact captures with volume overlay; windup and recovery readable at normal speed.

## Measurable acceptance
All moves have valid intervals and documented counterplay; engine contact ticks equal data; zero undocumented cancels.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
