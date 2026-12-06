# Competitive balance and counterplay

## Terminology
Matchup: character pair interaction. Win rate: wins over defined denominator. Confidence interval: uncertainty estimate. Selection bias: nonrepresentative users. Counterplay: an actionable answer; fairness is not identical characters.

## Production standards
Segment by skill, map, mode, region, side, patch and policy. Track draws separately. Test dominant loops and unwinnable recovery states before aggregate win rates. Treat bot results as hypotheses.

## Implementation patterns
Use paired seeds and swapped sides; hold out policies and scenarios. Change one balance variable at a time where possible; record effect size and uncertainty. Revert when counters disappear.

## Anti-patterns
Balancing from ten matches; pooling novice/expert cohorts; forcing 50% for every matchup; interpreting a confidence interval as proof of fairness.

## Practical example
Compare a heavy move recovery change on whiff-punish frequency and matchup outcomes, then validate with expert playtests; retain versioned before/after input tapes.

## Automated validation
Run repeated headless target-game policy cohorts; flag extreme matchup intervals and loop frequency. arena.py bots is only a labeled 1D proxy example.

## Visual quality gates
Both players can perceive opportunity and risk; no deceptive startup or invisible defensive resources.

## Measurable acceptance
Each proposed balance change has reproducible evidence and counterplay scenarios; no release based solely on proxy bots; sample size/policy coverage disclosed.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
