# Competitive arenas and level design

## Terminology
Platform topology: reachable surfaces. Blast-zone distance: travel to KO boundary. Recovery route: path back to safety. Stage control: advantageous space ownership. Counterpick: alternate map selected by match rules.

## Production standards
Build movement-envelope tests before decoration. Document symmetry, spawn fairness, camera bounds, hazards, one-way surfaces and legal ranked variants.

## Implementation patterns
Store collision geometry separately from visuals. Build a reachability graph with the worst supported recovery budget; sample launch outcomes from each relevant zone.

## Anti-patterns
Invisible collision lips; perspective art disagreeing with floor; unreachable recovery for one archetype; unreviewed moving hazards in ranked.

## Practical example
A three-platform arena tests both starting sides and every character recovering from each ledge at low/high damage.

## Automated validation
Replay edge grabs, one-way drops, spawn protection, offscreen KOs and platform motion; compare side-swapped match cohorts.

## Visual quality gates
Foreground props never hide fighters or landable edges; camera keeps current threats readable without exposing unfinished background.

## Measurable acceptance
Every legal spawn and recovery route passes target-engine tests; no stuck state in approved movement sweep; stage-side skew is investigated with uncertainty rather than assumed balanced.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
