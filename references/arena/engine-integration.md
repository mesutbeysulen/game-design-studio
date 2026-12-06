# Engine integration contract

This package supplies contracts, inspectors and synthetic examples, not a drop-in networking transport. Implement adapters in the target repository and use its existing build/test commands. Never replace established physics or authority without a scoped migration.

| Engine | Simulation boundary | Evidence adapter |
|---|---|---|
| Godot | Fixed physics step; explicit tick commands; keep AnimationTree presentation outside damage resolution. Do not assume default physics is cross-platform deterministic. | Export canonical state after each authoritative tick; headless replay plus graphical run captures. |
| Unity | Fixed-step gameplay core; do not derive hit authority from Animator or render callbacks. Verify physics/order across builds. | Dedicated test assembly drives command tapes; serialize explicit fields, not object memory; profile player builds. |
| Unreal | Server gameplay owns damage and resources; montage/root motion requires deliberate authority integration. | Automation scenarios and dedicated-server traces; check prediction/resim budgets in packaged builds. |
| Custom/Swift/Flame/JS | Integer or verified deterministic core, explicit update order, render interpolation separate. | Expose equivalent reset/save/load/step/observe/capture methods and run native device tests. |

## Adapter interface (implementation contract, not an installed engine API)

```python
class TargetArena:
    def reset(self, seed, rules): ...
    def save(self): ...             # includes RNG, buffers, timers, contacts
    def load(self, snapshot): ...
    def step(self, tick_inputs): ... # exactly one tick; no presentation side effects
    def canonical_state(self): ... # stable serialization and explicit units
    def events(self): ...           # stable IDs, predicted/confirmed status
    def observe(self, player): ...  # legal observation; no hidden future information
    def terminal(self): ...
```

Export `arena-trace.schema.json`: build, rules_hash, tick_hz, seed, frames with tick/state_hash/events. Two captures must come from independent executions. For cross-platform comparison, use a common simulation protocol build ID and record concrete binary/device IDs in companion evidence; never relabel incompatible versions to force comparison.

Export `arena-telemetry.schema.json` from target captures with budgets approved for that device. Samples use milliseconds, ticks and kilobits/second. Retain raw timing source, capture duration, instrument overhead and scenario in companion evidence. Keep replay and profiling capture data outside shipping assets.

Golden regression matrix: start/end active ticks; stun exit; hitstop exit; cancel boundaries; buffered input expiry; dodge/parry immunity; swept contact; multihit cooldown; trades; team damage; KO/respawn; disconnect; high-speed edge recovery; rollback correction; cosmetic invariance. Run only impacted slices during development and the full critical corpus before release.
