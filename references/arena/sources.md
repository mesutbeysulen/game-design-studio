# Design and engineering reference notes

Reviewed 2026-12-06. These are conceptual references, not dependencies or copied content. No franchise assets, exact movesets, code or formulas are bundled. Numerical thresholds elsewhere are project proposals, not claims about these games.

| Reference | Supported lesson | Boundary |
|---|---|---|
| [Super Smash Bros. official basics](https://www.smashbros.com/en_US/howtoplay/basic.html) | Damage, launch and recovery form a readable platform-fighter loop. | Do not assume its rules or formulas fit every action arena. |
| [Brawlhalla developer patch 8.03](https://cms.brawlhalla.com/news/new-legend-seven-patch-8-03/) | Document stun/force changes in terms of dodge windows and counterplay. | Historical patch, not current balance data. |
| [Rivals of Aether rollback beta development](https://rivalsofaether.com/rollback-netcode-open-beta-available-on-steam/) | Collect both peers' desync evidence and treat rollback integration as engineering work. | Historical development account; not a claim of identical architecture to a server-authoritative game. |
| [MultiVersus developer announcements](https://steamcommunity.com/app/1818750/announcements/) | Use team combat, defensive responses and cosmetic presentation as comparison dimensions in a user-supplied gameplay review. | No current service availability or exact frame-data claims; do not infer undocumented netcode. |
| [GGPO](https://www.ggpo.net/) | Prediction, save/load and resimulation require a deterministic gameplay boundary. | P2P SDK; not a ready-made authoritative server. No SDK code copied. |
| [Glenn Fiedler: deterministic lockstep](https://gafferongames.com/post/deterministic_lockstep/) | Fixed stepping alone does not prove cross-build determinism. | Verify actual architectures/builds; do not generalize same-machine results. |

When reviewing Brawlhalla, Smash, Rivals or MultiVersus footage, compare readable anticipation, hit confirmation, recovery options, background contrast and HUD hierarchy. Translate observations into original project-specific acceptance scenarios. If footage or official details are unavailable, mark that comparison unverified rather than inventing it.
