# Türkçe kalite raporu örneği

Puanlar sentetiktir; gerçek bir oyunun kalitesini temsil etmez. Dengeli ağırlıklarla toplam 69,6; aynı ölçütlerde önceki örneğe göre +5,0 puan gösterilir. Düşük VFX puanı P0 üretmez.

Plugin kökünden:

```sh
python3 scripts/gds.py audit examples/quality-report examples/quality-report/after.json --before examples/quality-report/before.json --genre balanced
```

Komut, yeni bir Türkçe HTML raporu ve JSON kaydını projenin `.game-design/reports/` dizinine oluşturur. Mevcut kayıtların üzerine yazmaz. Gerçek projelerde kanıtları ve senaryo/protokol kimliklerini gerçek değerlerle doldurun.
