# Automated bot-based balance simulation

## Terminology
Policy: action-selection strategy. Seed: repeatable randomness. Self-play: policies against each other. Exploitability: susceptibility to a counter-policy. Curriculum: staged scenario difficulty.

## Production standards
Include rushdown, spacing, defense and recovery policies; limit observations to legal player-visible state and model reaction delay. Separate training and evaluation seeds. Never equate bot strength with human fairness.

## Implementation patterns
Provide an adapter reset(seed,rules), observe(player), step(inputs), terminal(), export_trace(). Use actual authoritative simulation. Pair seeds and swap sides; save failing scenario inputs and policy versions.

## Anti-patterns
Omniscient bots reacting to hidden startup internals; one policy missing a dominant strategy; first-move-only proxy sold as complete moveset testing.

## Practical example
The included CLI runs an explicit integer 1D duel proxy with two characters, seeded stochastic attacks, swapped sides, draws and Wilson intervals; it demonstrates harness plumbing only.

## Automated validation
Check seed reproducibility, side accounting, timeout/draw reporting, illegal input rejection and policy diversity. Replay surprising results in target engine.

## Visual quality gates
Watch representative wins, losses and exploits at normal speed; detect bot-only behavior and impossible reaction timing.

## Measurable acceptance
Production reports identify engine/build, policy versions, seeds, sample size, maps and confidence intervals; synthetic reports remain labeled exploratory.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
