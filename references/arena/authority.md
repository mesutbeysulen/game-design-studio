# Server-authoritative multiplayer architecture

## Terminology
Authority: final decision maker. Prediction: speculative client simulation. Reconciliation: correction to authority. Snapshot: encoded state. Input sequence: monotonic identifier. Lag compensation: bounded historical adjudication.

## Production standards
Clients request actions; the server validates tick, sequence, rate, ownership and resources. Decide late-input policy explicitly. Server authority does not imply rollback and rollback does not imply peer-to-peer.

## Implementation patterns
Transport authenticated tick-indexed inputs; reject future/out-of-window/duplicate commands. Server simulates canonical state and publishes acknowledged input sequence with state. Client restores snapshot and replays unacknowledged inputs.

## Anti-patterns
Trusting client positions/hits; accepting arbitrary past commands; rewriting confirmed outcomes after unbounded rewind; using client wall clocks for cooldown.

## Practical example
A server allows input ticks within an approved window, rejects a second command for an already committed tick, and acknowledges last processed sequence.

## Automated validation
Fuzz malformed/rate-limited inputs, spoofed actor IDs, duplicate/reordered commands, reconnect, disconnect and version mismatch; assert resources cannot go negative.

## Visual quality gates
Show correction frequency and magnitude in debug HUD; no repeated hit flashes or inconsistent final stocks.

## Measurable acceptance
All damage/stock/entitlement mutations are authoritative; invalid input corpus causes zero state mutation and no crash; history and bandwidth are bounded.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
