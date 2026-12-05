# Arcade test fixture

Clearly identified synthetic fixture, not a shipped game or professional art sample.
Genre: 2d-platformer. Target: desktop. Audience: test operators.
Identity: dark slate background, cyan player, amber opponent/goal, readable white labels.
Mechanics: fixed-step movement and jump/landing over a floor.
Run with Godot 4: `godot --path examples/arcade` from plugin root. It runs a deterministic short scenario then quits. Pass `-- --capture` for viewport PNGs in `evidence/`; use a visible renderer. Headless execution prints logic checks only.
