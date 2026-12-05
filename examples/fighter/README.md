# Fighter test fixture

Clearly identified synthetic fixture, not a shipped game or professional art sample.
Genre: platform-fighter. Target: desktop. Audience: test operators.
Identity: dark slate background, cyan player, amber opponent/goal, readable white labels.
Mechanics: fixed-tick server-state model with duplicate hit delivery to two presentation consumers; no real socket network.
Run with Godot 4: `godot --path examples/fighter` from plugin root. It runs a deterministic short scenario then quits. Pass `-- --capture` for viewport PNGs in `evidence/`; use a visible renderer. Headless execution prints logic checks only.
