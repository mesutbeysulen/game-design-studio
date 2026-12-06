# Game Design Studio

<img src="assets/logo.png" alt="Game Design Studio logo" width="144">

[Website](https://mesutbeysulen.com) · [GitHub](https://github.com/mesutbeysulen/game-design-studio)

**A reusable AI-agent plugin for consistent game art, animation, UI, game feel, and evidence-based quality reviews.**

Game Design Studio helps Codex and Claude Code work on an existing game without losing its visual identity. It also gives new projects a structured design foundation before large-scale asset production begins.

The plugin provides **24 focused skills**, a **project-local design knowledge base**, and **Python tools for asset checks and quality reports**. It chooses relevant workflows instead of loading every skill for every task.

**License:** MIT · **Python:** 3.10+ · **Python dependencies:** standard library only

## What it does

- Inspects a game repository and identifies engine signals, existing documentation, and asset types.
- Routes the task through `game-director` and the appropriate specialist skills.
- Preserves approved palettes, proportions, silhouettes, animation rules, and UI conventions.
- Keeps editable source assets separate from runtime exports.
- Detects stale assets, identity drift, missing dependencies, and invalid image metadata.
- Prevents duplicate generation requests through content-based reservations and caching.
- Creates offline **Turkish HTML quality reports** with evidence, category scores, assessment coverage, and compatible before/after comparisons.
- Reports unavailable tools and unverified results instead of claiming success.

The plugin coordinates available production tools. It does not include an image model, a paid generation subscription, a Spine license, or a game engine. A compiled build or a passing static check is not treated as proof of visual quality.

## Quick start

### 1. Get the source

```sh
git clone https://github.com/mesutbeysulen/game-design-studio.git
cd game-design-studio
python3 scripts/check_package.py
```

### 2. Load the plugin

**Claude Code**

Start Claude from your game repository and pass the absolute path to this plugin:

```sh
cd /path/to/your-game
claude --plugin-dir /absolute/path/game-design-studio
```

Then run:

```text
/game-design-studio:game-director Audit this game. Preserve its visual identity and prioritize the most important improvements.
```

This loads the plugin for that session. You can also invoke a specialist directly:

```text
/game-design-studio:game-animation Fix the attack-to-idle transition without changing combat timing.
/game-design-studio:game-ui-ux Review the HUD on narrow mobile screens.
```

**Codex / ChatGPT**

The source includes a portable `plugin.json` and a `.codex-plugin/plugin.json` compatibility manifest. In an environment with Plugin Creator, ask it to import this local plugin directory or its packaged archive:

```sh
# Run from the plugin root. Choose a new output name if this file already exists.
python3 scripts/package.py ../game-design-studio.zip
```

```text
Use Plugin Creator to import the Game Design Studio plugin from /absolute/path/game-design-studio.zip.
```

Select the imported plugin for your game-repository conversation, then ask:

> Use Game Design Studio to inspect this game. Preserve the established identity, select only relevant skills, and validate visual changes in the actual game.

Importing the package and enabling it in a client are separate steps. Check that the client exposes all 20 skills. Local scripts require an executor with Python and access to the game repository.

See the official [OpenAI packaging guide](https://developers.openai.com/plugins/build/plugins) and [Claude plugin guide](https://code.claude.com/docs/en/plugins/create) for host-specific setup.

### 3. Enable automatic use for game projects

Installing a plugin does not guarantee that an agent will select it for every relevant task. Add the included global instructions to make that expectation explicit.

Preview the changes first:

```sh
python3 scripts/install_global_rules.py
```

Apply them to Codex and Claude Code:

```sh
python3 scripts/install_global_rules.py --apply
```

The installer:

- Preserves existing instructions, including unrelated rules.
- Creates a backup before modifying an existing file.
- Adds or updates one clearly marked Game Design Studio block.
- Can run again without duplicating that block.
- Uses `$CODEX_HOME/AGENTS.md` when `CODEX_HOME` is set, otherwise `~/.codex/AGENTS.md`. An existing nonempty `AGENTS.override.md` takes precedence and is updated instead.
- Updates `~/.claude/CLAUDE.md` for Claude Code.
- Reports permission failures; it does not use elevated permissions or bypass restrictions.

Use `--target codex` or `--target claude` to configure only one agent. You can also append [the rules](templates/global-game-development-rules.md) manually. The rules guide skill selection; the plugin must still be available in the current agent environment.

## A typical workflow

1. **Inspect:** read project instructions, mechanics, design documents, existing assets, and gameplay output.
2. **Preserve identity:** reuse existing design rules; request explicit approval before redesigning an established identity.
3. **Plan:** select relevant skills and prioritize observed issues by impact, effort, and risk.
4. **Produce:** improve a small representative slice using available tools and approved references.
5. **Validate:** run asset checks, inspect the actual game, and record evidence and unresolved limitations.
6. **Remember:** update only the affected design records so later sessions can continue consistently.

The director loads at most three skill bodies and one relevant engine adapter at a time. Routing scripts provide hints; the agent must still interpret the task and inspect the project.

## Persistent game identity

Running `init` creates `.game-design/` inside the game repository without overwriting existing files:

| Record | Purpose |
|---|---|
| Game Design Bible | Audience, genre, mechanics, platforms, and constraints |
| Art Direction Bible | Visual language, palette, lighting, and approved references |
| Character Bible | Proportions, landmarks, equipment, and allowed variations |
| Animation Bible | Clips, timing, pivots, transitions, and event ownership |
| UI Design System | Tokens, states, input navigation, and accessibility |
| VFX Guidelines | Meaning, timing, lifecycle, and effect budgets |
| Audio Guidelines | Cues, mixing, concurrency, and provenance |
| Game Feel Guidelines | Responsiveness, camera, impact, and haptics |
| Asset Registry | Editable sources, runtime files, hashes, and dependencies |
| Quality Standards | Budgets, review criteria, evidence, and release blockers |

New records start as **unreviewed**. Populate them from actual project evidence. Existing canonical documents should be linked and reused. Identity locks detect changes; they do not grant redesign approval.

## Quality reports

Run an audit using evidence that matches [the audit schema](schemas/audit-evidence.schema.json):

```sh
python3 scripts/gds.py audit /path/to/your-game /path/to/current-evidence.json
```

Each audit creates a uniquely named HTML report and JSON snapshot under the game's `.game-design/reports/` directory. Reports are currently in Turkish; the plugin documentation is in English.

For a comparison:

```sh
python3 scripts/gds.py audit /path/to/your-game /path/to/current-evidence.json \
  --before /path/to/previous-evidence.json \
  --genre platform-fighter
```

The report includes:

- Ten category scores, with measurable results distinguished from subjective judgments.
- Genre-specific weighting and visible assessment coverage.
- Expandable criteria and evidence references.
- Before/after differences only when project, device, scenario, protocol, and criteria are comparable.
- P0–P3 recommendations. **A low score alone never creates a P0 issue.** P0 requires an explicitly documented critical release blocker.

If applicable categories remain unassessed, the report hides the overall score and shows a clearly labeled partial score. Missing evidence is never silently counted as zero or full marks. Scores do not automatically approve a release.

Try the **synthetic demonstration**:

```sh
python3 scripts/gds.py audit examples/quality-report examples/quality-report/after.json \
  --before examples/quality-report/before.json --genre balanced
```

The demonstration produces 69.6/100 with a +5.0 comparison. Those numbers are sample data, not a real game's measured quality. See [report rules](references/quality-report.md) for the formula and comparison requirements.

## Command reference

Run these commands from the plugin root:

| Task | Command |
|---|---|
| Inspect a repository | `python3 scripts/gds.py inspect /path/to/game` |
| Initialize design records | `python3 scripts/gds.py init /path/to/game` |
| Select relevant skills | `python3 scripts/gds.py route /path/to/game 'fix attack animation'` |
| Create a planning skeleton | `python3 scripts/gds.py plan /path/to/game 'improve game feel'` |
| Check identity drift | `python3 scripts/gds.py identity /path/to/game` |
| Validate registered assets | `python3 scripts/gds.py validate /path/to/game` |
| Find changed assets and dependents | `python3 scripts/gds.py changes /path/to/game` |
| Generate a quality report | `python3 scripts/gds.py audit /path/to/game evidence.json` |

`plan` produces a starting structure, not a completed production assessment. `changes --accept` saves a static baseline only. `identity --freeze` requires approved canonical references. Exit code 0 means that an operation succeeded; read its JSON status before interpreting it as a quality pass.

For raster frames:

```sh
python3 scripts/assets.py atlas frame01.png frame02.png --out hero-run.png --fps 12
python3 scripts/assets.py preview frame01.png frame02.png --out review.html --fps 12
python3 scripts/assets.py compare before.png after.png
```

The packer exports fixed-cell `gds-atlas-v1` metadata, not native Unity or Spine assets. PNG checks support bounded, noninterlaced RGB8/RGBA8 images. Use an established packer or native tool for unsupported formats and advanced workflows.

Generation caching uses `cache ... check`, `reserve`, and `commit`. It never calls a provider itself. Only a newly reserved request should be submitted; a pending request must be reconciled before retrying. See [the production contract](references/production.md).

## Included skills

| Coordination and identity | Asset and experience production | QA and integration |
|---|---|---|
| game-director | sprite-generation | asset-pipeline |
| game-art-director | skeletal-animation | visual-qa |
| character-design | game-animation | game-performance |
| character-consistency | environment-design | multiplayer-animation |
| level-design | game-vfx | game-polish |
| game-ui-ux | game-audio | haptic-design |
| combat-design | game-feel | |

Each skill defines its triggers, inputs, outputs, workflow, engine considerations, quality gates, failure patterns, examples, and completion criteria. Detailed references are loaded only when needed.

## Engines and game types

The workflows adapt to platformers, platform fighters, puzzle games, casual and hypercasual games, arcade games, RPGs, strategy games, simulations, multiplayer games, roguelikes, and 3D games.

[Engine guides](adapters/README.md) cover Godot, Unity, Unreal, Phaser, PixiJS, Three.js, Flame, Bevy, and unknown/custom stacks. These guides are integration procedures, not bundled SDKs or verified exporters for every engine. Multiplayer presentation must remain separate from authoritative simulation.

Optional tools such as Agent Sprite Forge, Blender, Spine, Aseprite, and image-generation services are chosen according to availability, licensing, the engine, and the art direction. Nothing is downloaded, installed, or billed automatically. See [research and reuse decisions](docs/research.md).

## Tests and known limits

```sh
python3 -m unittest discover -s tests -v
python3 scripts/check_package.py
claude plugin validate --strict .
```

For the included Godot fixtures:

```sh
python3 scripts/run_fixtures.py --out /tmp/gds-logic-review
# Requires a working graphical session:
python3 scripts/run_fixtures.py --capture --out /tmp/gds-visual-review
```

The test projects are explicitly labeled fixtures:

- **Fighter:** authoritative state and two presentation consumers in one process; not a real network transport test.
- **Puzzle:** a mobile-targeted matching scenario run on desktop; not physical-device UX validation.
- **Arcade:** fixed-step movement, jumping, and landing.
- **Unity:** engine-detection markers only; not a runnable Unity game.

Godot logic checks, a Blender inventory check, and Claude skill loading were verified during development. Visible gameplay capture was blocked in the development environment. HTML report calculations and structure were tested, but rendered desktop/mobile layouts were not visually verified there. No blanket production-readiness claim is made for all engines, devices, or generation providers.

Read the [validation report](docs/validation.md) for the exact tested scope.

## Repository layout

| Directory | Contents |
|---|---|
| `skills/` | The 20 independently loadable skills |
| `references/` | Detailed production and QA guidance |
| `adapters/` | Engine procedures and Blender inventory utility |
| `scripts/` | Inspection, validation, reporting, packing, and installation tools |
| `schemas/` | Project, asset, generation, and audit JSON schemas |
| `templates/` | Optional global instructions |
| `prompts/` | Asset briefs, runtime reviews, and production plans |
| `examples/` | Clearly labeled test fixtures and sample workflows |
| `tests/` | Automated regression tests |
| `docs/` | Architecture, research, workflows, and validation records |

## Contributing and license

Contributions are welcome. Keep skills concise, preserve backward compatibility where practical, add meaningful tests, and distinguish verified results from assumptions. See [CONTRIBUTING.md](CONTRIBUTING.md).

The original plugin code and documentation are released under the [MIT License](LICENSE). External tools, models, services, and generated assets have their own terms. Their inclusion in a research table does not grant rights to use or redistribute them.


## Action Arena & Platform Fighter specialization (0.3.0)

Four additional skills extend the existing production disciplines: `platform-fighter`, `multiplayer-netcode`, `competitive-balance`, and `combat-testing`. The director routes specific tasks without loading the entire specialization. Existing combat, animation, art, VFX, HUD, store, audio and performance skills link directly to relevant arena references.

The [arena reference index](references/arena/index.md) covers 19 domains, each with terminology, production standards, implementation patterns, mistakes, examples, automated checks, visual gates and measurable acceptance criteria. Use the [lifecycle workflow](references/arena/workflows.md) for an existing game's audit-to-release process.

```bash
python3 scripts/gds.py route /path/to/game "audit platform fighter rollback and frame data"
python3 scripts/arena.py validate examples/arena-toolkit/combat.json
python3 scripts/arena.py rollback examples/arena-toolkit/combat.json --delay 6
python3 scripts/arena.py bots examples/arena-toolkit/combat.json --matches 200 --seed 7
```

Reusable JSON schemas cover combat contracts, replay traces, telemetry and a 19-domain evidence rubric. The CLI reports the first replay divergence, frame boundaries, seeded bot outcomes with uncertainty, and p99 budget violations. Invalid input exits 2; failed checks exit 1.

**Verification boundary:** the supplied bot/rollback simulation is an explicitly synthetic integer 1D duel, not a playable fighter or shipping network implementation. The rollback fixture validates bounded history and confirmed-tick state/event equality under fixed input delay. It does not test network sockets, packet loss or cross-platform game physics. Real audits require the [target-engine adapter](references/arena/engine-integration.md), independent traces, device measurements, human playtests and inspected gameplay captures. Missing evidence blocks release readiness.
