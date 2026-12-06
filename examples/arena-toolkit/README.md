# Arena tooling fixtures

All data here is **synthetic**, and the named characters are illustrative originals. This directory is not a playable platform fighter. `combat.json` demonstrates frame/collision contracts; `trace-a.json` and `trace-b.json` are identical schema smoke fixtures, not independent game captures. `telemetry.json` contains fabricated samples and must never be reported as measured game performance.

The bot example is a bounded 1D HP duel proxy using first moves and immediate damage; it omits real startup contact, platforms, stun and knockback. The rollback example restores and re-simulates this proxy after delayed input. It does not test network transport, packet loss or production authority. Replace the step function with the target engine via the documented adapter before making game-quality claims.

See [workflow commands](../../references/arena/workflows.md) and [engine contract](../../references/arena/engine-integration.md). The review template intentionally remains unassessed and blocks release.
