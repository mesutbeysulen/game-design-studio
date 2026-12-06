# Combat readability and telegraphing

## Terminology
Telegraph: advance indication of action. Visual hierarchy: priority ordering. Silhouette: outer shape. Occlusion: information hidden by another element. Threat envelope: space/time where an attack can connect.

## Production standards
Allocate strongest contrast to actionable threats; distinguish friendly/enemy by shape or marker as well as color. Keep backgrounds subordinate. Evaluate native game zoom, not only concept art.

## Implementation patterns
Separate threat, hit confirm and decorative render layers. Track telegraph tick and duration in move data; suppress cosmetic opacity near active threats through an approved rule.

## Anti-patterns
Long decorative windups that do not match activation; red/green-only teams; hit flashes hiding follow-up startup.

## Practical example
Use a directional weapon windup plus a distinct audio cue for a committed lunge; permit a reduced-effects mode that retains its threat indicator.

## Automated validation
Capture worst-case four-player overlap and measure threat occlusion across frames; run blinded cue recognition with build and sample size recorded.

## Visual quality gates
Review clutter, color-vision simulations, muted audio, small screen, light/dark stages and spectator mode.

## Measurable acceptance
Project example target: ≥90% threat recognition in a preregistered 20-trial task; zero essential cues removed in reduced-effects mode. Treat threshold as a proposed budget, not universal law.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
