---
name: game-ui-ux
description: "Use when asked to design or repair game menus, HUDs, inventory, onboarding and responsive interaction."
---

# Game Ui Ux

## Purpose and triggers
Design or repair game menus, HUDs, inventory, onboarding and responsive interaction.

## Required inputs
UI bible, input modes, platforms, localization, safe areas, accessibility and existing screen captures.
Read the relevant `.game-design/` entry and original canonical documents. Missing facts remain unknown; ask only when they block the task.

## Expected outputs
Stateful UI spec, design tokens, components, navigation/focus map, implemented screens and device comparisons.

## Execution workflow
Map player tasks and information priority. Reuse current design system. Design idle, focused, pressed, disabled, loading, error and empty states. Test touch/controller/keyboard paths that apply. Check safe areas, long text, text scale, aspect ratios and contrast. Capture actual screens before and after.

## Production practices and tool selection
Reuse approved work. Read [discipline details](../../references/world-ui.md) only for this task. Use [tool selection](../../references/tools.md) when selecting an external provider. Discover actual available tools and verify formats/versions; no invented calls, unsolicited installs or paid batches. Report missing capabilities precisely. Keep source and runtime separate.

## Engine considerations
Load only the detected engine's guide from [adapter index](../../adapters/README.md). Preserve project units, tick rate, import settings and coordinate conventions. Unknown engines use documented project commands and explicit capability gaps.

## Quality gates and validation
Critical information remains legible; no clipped text/focus traps; tap target sizes agreed for platform; color is not the only signal.
Run relevant static checks, then inspect actual target-game output before claiming an implementation complete. Save paths, build/device, scenario and limitations. Unavailable runtime means partial/blocked, not passed.

## Common failure patterns
Static mockup called functional UI; HUD safe area checked only on desktop; real purchase state hidden by decoration.

## Practical example
Repair a puzzle reward modal at narrow portrait and tablet widths, including long German strings and reduced motion.

## Definition of done
Requested outputs exist and are reusable; identity is preserved; evidence supports each claim; relevant checks pass; remaining blockers are explicit. Update only affected knowledge-base entries. Never load the entire skill library for this task.

## Action arena specialization
For competitive arena work only, load the relevant reference: [competitive-hud](../../references/arena/competitive-hud.md), [cosmetics-store](../../references/arena/cosmetics-store.md). Keep the existing workflow; do not load unrelated arena material.
