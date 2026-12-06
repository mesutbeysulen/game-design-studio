# Combat VFX and cosmetic KO effects

## Terminology
Startup cue: predicts threat. Contact burst: confirms hit. Trail: motion visualization. KO cosmetic: non-gameplay elimination presentation. Overdraw: repeated shading of the same pixels.

## Production standards
Classify each effect as gameplay or decorative. Cosmetic KO effects must not change collision, timing, camera authority or visibility of surviving fighters.

## Implementation patterns
Spawn KO cosmetics only after authoritative elimination; key by match/tick/victim/stock. Pool bounded emitters, use LOD and safe-area masks. Cancel speculative effects on correction.

## Anti-patterns
Pay-to-obscure cosmetics; particle collision driving damage; full-screen KO art hiding an active match; uncapped emitter counts.

## Practical example
A collectible comet KO exits behind the playfield UI; the standard KO marker remains and surviving players are never covered.

## Automated validation
A/B identical input replay with all cosmetics disabled/enabled; compare simulation hashes, cue event IDs and GPU captures.

## Visual quality gates
Review simultaneous KOs, overlapping ultimates, lowest quality setting, reduced effects and color-vision variants.

## Measurable acceptance
Bit-identical gameplay hashes across cosmetic permutations; project-defined overdraw and occlusion budgets pass at worst-case concurrency.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
