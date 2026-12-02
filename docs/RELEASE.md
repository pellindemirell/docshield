# Veilnexa v0.1.0 yayın kapıları

**Durum: Windows adayı yerelde üretildi ve geliştirici EXE kabulü geçti; temiz Windows kabulü ve GitHub Release bekliyor.** [Public repo](https://github.com/pellindemirell/veilnexa), [mevcut demo](https://veilnexa.streamlit.app/), MIT lisansı ve Git geçmişi korunur.

| Kontrol | Durum | Kanıt |
|---|---|---|
| Marka ve doğrulanmış kaynak | PASS | `d82d652` [PR #14](https://github.com/pellindemirell/veilnexa/pull/14) ile main'e alındı; [son main CI](https://github.com/pellindemirell/veilnexa/actions/runs/46756901181) geçti. |
| Anonim canlı kabul | PASS | [İşlevsel kabul kaydı](POST-MERGE-VERIFICATION.md): HTTPS, 5 sentetik örnek, tur+eng OCR, kutu düzenleme, onay ve gerçek PNG çıktısı. |
| Cloud profili uyumluluğu | PASS | [İki gerçek sürüm çiftiyle 126’şar test](CLOUD-RUNTIME-DECISION.md). |
| Cloud ile yerel/CI ortam eşitliği | BLOCKED | Cloud Python 3.14.10 ve PyArrow 24.0.0, yerel/CI Python 3.13 ve PyArrow 26.0.1. Mevcut demo işlevsel; ortamın aynı olduğu iddia edilmez. |
| Windows ZIP/SHA ve bildirimler | PASS | [Gerçek paket kimliği, lisanslar ve bütünlük kanıtı](FINAL-DELIVERY-REPORT.md). |
| Geliştirici Windows / gerçek EXE | PASS | Aynı ZIP’ten PNG/JPEG OCR, düzenleme, onay, tam PNG piksel/metadata, indirme ve kapanış; Edge. |
| Temiz Windows x64 | BLOCKED | Python/Git/Tesseract önceden bulunmayan erişilebilir temiz konuğun ve varsayılan tarayıcı kabulünün kanıtı yok. |
| v0.1.0 tag, GitHub Release ve indirme | BLOCKED | Doğrulanmış paket ve SHA-256 olmadan yayımlanmaz. Repo görünürlüğü değişmez. |
| Portföy materyalleri | PASS | [Tanıtım paketi](marketing/README.md), [sürüm notu taslağı](RELEASE-NOTES-v0.1.0.md), üç gerçek ekran, kapak ve 43,92 saniyelik gerçek akış videosu. LinkedIn'de hiçbir gönderi yayımlanmadı. |

Kullanıcı bütün zorunlu koşullardan sonra otonom yayın yetkisi verdi; yeni onay beklenmiyor. Koşul engelleri onay engeli olarak gösterilmez. Windows runtime’ının ayrı 20 bilinen belge ölçümünde 2 FN ve P95 3,252 sn bulundu; bu sınır ve yeni motorun eski 108 belgelik sonuçlarla aynı olmadığı sürüm notlarında korunmalı.

## Canlı uygulamayı koruma

Mevcut uygulama `pellindemirell/veilnexa`, `main`, `app.py` ve aynı URL üzerinde kalır. `DOCSHIELD_MODE` tanımlanmaz veya `demo` kullanılır; gerçek belge yüklemesine izin veren `local` değeri yalnız kendi bilgisayarınızda kullanılmalıdır. Cloud logu ve anonim kullanıcı akışı ayrı doğrulamalardır. Python sürümünü değiştirmek için [Streamlit'in yayın yönergesi](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app) mevcut uygulamanın silinip tekrar yayımlanmasını gerektirirse bu işlem yapılmaz. Kapsam dışı yeni uygulama, URL veya ücretli hizmet kullanılmaz.

Uygulama kaynaklarında değişiklik olursa başarılı CI ve güvenlik incelemesinden sonra işlevleri doğrulayın: doğru main kaynak sürümü → anonim HTTPS erişimi → sentetik örnek seçimi → gerçek OCR → kutu düzenleme → onay → PNG indirme → seçili piksellerin siyah ve kaynak metadata'sının çıktıda bulunmaması. Uploader'ın public demoda olmadığını da kontrol edin. Teknik geri alma, geçmişi yeniden yazmak yerine doğrulanmış değişikliği revert edip aynı uygulamada yeniden doğrulamayla yapılır.

## Windows paketi yayın sırası

1. Onaylanacak aday commit'te otomatik testleri ve Linux CI'ı çalıştırın; Windows paketinin üçüncü taraf bildirimlerini inceleyin.
2. Temiz Windows x64 ortamında ZIP'i yönetici işlemi olmadan açıp uygulamayı başlatın. Loopback, OCR, kutu düzenleme, onay, PNG indirme ve kapanışın tamamını test edin. Kullanıcıya SmartScreen ve yayıncı imzası durumu açıklanır; güvenlik araçlarının kapatılması istenmez.
3. ZIP'in SHA-256'sını çıkarın. Aday commit ve kabul kaydıyla eşleştirin. Mevcut tag/yayınları tekrar kontrol edin, uygun tag'i doğrulanmış commit'e bağlayın.
4. [Sürüm notlarını](RELEASE-NOTES-v0.1.0.md), ZIP'i ve SHA-256'yı birlikte yayımlayın. Anonim indirme URL'sinden paketi alıp aynı hash'i doğrulamadan rehbere indirme bağlantısı eklemeyin.
5. [#11](https://github.com/pellindemirell/veilnexa/issues/11) ve [#12](https://github.com/pellindemirell/veilnexa/issues/12) yalnız kabul koşulları sağlandıktan sonra kapatılır. LinkedIn metinleri kullanıcıya teslim edilir, hesapta yayımlanmaz.

[Dağıtım ve doğrulama durumu](FINAL-DELIVERY-REPORT.md) · [Kullanıcı için Windows kaynaktan çalışma rehberi](marketing/WINDOWS-KULLANIM.md) · [Değişiklik günlüğü](../CHANGELOG.md)
