# Puzzle test fixture

Clearly identified synthetic fixture, not a shipped game or professional art sample.
Genre: casual-mobile-puzzle. Target: mobile. Audience: test operators.
Identity: dark slate background, cyan player, amber opponent/goal, readable white labels.
Mechanics: tap/select a three-cell matching row, clear and increment score.
Run with Godot 4: `godot --path examples/puzzle` from plugin root. It runs a deterministic short scenario then quits. Pass `-- --capture` for viewport PNGs in `evidence/`; use a visible renderer. Headless execution prints logic checks only.
