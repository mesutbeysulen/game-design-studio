# Arena quality rubric

Use all 19 domain IDs in `examples/arena-toolkit/review-template.json`. Explicitly mark inapplicable domains with a rationale. Never silently omit a domain. Each domain reference supplies technical checks and visual gates; record actual evidence rather than estimates.

## Anchors and evidence

- **0:** observed fundamental failure of the applicable requirement.
- **25:** partial implementation with reproducible severe defects.
- **50:** main path works; important scenarios or production systems fail.
- **75:** representative scenarios pass; bounded documented issues remain.
- **100:** every agreed acceptance criterion passes for the declared build/device/scenario scope.

Intermediate scores require a written rationale. A visual-judgment score is a reviewer judgment supported by screenshots/video and tested viewing conditions. A measured score cites the actual metric, target, capture and tool version; schema validity is not a measure of artistic quality. Unknown values stay null/unassessed.

The CLI reports the unweighted mean of assessed applicable domains and coverage (assessed/applicable). It never divides unassessed domains in as zeros. `release_ready` is an evidence gate, not a commercial success prediction: all applicable domains must be assessed, all critical invariants must score 100, and the assessed mean must reach the review's approved `minimum_score`. Critical domains are collision, authority, determinism, rollback and regression when applicable. A low-quality visual score cannot be hidden by strong performance through a zero release threshold; choose the threshold with the project owner before review.

Evidence paths are confined to the supplied project root. The CLI checks existence and structure, not truth. The agent must inspect each visual artifact and corroborate measured claims. An unreviewed gameplay video is not visual sign-off. Do not mark determinism or rollback inapplicable merely to avoid a failing test in a game that uses them.

Recommendations: rank confirmed integrity/authority and crash defects first, then gameplay readability/responsiveness, then aesthetics. Include impact (1–5), effort (person-days range), regression risk (1–5), confidence and dependency. Use `(impact * confidence) / effort` only as a planning aid; hard release blockers override rankings. Compare scores only under identical criteria, applicability, budgets and capture conditions.

Use the existing `gds.py audit` report separately for its supported high-level art/animation/UX categories; link this detailed arena rubric as evidence. Do not feed this distinct schema directly to the generic report command.
