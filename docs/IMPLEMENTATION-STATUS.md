# DocShield uygulama durumu

Hedef: v0.1.0. Tarih: 1 Aralık 2026. Yerel branch: `main`.

Durumlar: TODO, IN_PROGRESS, PASS, BLOCKED. PASS yalnız gerçekleşmiş kabul koşulları içindir. Uzak CI ile yerel sonuçlar ayrı izlenir. GitHub Issues mevcut olmadığında bu dosya yerel kayıt olarak kullanılır.

| Faz | Durum | Kanıt / komut | Test sayısı | Commit | Açık risk / sonraki adım |
|---|---|---|---|---|---|
| P01 Başlangıç | PASS | Private repo tarayıcıda oluşturuldu; `git push -u origin main` exit 0 | 0 | cc31279 | https://github.com/pellindemirell/docshield ; eklenti Issues erişimi 404, yerel takip |
| P02 Ortam/OCR | PASS | Python 3.13.14; pip install exit 0; gerçek OCR 44 token; tur+eng | Smoke 1 | 57a9526 | Tesseract 5.5.3.20260724, proje içi portable; Linux/Cloud ayrıca doğrulanacak |
| P03 Kapsam/gizlilik | PASS | compileall exit 0; backend fail-closed modu unit test edildi | Unit grubunda | 060d755 | Mimari/gizlilik belgeleri mevcut |
| P04 Sentetik veri | PASS | generate_samples.py exit 0: 40 belge, 5 public; manifest doğrulandı | 7 | Commit hazırlanıyor | Font OFL-1.1; gerçek veri yok |
| P05 Görüntü doğrulama | PASS | pytest tests/unit exit 0 | İlgili testler unit grubunda | Commit hazırlanıyor | Bozuk/limit/alpha/EXIF/animasyon/bomb testleri |
| P06 OCR/eşleme | IN_PROGRESS | Gerçek OCR çalıştı; split-token eşleme unit testleri geçiyor | İlgili testler unit grubunda | Commit hazırlanıyor | Fixture OCR entegrasyonu tamamlanacak |
| P07 Dedektörler | IN_PROGRESS | pytest tests/unit: 79 passed, exit 0 | Unit toplamı 79 | Commit hazırlanıyor | Gerçek OCR IBAN karakter karışıklığı inceleniyor |
| P08 UI/düzenleyici | IN_PROGRESS | Gerçek tarayıcıda render doğrulandı | Browser E2E hazırlanıyor | — | JSON float/int aktarımı düzeltildi; tekrar test gerekli |
| P09 PNG redaksiyon | IN_PROGRESS | Piksel/metadata/onay unit testleri geçiyor | Unit toplamı içinde | — | Gerçek indirme E2E hazırlanıyor |
| P10 Test/ölçüm/CI | IN_PROGRESS | 79 unit geçti, exit 0; ilk tur 1 fail düzeltildi | 79 | — | Holdout ve CI sırada |
| P11 Canlı demo | TODO | — | — | — | Deploy onayı ve bağımsız cihaz doğrulaması gerekli |
| P12 Sürüm/portföy | TODO | — | — | — | Lisans, public yayın ve release onayı gerekli |

## Ortam

- Çalışma dizini başlangıçta boştu; kullanıcı dosyası değiştirilmedi.
- `python --version`: Python 3.13.14 (exit 0). Windows `py` launcher kurulum bulamıyor; komutlarda `python` kullanılacak.
- `gh auth status`: geçersiz CLI oturumu (exit 1); parola veya token okunmadı.
- Bağlı GitHub hesabı: `pellindemirell`. GitHub repo görünürlüğü: kullanıcı Private seçti.
- İlk pip denemesi sandbox DNS erişiminde başarısız (exit 1); proje sanal ortamına ağ erişimi ile yeniden kurulum başlatıldı.
- `git push -u origin main` exit 0; Git credential manager mevcut erişimi kullandı. Yeni parola/token alınmadı.
- Tesseract conda-forge Windows paketi bulunamadı. Resmî Windows dağıtımı ve 7-Zip MSI dosya çıkarımıyla yalnız `.tools` altında portable ortam hazırlandı; sistem kurulumu yapılmadı. `TESSDATA_PREFIX` göreli ASCII yolu, Türkçe çalışma dizininde native dosya yolu hatasını önler.
- Streamlit AppTest sandbox içinde bekledi; yükseltilmiş yerel çalıştırmada exit 0, exception yok. Önizleme sadece loopback üzerinde.
