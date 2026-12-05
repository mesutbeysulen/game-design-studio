# Visual QA and quality audit

## Evidence collection
Capture actual game build, device, resolution, scene, input replay, timestamp and conditions. Keep canonical references separately. Hash evidence files; CLI rejects missing or stale hashes. Static checks: registry integrity, alpha, dimensions, existence, source/runtime separation, pivots in normalized range and dependencies. Pixel reader supports bounded noninterlaced RGB8/RGBA8 PNG only. It blocks unsupported PNGs rather than guessing. Semantic pivot correctness and texture appearance require visual inspection.

Inspect contact sheets for identity, palette, silhouette, scale and ground line; animation previews for continuity, loops and transitions; runtime for clipping, UI layout, texture filtering, camera, effects and responsiveness. Screenshot comparisons must use consistent camera/resolution/state. Automated differences are signals, not aesthetic judgments. Headless checks do not render proof. Network synchronization needs server and multiple clients.

## Evidence-based scoring
Ten categories: art-direction, character-quality, animation-quality, visual-consistency, ui-ux, game-feel, vfx, audio-feedback, technical-performance, production-readiness. Each is assessed, unassessed or not-applicable (with reason). Do not give absent evidence a numerical score. Separate `measured` criteria from `subjective` criteria.

Rating per criterion: 0 = observed critical failure; 1 = major defects; 2 = usable with material issues; 3 = meets agreed production target; 4 = exceeds target with supporting evidence. Category score = 25 × weighted average of ratings, yielding 0–100. Weights must be >0 and set before rating. No universal AAA threshold. The overall average is published only when every applicable category is assessed. Otherwise show no total, a clearly labeled assessed-only score and weighted coverage. Genre weights and excluded categories remain visible.

| Category | Required criterion examples |
|---|---|
| Art direction | Gameplay composition; palette/lighting rules; reference fidelity |
| Character quality | Landmark consistency; silhouette readability; deformation |
| Animation quality | Key pose clarity; loop continuity; transition behavior |
| Visual consistency | Cross-asset palette/material; pivots/scale; identity preservation |
| UI/UX | Task completion; input/focus; safe areas/localization/accessibility |
| Game feel | Measured input/feedback timing; movement predictability; player comfort |
| VFX | Telegraph clarity; stacking; lifecycle and GPU cost |
| Audio feedback | Event synchronization; mix; loops/concurrency |
| Technical performance | Target-device frame-time distribution; memory/load budgets |
| Production readiness | Source/provenance; deterministic rebuild; imports; unresolved blockers |

Do not cherry-pick a single easy criterion for a full category score. Document missing criterion coverage in the reason and leave the category unassessed if essential evidence is absent. User/agent review must judge relevance; CLI validates structure and evidence integrity, not truth of subjective observations.

Recommendations: explain observed issue with evidence, impact 1–5, effort 1–5, risk 1–5; rank release blockers first and otherwise impact/effort with risk as tie-break. Runtime approval and release decisions are separate from scores. Compare before/after evidence explicitly and preserve unresolved issues.
