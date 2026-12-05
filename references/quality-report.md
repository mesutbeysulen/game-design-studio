# Türkçe kalite raporu

Her `gds.py audit <proje> <kanıt.json>` çağrısı Türkçe HTML raporu ve JSON kaydını `.game-design/reports/` altında benzersiz adlarla oluşturur. `--html <dosya.html>` konumu belirler; mevcut HTML/JSON üzerine yazılmaz. HTML dış bağımlılık veya ağ çağrısı içermez. Kanıtlar ayrıntı alanlarında metin olarak gösterilir; metinler HTML için kaçırılır. Mobil görünüm ve yazdırma stilleri dahildir; gerçek tarayıcı görünümünü ayrıca kontrol edin.

## Kanıt ve puanlar

Girdi `schemas/audit-evidence.schema.json` ile doğrulanır. Her değerlendirilen ölçütün kanıt dosyası bulunmalı ve SHA-256 eşleşmelidir. Derece 0–4, ölçüt ağırlığı >0; kategori skoru ağırlıklı derece ×25. `measured` ile `subjective` ayrıdır. Hash kontrolü bir gözlemin doğruluğunu kanıtlamaz; uzman incelemesi gerekir. Ses geri bildirimi kategorisi haptik cihaz testinin yerini tutmaz.

Toplam skor ancak tüm uygulanabilir kategoriler değerlendirildiyse yayımlanır. Eksik kategoriler sıfır/tam puan sayılmaz. Eksik raporda toplam yerine “tam değerlendirme bekleniyor”, ayrıca değerlendirilen alanların kısmi skoru ve ağırlıklı kapsam gösterilir. `not-applicable` gerekçe ister ve paydadan çıkarılır; tüm kategoriler uygulanamazsa skor/kapsam boş kalır. Eksik ölçütleri saklamak için kategoriyi “assessed” işaretlemeyin.

## Oyun türü ağırlıkları

`--genre auto` doğrulanmış `.game-design/project.json` türlerini kullanır. Eşleşme yoksa veya farklı profiller eşleşirse dengeli profil ve varsayım açıklaması gösterilir. `--genre balanced|platform-fighter|mobile-puzzle|platformer-arcade|rpg|strategy-simulation|3d` açık seçim sağlar. Bunlar plugin önerisidir, sektör standardı değildir. Tüm kategori ağırlıkları görünür; toplam 100. Hibrit veya farklı roguelike oyunlar için uygun açık profili seçin. Önce/sonra aynı ağırlıklarla hesaplanır.

## Önce / sonra

`--before <önceki-kanıt.json>` önceki girdi dosyasını yeniden doğrular; üretilmiş rapor JSON'u girdi şeması değildir. Tarihsel kanıt dosyalarını değişmez sürüm yollarında koruyun. Karşılaştırma için iki girdide `project_id`, `device`, `scenario`, `protocol_id` aynı ve dolu olmalıdır; `build` farklı olabilir. Protokol, ölçüm koşullarını ve ölçüt tanımlarını sürümler. Aynı kimlikle yöntemi değiştirmeyin.

Ölçüt adı, türü veya ağırlığı değişirse o kategoriye fark verilmez. Eksik kategoriler ve uygulanabilirlik değişiklikleri toplam farkını engeller. Cihaz/protokol uyumsuzsa neden gösterilir, sayısal fark yayımlanmaz. `is_example: true` sentetik rapora belirgin örnek etiketi ekler; sentetik ve gerçek denetim karşılaştırılmaz.

## Öncelik

Önerilerde eski impact/effort/risk alanları geçerlidir. Opsiyonel `severity`: critical/major/minor/cosmetic; `release_blocker`: boolean; `blocker_reason`: metin.

- P0: yalnızca `release_blocker: true`, `severity: critical` ve boş olmayan `blocker_reason` birlikte. Gerçek yayın engelinin kanıtını açıklayın.
- P1: diğer critical/major bulgular veya etki ≥4.
- P2: etki ≥2 olan diğer bulgular.
- P3: kalan bulgular.

Düşük VFX/animasyon puanı otomatik P0 değildir. Aynı öncelikte etki/efor azalan ve risk artan sıralanır. Puan ve renkler otomatik yayın onayı vermez. Renkler: ≥80 yeşil, ≥60 sarı, diğerleri kırmızı; erişilebilir metin puanları da gösterilir.
