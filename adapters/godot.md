# godot adapter

Type: procedural guide; native exporter not bundled.

Detection: project.godot; .tscn/.tres; engine version from project/features and local binary.

Considerations: SpriteFrames for frame clips; AnimationPlayer for authored tracks; AnimationTree for state/blend transitions; Skeleton2D for cutouts. Preserve resource paths, import filtering and process mode. Simulation remains in fixed physics ticks.

Validation: Use installed godot --version. In a disposable project run godot --headless --path <project> --editor --import, then the existing tests. Run visible gameplay and capture viewport output; headless import is not visual validation.
