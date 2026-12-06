# Gameplay telemetry and performance profiling

## Terminology
Tick budget: time available per sim step. p95/p99: tail quantiles. Frame pacing: consistency of presentation intervals. Correction magnitude: positional change after reconciliation. Cohort: comparable measurement group.

## Production standards
Measure CPU simulation, resim, render/GPU, input-to-display, allocation, network bandwidth and correction distributions on actual target devices. Do not average away spikes. Separate synthetic measurements.

## Implementation patterns
Record monotonic timestamps, build/device/scenario, stable event IDs and bounded sampled metrics. Use nearest-rank quantiles consistently; keep debug instrumentation overhead measured. Avoid personal identifiers.

## Anti-patterns
Comparing different devices as regression; reporting average FPS only; counting network send-to-receive as full input latency; treating instrumentation as free.

## Practical example
At 60Hz the total frame interval is about 16.67ms; reserve explicit resim headroom rather than spending the entire interval on baseline simulation. Budgets are project-specific.

## Automated validation
arena.py telemetry fails on p99 budget overruns and invalid data. Profile worst-case simultaneous effects and max rollback depth before/after a change.

## Visual quality gates
Correlate hitch timelines with video; verify effects scaling retains essential cues at low quality.

## Measurable acceptance
Target-device p99 values meet approved budgets over a documented run duration; zero unbounded event/history queues; report sample count and instrumentation limitations.

Project budgets require approval and measurement; numbers in examples are illustrative. Do not copy franchise art, names, move sets, audio, UI or proprietary formulas.
