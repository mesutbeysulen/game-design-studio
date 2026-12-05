# Architecture

The plugin has three layers: portable skill instructions; deterministic local Python tooling; optional engine/production tools chosen at runtime. It has no always-on server, hooks, network calls or automatic provider installation.

Twenty metadata entries make skills discoverable. The director loads only task-specific bodies and a single adapter. Shared references are loaded by need. Project-local `.game-design/` records outlive model sessions; canonical file hashes preserve identity and evidence. Deterministic scripts do not require the agent to read their source to run them.

Inspection inventories at most 10,000 files, excludes generated/dependency directories and does not follow symlink directories. It reports truncation and multiple engine candidates. Only small dependency manifests are read; the agent reads relevant docs/code/art next. This avoids falsely claiming semantic repository understanding from heuristics. Subsequent routing reads the saved profile without rescanning the repository; rerun inspection when engine/configuration changes.

Generation has a content-keyed reservation/complete protocol. Reference bytes, provider/model/version/settings/seed and identity revision form the key. Pending jobs block duplicate submissions; there is no automatic timeout retry. Registry changes include transitive dependents. Static baselines cannot grant visual approval.

Extension points: add adapter guide + detection marker and tests; add routing terms only when they reduce ambiguity; add providers externally with explicit cost/auth handling; extend schema keyword support with negative tests. Keep schema compatibility and manifests versioned. No special agent command is invented: Python commands are this package's CLI, Claude slash invocations are documented native skills, Codex uses plugin skill selection.
