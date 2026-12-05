# bevy adapter

Type: procedural guide; native exporter not bundled.

Detection: Cargo.toml bevy dependency.

Considerations: Use pinned crate version, existing schedules, animation graph and asset handles. APIs vary by version; inspect local code/docs.

Validation: Run existing cargo tests and native game with assets; verify loading events and visual output, not compile success only.
