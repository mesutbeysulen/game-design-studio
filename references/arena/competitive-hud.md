# Competitive HUD and UI

## Terminology
HUD: in-match state display. Safe area: unobscured device region. Information latency: delay before displayed state. Spectator clarity: ability to identify owner/team/state.

## Production standards
Prioritize player identity, team, stocks/health, resources, score and timer. Distinguish predicted damage from confirmed match result if needed. Support localization and accessible contrast.

## Implementation patterns
Bind HUD to a presentation model derived from snapshots. Stabilize player-slot assignment; animate only deltas with rollback-aware cancellation. Keep numeric data legible at target minimum resolution.

## Anti-patterns
Slot swaps on reconnect; hiding timers behind cosmetic banners; color-only identity; a victory panel shown before authoritative result.

## Practical example
Use portrait + shape badge + team color; reserve stable rows for stocks and resources, with reduced-motion transitions.

## Automated validation
Snapshot tests at min/max text lengths, safe-area insets, reconnect, spectator, overtime and simultaneous stock losses.

## Visual quality gates
Inspect actual device screenshots at 100% scale; ensure gameplay is not obscured by HUD, notches or purchase promotions.

## Measurable acceptance
No clipping in declared device/localization matrix; displayed confirmed score matches authority on every sampled update; all critical info readable without color.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
