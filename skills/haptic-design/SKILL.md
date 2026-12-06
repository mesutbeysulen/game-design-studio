---
name: haptic-design
description: "Use when asked to design differentiated, accessible haptic feedback for supported mobile/controller hardware."
---

# Haptic Design

## Purpose and triggers
Design differentiated, accessible haptic feedback for supported mobile/controller hardware.

## Required inputs
Platform APIs already used, device capability, gameplay event map, intensity preference and fallback requirements.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Haptic event matrix, reusable implementation, capability checks, cooldown rules and physical-device results.

## Execution workflow
Rank events by meaning rather than giving every event maximum amplitude. Choose platform-supported transients/continuous patterns. Prewarm engines where documented. Coalesce repeated events, handle interruption/backgrounding and expose disable/intensity settings. Synchronize to sound/visual onset. Test on actual supported hardware; simulator results are partial.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/feel-audio.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Distinct important cues; no continuous buzz from repeated inputs; mute preference respected; unsupported devices degrade gracefully.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Inventing waveform support; claiming tactile quality from logs; vibrate on every frame.

## Practical example
A fighter uses light selection, crisp parry and heavier confirmed impact, with a shared rate limiter.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [impact](../../references/arena/impact.md). Keep the existing workflow; do not load unrelated arena material.
