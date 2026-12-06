# Combat regression testing

## Terminology
Golden replay: approved input/outcome sequence. Metamorphic test: transformation with expected relation. Oracle: source of expected truth. Boundary test: behavior at transition edges.

## Production standards
Version rules, builds, seeds and expected events. Cover interactions rather than merely move existence. Keep gameplay QA separate from art sign-off.

## Implementation patterns
Capture per-tick hashes and attack event IDs from the real engine. Test mirrored positions, side swaps, render-rate changes and cosmetic permutations. Approve baseline changes only with an explained rule change.

## Anti-patterns
Automatically replacing goldens on failure; checking only end state; deterministic self-comparison from one execution; synthetic fixture success presented as gameplay proof.

## Practical example
Replay parry on active tick−1, tick and tick+1; assert exact hit, stun, resource and KO events. Mirror positions and expect mirrored velocity, not identical coordinates.

## Automated validation
Run static schemas, CLI failure codes, frame bounds, replay comparison, engine interaction corpus, rollback and artifact integrity in CI.

## Visual quality gates
Review contact sheets and video at first divergent tick; compare telegraphs, collision and HUD simultaneously.

## Measurable acceptance
All critical regression cases pass on supported target builds; unexplained baseline changes and unreviewed visual captures block release.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
