# Platform fighter design

## Terminology
Neutral: neither player has established advantage. Advantage/disadvantage: pressure or recovery states. Stock: remaining life. Blast zone: elimination boundary. Edgeguard: intercept recovery. Ledge trap: constrain stage re-entry.

## Production standards
Choose stock, health, teams, hazards and recovery resources explicitly. Action arenas need not use damage-percent launches or ledge grabbing. Preserve the current ruleset; document ranked and casual variants separately.

## Implementation patterns
Version rules as data. Resolve KO once per authoritative tick, before respawn; use stable event IDs. Use a match state machine: warmup, active, sudden-death policy, results.

## Anti-patterns
Copying another game’s recovery system without its movement budget; treating all arena games as Smash; changing ranked hazards silently.

## Practical example
An original three-stock ruleset grants two jumps and one recovery charge; landing restores both, wall contact restores neither. A timer tie compares stocks then damage only if approved.

## Automated validation
Replay simultaneous blast-zone crossings and timeout on the same tick; test every respawn and disconnect branch.

## Visual quality gates
At match zoom, players identify remaining resources and the reason for elimination; inspect doubles and spectator captures.

## Measurable acceptance
Every match end resolves exactly once; every ruleset branch has a replay fixture; all unapproved rule changes block release.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
