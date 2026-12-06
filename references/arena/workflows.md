# Arena production lifecycle

## Initialize or audit
1. Inspect repository instructions, engine, gameplay loop, authority and identity through game-director. Reuse `.game-design/`; do not rewrite approved art.
2. Record authoritative rules and unknowns. Select a narrow specialty; keep at most three skill bodies loaded.
3. Copy `examples/arena-toolkit/review-template.json` to the project's review directory. Replace build and evidence paths. Unassessed is not zero or passed.
4. Export moves into `arena-combat.schema.json`, retaining richer native data in the engine. Run static validation and frame table. Do not import the demonstration values into a game.
5. Produce impact/effort/risk recommendations with evidence, affected owners, rollback plan and runtime acceptance scenario. P0 means a release-blocking defect such as authority bypass, not simply a low visual score.

## Design and implement
Approve intentional identity or core-rule changes. Implement the smallest gameplay slice, then art/animation phase alignment and presentation. Persist references to frame contracts, character roles, stage rules and HUD/cosmetic budgets in existing project bibles. Keep editable sources, runtime exports and capture evidence separate. Use existing asset caching and changed-file validation.

## Commands (from plugin root)

```bash
python3 scripts/arena.py validate examples/arena-toolkit/combat.json
python3 scripts/arena.py frames examples/arena-toolkit/combat.json
python3 scripts/arena.py rollback examples/arena-toolkit/combat.json --delay 6
python3 scripts/arena.py bots examples/arena-toolkit/combat.json --matches 200 --seed 7
python3 scripts/arena.py replay examples/arena-toolkit/trace-a.json examples/arena-toolkit/trace-b.json
python3 scripts/arena.py telemetry examples/arena-toolkit/telemetry.json
python3 scripts/arena.py rubric examples/arena-toolkit/review-template.json --root examples/arena-toolkit
```

The last command intentionally exits 1 because evidence is unassessed. Invalid inputs exit 2; failed checks exit 1. Successful synthetic commands do not certify a game. Save stdout to project review artifacts when needed.

## Test and polish
Wire a real [engine adapter](engine-integration.md). Record independent replay traces, device profiles and worst-case gameplay captures. Run packet-delay/loss/jitter/reorder tests against the actual networking layer; the bundled rollback fixture tests only fixed input delay. Conduct human playtests for counterplay and readability. Run cosmetic invariance and storefront sandbox tests before release.

## Release and live updates
Require all applicable rubric rows assessed, critical invariants passed, approved visual inspection and project release threshold. Include build/rules version, tested devices, uncovered platforms, known issues and rollback procedure. Preserve old replay contracts and patch cohort tags. Monitor correction rate, disconnects, dominant loops and tail latency after release; never auto-balance a live game from the sample bot harness.
