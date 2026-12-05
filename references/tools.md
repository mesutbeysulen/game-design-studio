# Capability-driven tool choice

1. Inventory actual host tools and project dependencies. This plugin registers no MCP server and installs no tools automatically.
2. Prefer existing licensed source and project pipelines. Choose the smallest tool that supports the required operation.
3. External generation: approved image tool for concepts/reference edits; authored frames or validated video route for animation candidates; Blender/native engine for rigging and procedural work. Attach references through the tool's actual supported input format. Request transparency when appropriate; preserve translucent material edges.
4. Check costs, output rights, model/version and privacy constraints. No blanket promise of commercial rights from this plugin's MIT license.
5. If unavailable, state `blocked: <capability>` with usable specifications and the exact deferred action. Never generate primitive production substitutes or claim professional results from a mockup.

## Optional integrations

| Tool | Appropriate use | Boundary |
|---|---|---|
| Agent Sprite Forge | Image/video to curated sprite pipeline | Optional upstream; inspect installed version/CLI before invocation |
| img2game2d | Structured 2D asset compiler, atlas/export candidates | Exporter stubs and runtime compatibility need inspection |
| AI Game Art Pipeline | Provider-neutral art process and utilities | Reuse installed helpers selectively; not auto-loaded |
| Blender Python / MCP | Editable meshes, rigs, procedural geometry, renders | Prefer local Blender Python for deterministic batches; live MCP mutates an open scene |
| Spine | Professional 2D rigging/animation | Requires editor/runtime licensing and version match |
| Aseprite | Authored pixel animation and atlas export | Source-available EULA; not a permissively licensed dependency |
| libGDX TexturePacker | Advanced atlas packing | Convert metadata only with tested target importer |
| Image generation | Concepts, edits, backgrounds, icons, promotion | No guarantee of layers, topology or frame consistency |
| Penpot / Figma | UI layouts, tokens and handoff | Engine UI and input behavior still require implementation |

Read docs/research.md for dated verification and limits. Do not vendor or execute upstream code simply because it is listed here.
