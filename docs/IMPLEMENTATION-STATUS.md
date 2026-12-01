# DocShield uygulama durumu

Hedef: v0.1.0. Tarih: 1 Aralık 2026. Yerel branch: `main`.

Durumlar: TODO, IN_PROGRESS, PASS, BLOCKED. PASS yalnız gerçekleşmiş kabul koşulları içindir. Uzak CI ile yerel sonuçlar ayrı izlenir. GitHub Issues mevcut olmadığında bu dosya yerel kayıt olarak kullanılır.

| Faz | Durum | Kanıt / komut | Test sayısı | Commit | Açık risk / sonraki adım |
|---|---|---|---|---|---|
| P01 Başlangıç | IN_PROGRESS | `git init -b main` exit 0; GitHub CLI oturumu geçersiz | 0 | İlk commit hazırlanıyor | Private repo kullanıcı tarafından onaylandı; tarayıcı ile oluşturulacak |
| P02 Ortam/OCR | IN_PROGRESS | Python 3.13.14; `.venv` oluşturuldu | 0 | — | Tesseract bulunamadı; Python paketleri kuruluyor |
| P03 Kapsam/gizlilik | TODO | — | — | — | — |
| P04 Sentetik veri | TODO | — | — | — | — |
| P05 Görüntü doğrulama | TODO | — | — | — | — |
| P06 OCR/eşleme | TODO | — | — | — | — |
| P07 Dedektörler | TODO | — | — | — | — |
| P08 UI/düzenleyici | TODO | — | — | — | — |
| P09 PNG redaksiyon | TODO | — | — | — | — |
| P10 Test/ölçüm/CI | TODO | — | — | — | — |
| P11 Canlı demo | TODO | — | — | — | Deploy onayı ve bağımsız cihaz doğrulaması gerekli |
| P12 Sürüm/portföy | TODO | — | — | — | Lisans, public yayın ve release onayı gerekli |

## Ortam

- Çalışma dizini başlangıçta boştu; kullanıcı dosyası değiştirilmedi.
- `python --version`: Python 3.13.14 (exit 0). Windows `py` launcher kurulum bulamıyor; komutlarda `python` kullanılacak.
- `gh auth status`: geçersiz CLI oturumu (exit 1); parola veya token okunmadı.
- Bağlı GitHub hesabı: `pellindemirell`. GitHub repo görünürlüğü: kullanıcı Private seçti.
- İlk pip denemesi sandbox DNS erişiminde başarısız (exit 1); proje sanal ortamına ağ erişimi ile yeniden kurulum başlatıldı.
