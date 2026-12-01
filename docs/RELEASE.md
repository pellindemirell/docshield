# v0.1.0 sürüm adayı ve yayın yönergesi

**Güncel durum: yeni recall main/canlıda doğrulandı; release ayrı onay bekliyor.** Ürün adı Veilnexa, sloganı **Privacy Beyond the Surface**, açıklaması **Intelligent Sensitive Data Redaction Studio**. [Public repo](https://github.com/pellindemirell/veilnexa), geçmiş, issue kayıtları ve MIT korundu.

2 Aralık yeni görevinde mevcut `veilnexa/main/app.py` Cloud uygulaması bulundu. Kullanıcı yalnız mevcut main için reboot'u onayladı; aynı [HTTPS demosu](https://veilnexa.streamlit.app/) iki temiz anonim Chromium oturumunda OCR, kutu düzenleme, onay, tüm PNG pikselleri/metadata/indirme ve ziyaretçinin local modu açamaması kontrollerini geçti. Yeni deployment/URL veya tag/release oluşturulmadı. PR #14 daha sonra açık onayla d82d652 merge commit’iyle main’e alındı. Aynı Cloud uygulaması yeni kaynağı otomatik yükledi; iki yeni anonim oturumda bütün canlı kontroller tekrar geçti. Release/final lansman ayrı onay bekler.

Güncel aday Dev Container Python3.13 kullanır; CORS/XSRF kapatma ve sabitlenmemiş ek Streamlit kurulumu kaldırıldı. Kullanıcı commit'i geçmişte korunur; container ayrıca çalıştırılmadı. Cloud loglarında Python3.14.10, tur+eng kurulumu ve platformun PyArrow26.0.1→24.0.0 değişikliği görüldü. Yerel/CI3.13 pinleriyle tam eşitlik yoktur. Python sürümünü mevcut Cloud uygulamasında değiştirmek resmî yönergede silip yeniden deploy gerektirir; kullanıcı silmeyi yasakladığından yapılmadı. Tam sürüm/ortam eşitlemesi bekleyen kapıdır.

## Changelog

- PNG/JPEG doğrulama, EXIF yönü, opak beyaz zemin ve limitler.
- Tesseract tur+eng; satır/token koordinat eşlemesi; dört alan türü ve inceleme durumları.
- Fare/klavye/sayısal kontrollerle çift yönlü SVG kutu düzenleyici.
- Belge kimliği/revizyon ve kullanıcı onayı; düzenlemede çıktının iptali.
- Geri alınabilir katman taşımayan opak siyah piksel sansürü, metadata'sız yeni RGB PNG.
- 40 sentetik fixture, 20 belge holdout, gerçek OCR ve Chromium testleri, Linux CI iş akışı.

## Bilinen sınırlamalar

OCR'nin tespit ettiği her aday gerçek veri değildir. Tüm hassas alanlar bulunamayabilir. EXIF olmadan 90° dönük metin ve satır sonuna bölünmüş e-posta/IBAN için manuel inceleme gerekir. Tam token kapatma ve padding fazla sansür oluşturabilir. Piksel testleri seçilmiş kutuları doğrular; seçilmemiş alanların güvenli olduğunu kanıtlamaz. Ölçümler yalnız küçük sentetik set içindir.

## Yayın kapıları

- [x] Recall adayında125-test tam turu60,78sn, exit0;93 mevcut +32 yeni, gerçek tur+eng OCR ve3 Chromium E2E. Sonradan eklenen freeze kontrolüyle126 farklı test; ek iki veri/hash testi0,88sn geçti.
- [x] Önceki sürümün uzak GitHub Actions sonucu ayrıca doğrulanmış: run 46689330020, verify succeeded (2m 22s). Marka commit'inin CI sonucu ayrıca kontrol edilir; önceki sonuç yeni commit'in kanıtı değildir.
- [x] Recall branch Linux CI46751149057:126 passed24,89sn; ac1a0aa CI46751934863 success. Yeni adayın kaynak/dependency freeze kontrolü dahil; [draft PR #14](https://github.com/pellindemirell/veilnexa/pull/14) açık.
- [x] Gerçek OCR holdout raporu ve bilinen yanlış negatifler kaydedilmiş; 59 TP, 2 FP, 13 FN.
- [x] Kullanıcı MIT lisansını seçti; LICENSE eklendi.
- [x] Güncel onay kaydı: Public korunur; reboot ve daha sonra PR #14 merge/mevcut Cloud güncellemesi ayrı açık onaylarla yapıldı. Release/final lansman onayı beklenir.
- [x] İzlenen kaynak ve 15 commit'in metin farkları üzerinde gizli anahtar kalıpları/gizli dosya adları tarandı; eşleşme yok. Bu sınırlı tarama tam güvenlik garantisi değildir; mevcut Public görünürlük bu çalışma tarafından açılmadı.
- [x] Mevcut Cloud Python3.14.10 ve apt tur+eng logda; gerçek OCR akışı doğrulandı. Yerel/CI sürümüyle eşit değildir.
- [x] Mevcut demo uploader içermez; ziyaretçi query parametresiyle local modu açamadı. Backend allowlist regresyon testleri geçti.
- [x] İki bağımsız boş-cookie Chromium oturumunda HTTPS/analiz/düzenleme/onay/PNG pikselleri ve indirme doğrulandı; ikinci fiziksel cihaz iddiası yok.
- [x] Doğrulanmış mevcut-main URL'si README'ye eklenmiş; aday sürümle karıştırılmıyor.
- [x] PR #14 main merge ve mevcut Cloud güncellemesi açık onayla tamamlandı; yeni sürüm anonim kabulü geçti.
- [ ] Cloud runtime/dependency farkı giderilmiş veya açık kapsam kararıyla tam doğrulanmış.
- [ ] Tag yokluğu kontrol edilip kullanıcı onayıyla v0.1.0 tag/release hazırlanmış.

## Community Cloud ekran adımları

Güncel resmî kaynaklar 1 Aralık 2026'da kontrol edildi: [bağımlılıklar](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies), [durum/sınırlamalar](https://docs.streamlit.io/deploy/streamlit-community-cloud/status), [deploy](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app).

1. Kullanıcı Streamlit Community Cloud hesabında giriş yapar. Hesap açma, şart kabulü veya geniş GitHub yetkisi istenirse kullanıcı tamamlar.
2. Platform yeni GitHub yetkileri isterse kullanıcı inceler. Repo görünürlüğüne dokunulmaz. Kaynak görünürlüğü ile uygulama erişimi ayrı değerlendirilir.
3. **Create app** alanında repository `pellindemirell/veilnexa`, branch `main`, main file path `app.py` seçilir.
4. Advanced settings içinde Python 3.13 seçeneğinin gerçekten mevcut olduğu doğrulanır. Yerelde bu sürüm doğrulandı; başka sürüme test yapmadan geçilmez.
5. Ortamda `DOCSHIELD_MODE` tanımlanmaz (varsayılan demo) veya açıkça `demo` kullanılır. `local` hiçbir zaman verilmez. Harici OCR secret/API anahtarı gerekmez.
6. `requirements.txt`/`constraints.txt` Python paketlerini, `packages.txt` apt sistem paketlerini tanımlar. Build logunda Tesseract ve tur/eng kurulumu doğrulanır. Ücretsiz kaynak sınırları o günkü platform ekranından kontrol edilir; ücretsiz çalışma garanti edilmez.
7. Kullanıcı yayın bekletme kararını kaldırıp yeniden deploy istediğinde **Deploy** yapılır. Ücretli plan, domain veya tunnel kullanılmaz.
8. Gerçek HTTPS adresinde örnek seç → analiz → kutu düzenle → onay → PNG indir akışı ikinci cihazda denenir. Ancak bundan sonra canlı URL ve yayın durumu güncellenir.

## Ekran kaydı ve portföy

Gerçek Chromium aday oturumundan üç ekran `assets/screenshots` içinde, aynı şablondaki 1200×630 kapak `assets/social-preview.png` içinde güncellendi. UI/CSS/logo tasarımı değiştirilmedi.

**Gerçek aday videosu:** `assets/promo/veilnexa-demo.mp4`, **43,92 saniye**, H.264, 1440×1000, Türkçe altyazı, ses yok. Ayrı altyazı `assets/promo/veilnexa-demo.tr.srt`. Sentetik örnek seçimi, gerçek OCR, çiz/taşı/resize/sil, kullanıcı onayı, önce/sonra ve gerçek PNG indirme gösterilir. İlk/çıktı kareleri görsel olarak incelendi. Altyazıdaki ölçümler dondurulmuş 108 belgeye aittir; mevcut main demosu ile yeni aynı dondurulmuş pipeline olduğu açıklanır. Bu bir maket değildir; hiçbir sosyal platforma gönderilmedi.

## GitHub Release ve LinkedIn taslakları

- [v0.1.0 Release açıklaması](RELEASE-NOTES-v0.1.0.md): incelemeye hazır; tag veya Release oluşturulmadı.
- [Türkçe ve İngilizce LinkedIn metinleri](MARKETING.md): gerçek sayılar, sınırlar, aday branch bağlantısı ve mevcut main demo ayrımıyla hazır; paylaşılmadı.
- Onaylı merge/canlı güncelleme tamamlandı; runtime farkı ve ayrı release/final lansman kapıları açık tutulur. Link veya yayın başarısı uydurulmaz.
