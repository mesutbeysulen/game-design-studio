# unity adapter

Type: procedural guide; native exporter not bundled.

Detection: ProjectSettings/ProjectVersion.txt; Packages/manifest.json; Assets/*.meta.

Considerations: Preserve GUID/meta files. Inspect installed 2D Animation/PSD Importer versions. Animator, Animation Clips and blend trees follow existing update/root-motion policies. UI Toolkit and uGUI are different pipelines; use the existing one.

Validation: Use the project-matched editor and existing EditMode/PlayMode test setup; inspect Console/import errors, SpriteAtlas/PPU/pivot and device profiler. No Unity editor is bundled. No generated prefab stub is advertised as working integration.
