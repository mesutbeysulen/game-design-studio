# Validation report — 2026-12-06

This release has functional tooling and host-validated skills. It is **not certified as production-ready across all engines/devices**. Results below distinguish executed checks from blocked or untested integrations.

| Surface | Result | Evidence / limit |
|---|---|---|
| Python tooling | Automated tests pass | docs/validation/unit-tests.txt; suite includes routing, identity, schema, paths, cache, stale evidence, dependency closure, PNG and atlas checks |
| Package structure | Pass | check_package.py validates 20 concise skills, referenced paths, JSON and synchronized manifests |
| Claude manifest | Strict validation pass | Claude Code 2.1.282; no manifest errors or warnings |
| Claude skill loading | Pass | Session-local plugin loaded, details lists all 20 skills; no agent inference API call made |
| Token metadata | Estimated 684 always-on tokens | Claude inventory estimate; bodies approximately 610–760 tokens each, loaded on invoke; actual billing may differ |
| Godot fighter fixture | Headless logic pass | Godot 4.7.2; host user-data/certificate warnings are retained in logs; authoritative HP and duplicate delivery to two in-process presentation consumers; not a real network test |
| Godot puzzle fixture | Headless logic pass | Three-cell match resolves once; desktop engine run, not mobile-device UX |
| Godot arcade fixture | Headless logic pass | Fixed-step jump and landing scenario |
| Godot visible gameplay | Blocked | All three visible launches timed out with macOS graphics/XPC service errors in this execution environment; no screenshots were produced and no visual sign-off is claimed |
| Blender inventory adapter | Pass | Blender 5.3.0 background factory-startup scene; inventory JSON created without saving/changing a user scene |
| Unity detection | Pass | Clearly labeled marker fixture; no Unity editor/runtime test |
| Other engine adapters | Documentation only | Unreal, Phaser, PixiJS, Three.js, Flame and Bevy integration procedures, not executed native exporters |
| Image/audio/Spine providers | Not executed | Optional tools and license/version gates; no paid generation calls or commercial runtime included |
| OpenAI account ingestion | See delivery receipt | Manifest and skill acceptance is distinct from enabled status in a new client session |

## Independent skill exercise

A fresh agent used the director skill against the fighter fixture with only the task and paths. It correctly identified the synthetic scope and existing identity, selected animation/multiplayer specialists, distinguished historical logs from fresh runtime evidence, and did not claim actual networking or artistic quality.

It identified a misleading empty-registry result: `static-pass` with zero checked assets. This was corrected to `unassessed` and protected by a regression test. It also noticed that broad “audit” keywords could obscure the explicit task focus. The routing guide already requires semantic override; the audit selected the focused skills instead of loading the entire library. The router is heuristic, not a universal language classifier.

Source-backed fixture findings included pre-contact impact drawing, limited dedup event lifetime and absent real network transport. These are explicitly labeled limitations of the fixture rather than unreported production compatibility claims. No existing game was redesigned.

## Remaining release gates

1. Launch each fixture with a working visible renderer, inspect captures/recordings and record actual visual judgments.
2. Exercise the plugin in real projects using the target engine/version and available asset tools; check imported outputs and gameplay.
3. For multiplayer production claims, test separate server and clients with latency/jitter/loss/correction/reconnect.
4. Validate mobile UI/performance/haptics on physical devices and audio by listening/capture.
5. Confirm the installed OpenAI client exposes all expected skills; account package creation alone is not a runtime session test.

The package deliberately leaves these gates visible instead of converting static success into unsupported production claims.


## 0.2.0 Türkçe rapor güncellemesi

72 otomatik test geçti (44 mevcut + 28 rapor testi). Testler: eksik kanıtta toplam skoru gizleme, tür ağırlıkları, N/A, tümü boş/tümü N/A, karşılaştırma protokolü, değişen ölçütler, stale baseline, P0 koşulları, HTML kaçırma, çevrimdışı HTML yapısı, otomatik CLI rapor üretimi ve eski üretim önbelleği anahtarlarının korunması. Claude manifest doğrulaması strict modda geçti.

Sentetik örnek rapor dengeli ağırlıklarla 69,6/100 ve önceki sentetik girdiye göre +5,0 puan hesaplıyor; sayılar gerçek oyun ölçümü değildir. Güncel sürüm yeni bir gerçek oyun veya cihaz testi yapıldığı anlamına gelmez.

Görsel tarayıcı önizlemesi denendi; browser URL politikası yerel file: adreslerini engelledi. Kısıt aşılmaya çalışılmadı. HTML yapısı, metinler ve sayısal sonuçlar programatik olarak doğrulandı; gerçek tarayıcı render/mobil taşma kontrolü bu ortamda doğrulanamadı.
