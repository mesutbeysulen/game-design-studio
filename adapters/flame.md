# flame adapter

Type: procedural guide; native exporter not bundled.

Detection: pubspec.yaml flame dependency and Flutter targets.

Considerations: Use existing Flame components/animation components and Flutter overlays. Preserve logical pixel/device pixel transforms and lifecycle pause/resume.

Validation: Run repository flutter analyze/test commands and actual app on supported devices; widget tests alone cannot validate game feel.
