---
name: game-director
description: "Use when asked to orchestrate initialization, audits, broad game improvements and release planning"
---

# Game Director

## Purpose and triggers
Orchestrate initialization, audits, broad game improvements and release planning; do not act as a universal art generator.

## Required inputs
Repository root, requested outcome, existing project instructions, available run commands and tool capabilities.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Turkish quality report
For every quality audit, run `python3 <plugin>/scripts/gds.py audit <project> <evidence.json>`. It automatically saves a Turkish HTML report and JSON snapshot. Use `--before <previous-evidence.json>` for a comparable baseline; `--genre` overrides the auto-selected weighting profile. Read [report rules](../../references/quality-report.md) only when auditing. Missing evidence stays unassessed; never infer P0 from a low score.

## Expected outputs
Evidence-linked project profile, minimal skill route, prioritized production plan, implemented authorized changes and honest validation report.

## Execution workflow
Run inspect; read repository instructions and the returned relevant documents. Inspect gameplay entry points, input loop and target build configuration. Open representative existing art and actual gameplay. Record genre, platforms, audience and mechanics with evidence; unknown is valid. Initialize the knowledge base only when useful, preserving existing files. Route the user task; load at most three bodies and one engine adapter. Prioritize observed defects by impact, effort and risk. Execute authorized scope; ask only for missing decisions or identity redesign. Capture and inspect actual runtime output; persist decisions and evidence.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/production.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
No invented genre, audience, benchmarks or artwork quality. Every implemented improvement needs static checks plus the target runtime scenario. Tool absence produces blocked or partial status.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Loading all skills; inferring art style from engine; generic plans without file evidence; headless tests called visual sign-off.

## Practical example
For a server-authoritative fighter with attack jitter, inspect tick/event code, select game-animation and multiplayer-animation, then test a recorded attack with correction and packet loss.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena routing
For a platform fighter or action arena, retain the project's existing rules and authority. Use `scripts/gds.py route` to choose at most three bodies; defer others. Select platform-fighter for rules/movement/stages, multiplayer-netcode for authority/determinism/rollback, competitive-balance for matchup/bot studies, and combat-testing for regression/replay/telemetry. Existing production skills own art, animation, HUD, store and VFX. Read [arena index](../../references/arena/index.md) only for broad arena requests, then load a single relevant domain reference. Follow [lifecycle workflow](../../references/arena/workflows.md) for full audits or release work. Never classify a multiplayer game as rollback-based from genre alone.
