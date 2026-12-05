# Authoritative simulation and presentation

Simulation owns movement, collision, damage, invulnerability, cooldowns, spawn/death and game outcomes. Animation presents state; it cannot award damage from clip callbacks or root transforms. Replicate compact state/tick/event identifiers rather than every visual bone unless the existing protocol requires it.

Local prediction may show reversible movement or anticipation. Confirmed events use stable IDs (match/epoch, entity, tick, sequence) and bounded deduplication state. Separate local prediction IDs from server IDs or reconcile them explicitly. Clear queues on respawn/new epoch. Do not replay old sounds/haptics after reconnect. Correct visual pose smoothly within a bounded window without altering authoritative outcomes.

Test matrix: zero latency, moderate/high RTT, jitter, loss, reordering, duplicate events, late join, correction during attack, reconnect, variable render FPS and pause. Record chosen values from the project's network budget; no universal acceptable RTT. Verify server state independent of presentation. Compare both clients and server logs; a single-process fixture is protocol logic coverage, not real network proof.

Combat frame data uses simulation ticks. Startup/active/recovery, hit stop, cancel windows and invulnerability have explicit owners. Visual weapon reach must agree with debug hit volumes; image bounds are not collision definitions. Test whiffs, trades, multi-hit dedup, interrupted attacks and simultaneous contacts.
