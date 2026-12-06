# Rollback netcode and synchronization

## Terminology
Prediction horizon: unconfirmed ticks simulated. Rollback depth: ticks restored and replayed. Input delay: intentional command deferral. Confirmation frontier: tick before which outcomes are final. Resimulation: stepping without rendering.

## Production standards
Choose client rollback under authority or deterministic P2P explicitly. Bound state history, late-input acceptance, correction cost and confirmation delay. Define behavior beyond the history window (resync/disconnect), never silently guess.

## Implementation patterns
Save pre-tick state. On input mismatch at t, restore t and replay through current tick using corrected inputs. Deduplicate stable event IDs; confirm irreversible KOs/rewards only behind the frontier. Separate cosmetic interpolation from gameplay correction.

## Anti-patterns
Calling snapshot interpolation rollback; replaying sounds/purchases during resim; trusting P2P GGPO as server-authority implementation; claiming packet-loss coverage from a delay-only test.

## Practical example
arena.py rollback exercises an 80-tick delayed-input fixture. For production, replace its state/step with your engine adapter and supply jitter, loss, duplication and reordering schedules.

## Automated validation
Test 0/2/6/12 tick delay plus engine-specific loss/jitter matrices, max-window boundaries, late corrections and desync recovery. Compare event streams as well as hashes.

## Visual quality gates
Capture remote/local views during repeated corrections; distinguish visible snapping from hit registration defects.

## Measurable acceptance
No final-state divergence or duplicate confirmed events; p99 resim cost fits tick budget at max depth; window-overflow behavior is explicit and tested.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
