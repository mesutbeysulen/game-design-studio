---
name: game-performance
description: "Use when asked to profile and optimize CPU, GPU, memory, loading and network presentation costs."
---

# Game Performance

## Purpose and triggers
Profile and optimize CPU, GPU, memory, loading and network presentation costs.

## Required inputs
Target hardware/build settings, budgets, repeatable workload and baseline traces.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Bottleneck diagnosis, limited optimization, before/after distributions and visual regression evidence.

## Execution workflow
Profile representative and worst-case scenes with identical build/device conditions. Separate CPU/GPU stalls, allocations, overdraw, draw calls, texture memory and network interpolation. Change one dominant bottleneck. Measure warm/cold runs and p50/p95/p99 frame times. Check quality and gameplay invariants before accepting.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/performance.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Budget comparison includes sample duration and device; no visual quality loss without approval; stable frame pacing, not average FPS alone.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Optimizing from intuition; desktop FPS used as mobile evidence; aggressive batching breaking transparency order.

## Practical example
Reduce mobile particle overdraw after a GPU capture and compare p95 frame time on the same device.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [profiling](../../references/arena/profiling.md). Keep the existing workflow; do not load unrelated arena material.
