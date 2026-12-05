# Entry points

Use natural language with Game Design Studio selected. In Claude, prefix the listed skill with `/game-design-studio:`; for example `/game-design-studio:game-director Audit this game`. Codex supports selecting the plugin/skill through its UI; no custom slash command is assumed.

| Goal | Starting skill | Expected first deliverable |
|---|---|---|
| Initialize game design system | game-director | Evidence-backed profile and persistent bibles |
| Audit existing game | game-director | Evidence matrix and prioritized findings |
| Establish art direction | game-art-director | Proposed/approved visual rules |
| Generate new character | character-design | Canonical master and view specification |
| Generate animation set | game-animation | Clip and transition contract |
| Design game UI | game-ui-ux | States, tokens and input map |
| Create game environment | environment-design | Modular kit and readability rules |
| Improve game feel | game-feel | Timing baseline and focused change |
| Generate VFX | game-vfx | Event, lifecycle and performance contract |
| Validate game assets | asset-pipeline | Static report followed by runtime review |
| Optimize performance | game-performance | Same-device baseline and bottleneck evidence |
| Polish before release | game-polish | Ranked fixes and regression matrix |

Examples: “Keep our existing art style; fix the attack transition jitter.” “Audit this mobile puzzle at portrait and tablet sizes.” “Create a character only if the available tools can maintain our reference identity.” All skills can be invoked independently; broad requests use director routing.
