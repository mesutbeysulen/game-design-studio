# Movement physics and responsive controls

## Terminology
Coyote time: permitted jump after leaving ground. Input buffer: queued action window. Jump squat: pre-takeoff ticks. Fast fall: accelerated descent. Air drift: lateral aerial control. Dead zone: input range ignored as noise.

## Production standards
Document units, acceleration, friction, gravity, terminal speed, jump resources, ledge and wall rules. Distinguish input sampling, simulation acceptance and display latency.

## Implementation patterns
Sample device input into tick-indexed commands; apply explicit priority for simultaneous jump/dodge/attack. Store buffered command expiry and consumed flags in rollback state. Keep render interpolation outside simulation.

## Anti-patterns
Variable-delta competitive physics; duplicated buffered attacks after rollback; engine default drag that differs by tick rate.

## Practical example
At 60Hz a 3-tick buffer is 50ms of acceptance, not a 50ms total input-latency claim. Replay a press one tick before landing and verify single jump consumption.

## Automated validation
Sweep buffer and coyote boundaries; test slope/one-way platforms, edge landings, analog extremes, controller disconnect and 30/60/120Hz render rates.

## Visual quality gates
Foot plants and landing anticipation agree with collision; no visual stutter under prediction corrections.

## Measurable acceptance
Identical input tapes produce identical sim hashes at every render rate; measured input-to-display p95 meets the approved device budget.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
