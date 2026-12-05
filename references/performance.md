# Performance evidence

Establish target build, hardware, graphics settings, refresh target and repeatable scene/input trace. Capture warm and cold scenarios, sample duration, p50/p95/p99 frame times, peak memory, load time and thermal context where available. Averages alone conceal stutter.

Profile before optimization. CPU: script work, allocations, physics and animation evaluation. GPU: overdraw, fill rate, shaders, lighting, postprocessing and texture bandwidth. Assets: decode cost, resolution, compression, atlas waste and load/unload lifetime. Network presentation: buffers, late events and correction cost.

Change one bottleneck, remeasure with the same workload and compare visual/runtime regressions. No unsupported FPS claims from headless runs. Budget thresholds belong to the project, not a universal plugin preset. Missing device profiler evidence leaves technical-performance unassessed or partially assessed with explicit scope.
