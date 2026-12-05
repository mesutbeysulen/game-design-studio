# Research and integration decisions

Verified 2026-12-06. Repository availability and documentation/source review are distinct from executed integration tests. Search crawl dates are not maintenance evidence. No third-party code was copied into this plugin. Licenses below concern upstream code, not generated artwork or paid service rights.

## Agent solutions

| Candidate | Availability / license evidence | Maintenance evidence | Verified capability and decision |
|---|---|---|---|
| [Agent Sprite Forge](https://github.com/0x0funky/agent-sprite-forge) | Public; MIT per repository/API and installed LICENSE | GitHub API: pushed 2026-12-02, not archived; locally installed 0.7.0 | Inspected local sprite_set.py: plan/run/review/accept/retake/report, resumable state, locking, frame processing and export orchestration. Requires NumPy/Pillow and external generation routes. Prefer installed pipeline for complex sprite production. Generation/export not executed here. |
| [img2game2d](https://github.com/MrFaraidun/img2game2d) | Public; [Apache-2.0 license](https://github.com/MrFaraidun/img2game2d/blob/main/LICENSE) | Current README describes v2; exact recent commit date unavailable through accessible endpoints | Upstream SKILL documents structured image analysis, extraction, atlases, rig data and Godot/Unity/Spine/Phaser/Pixi exports; explicitly mentions Unity prefab stubs. Documentation reviewed, exporter code could not be retrieved and execution not verified. Optional candidate only; never claim native compatibility from its README. |
| [Awesome Gamedev Agent Skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Public; Apache-2.0 per GitHub API | Pushed 2026-12-04, not archived | Multi-engine skill/router collection. Consult targeted installed skills when needed; do not import its entire catalog or duplicate its engine implementation guidance. Its published engine-test claims were not independently reproduced. |
| [AI Game Art Pipeline](https://github.com/ybuild-ai/ai-game-art-pipeline-skill) | Public; [MIT license](https://github.com/ybuild-ai/ai-game-art-pipeline-skill/blob/main/LICENSE) | Exact latest push unverified; repository pages accessible | Provider-neutral planning, processing and runtime QA workflow; upstream README lists provider examples. Useful optional workflow/helper source, not proof of working local provider integration. |
| [Agent Sprite](https://github.com/cismgpyrbo/agent-sprite) | Public; [MIT license](https://github.com/cismgpyrbo/agent-sprite/blob/main/LICENSE) credits 0x0funky | Exact recent push and fork ancestry unverified | README points to Agent Sprite Forge. Appears substantially related; do not treat it as an independently verified capability or bundle both. Name is ambiguous; this is the candidate found by exact-name search. |

## Production tools

| Tool | Evidence / license | Capability and integration boundary |
|---|---|---|
| [Blender](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/) | Official procedural geometry documentation; Blender executable 5.3.0 present | Python scene access, rigs, meshes, baking and Geometry Nodes. Version-sensitive APIs: [5.2 API changes](https://developer.blender.org/docs/release_notes/5.2/python_api/). Bundled inventory adapter tested separately; no claim that automated rig creation guarantees animation quality. |
| [Community Blender MCP](https://github.com/ahujasid/mcp-for-blender) | Former blender-mcp URL redirects here; repository has LICENSE and LICENSE-MIT, main LICENSE is GNU GPL text | Live Blender control; not official Blender Foundation software. Licensing must be checked per component/version, not simplistically labeled MIT. Optional existing host connection only; no server installed or code vendored. |
| [Spine 2D](https://esotericsoftware.com/spine-runtimes-license) | Official editor/runtime license conditions, updated 2026-11-14 | Layered skeletal animation and runtimes. Not a permissive open-source dependency. User must verify applicable editor/runtime entitlement and version matching before adoption. No runtime copied. |
| [Godot animation](https://docs.godotengine.org/en/stable/tutorials/animation/index.html) | Official animation docs | Sprite/cutout/skeleton/AnimationPlayer/AnimationTree procedures. Local Godot 4.7.2 available; fixture tests recorded separately. |
| [Unity animation](https://docs.unity3d.com/Manual/AnimationSection.html) | Official current manual redirects to versioned Unity docs | Animator/clip workflows and package-sensitive 2D animation. Detection fixture tested; editor not available, so no native runtime compatibility claim. |
| [Image generation](https://developers.openai.com/api/docs/guides/image-generation) | Official API guide; host image tool also available | Concept generation and reference edits. Tool availability in one session does not bundle service access into this plugin. No paid generation was needed to build the plugin. |
| [Aseprite](https://www.aseprite.org/docs/cli/) | Official CLI; [EULA](https://github.com/aseprite/aseprite/blob/main/EULA.txt) restricts source usage | Frame authoring and atlas export. Source-available, not treated as permissively licensed open source. Optional user-installed tool. |
| [libGDX TexturePacker](https://libgdx.com/wiki/tools/texture-packer) | Official tool documentation; libGDX Apache-2.0 project | Mature atlas packing. Prefer for advanced layouts; bundled fixed-cell packer is a small no-dependency fallback with explicitly limited format. |
| [Penpot](https://github.com/penpot/penpot) | [MPL-2.0 license](https://github.com/penpot/penpot/blob/develop/LICENSE) | Open-source UI design/handoff option. Not an engine UI implementation. Exact current push not independently established. |
| Figma | Existing host connector available | Optional design authoring/handoff, not open source and not bundled. Real engine layouts still need implementation and device testing. |

## Official packaging

- [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins): root Agent Plugins 1.0 manifest and fixed skills directory; OpenAI extension metadata; optional `.codex-plugin/plugin.json` compatibility overlay.
- [OpenAI skills](https://developers.openai.com/plugins/concepts/skills): name/description discovery and lazy body loading.
- [Claude plugin creation](https://code.claude.com/docs/en/plugins/create): `.claude-plugin/plugin.json`, skills directory and `--plugin-dir` local loading.
- [Claude manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference): supported metadata and component path rules.

The package uses these documented layouts. It intentionally contains no invented MCP endpoint, empty fake server, tool dependency or unsupported universal command. Host validation and actual loaded component inventory are in docs/validation.

## Reuse policy

Use installed upstream production tools where they are appropriate. Keep this package focused on identity, routing, evidence and deterministic QA. Never auto-clone an upstream repository or run its setup code. Before adopting a specific helper, inspect its license, version, implementation and minimal output test. Unverified maintenance/exporters remain explicit selection risks rather than false assurances.
