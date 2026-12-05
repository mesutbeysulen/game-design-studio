# World, level and UI design

## Genre adaptation
| Context | Design priorities | Avoid |
|---|---|---|
| Platformer / arcade | Traversal metrics, hazard contrast, restart flow | Decoration hiding landings |
| Platform fighter | Silhouette separation, stage edges, combat telegraphs | Camera/VFX concealing opponents |
| Puzzle / casual / hypercasual | Rule learning, touch clarity, short feedback loops | Combat-style visual noise |
| RPG | Character roles, inventory hierarchy, progression readability | Indistinguishable equipment |
| Strategy | Information density, selection and map scale | Huge effects over tactical data |
| Simulation | State legibility, layered management UI, time controls | Decorative ambiguity |
| Roguelike | Seeded layouts, readable threats, varied pacing | Unsolvable procedural rooms |
| Multiplayer | Ownership, latency feedback, opponent readability | Client-only authoritative cues |
| 3D | Camera, lighting, scale, LOD, occlusion | Treating renders as collision proof |

Genre is independent of engine and dimensionality. Combine priorities for hybrids and record the tradeoff.

## Levels and environments
Measure jump arc, speed, interaction radius and camera frustum before layout. Label blockouts as test geometry, never final professional assets. Validate reachability and seeds before art investment. Keep navigable/collision geometry distinct from decoration. Test seams, parallax extremes, spawn density and negative space. In 3D inspect material/lighting consistency, occluders and LOD transitions.

## UI systems
Map each user task to clear states and input/focus paths. Maintain tokens for typography, spacing, colors, safe areas and animation. Test narrow/wide and portrait/landscape only where supported, plus controller, keyboard or touch as applicable. Check long localization, text scaling, color blindness, reduced motion and focus persistence. Use actual screenshots from all implemented states; Figma/Penpot mockups are design inputs.
