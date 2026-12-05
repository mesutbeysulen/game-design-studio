# pixijs adapter

Type: procedural guide; native exporter not bundled.

Detection: package.json pixi.js dependency.

Considerations: Pixi is a renderer; inspect gameplay framework rather than assuming one. Respect ticker units, texture ownership, atlas metadata and scene disposal.

Validation: Use current app scripts; verify canvas output and lifecycle. Convert atlas metadata explicitly; no automatic Pixi importer is bundled.
