# v0.1.0 sürüm adayı ve yayın yönergesi

**Güncel durum: canlı demo ve release yayını kullanıcı talimatıyla beklemede.** Ürün adı Veilnexa, sloganı **Privacy Beyond the Surface**, açıklaması **Intelligent Sensitive Data Redaction Studio**. Mevcut repo [pellindemirell/veilnexa](https://github.com/pellindemirell/veilnexa) olarak yeniden adlandırıldı; repo kimliği, Git geçmişi, issue kayıtları ve MIT lisansı korundu.

Repo bu çalışmanın başında Public olarak doğrulandı. Kullanıcıya bildirildikten sonra gelen **“Görünürlüğe dokunma; yayını beklet”** yanıtı gereği görünürlük değiştirilmedi, Cloud deploy'u veya tag/release oluşturulmadı. Önceki deploy ve release onayları şu anda yayın başlatmak için kullanılmıyor. Kullanıcı Cloud girişini tamamladığını bildirdi; canlı ortam kurulumu ve erişim testleri henüz yapılmadı. Aşağıdaki Cloud adımları yalnız gelecekte yayın yeniden istendiğinde uygulanacak yönergedir.

Uzak depoya ayrıca eklenen `.devcontainer/devcontainer.json` kullanıcı commit'i değiştirilmeden korundu. Python 3.11 imajı ve CORS/XSRF kapatma seçenekleri bu kaydın Python 3.13 testleri kapsamında değildir; yayın öncesi ayrı değerlendirilmelidir. `requirements.txt`, `constraints.txt`, `packages.txt` ve `.streamlit/config.toml` marka çalışmasında değiştirilmedi.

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

- [x] Veilnexa marka değişikliği üzerinde mevcut 93 yerel test başarılı; 49,62 sn, pytest exit 0; gerçek tur+eng OCR ve 3 Chromium E2E dahil.
- [x] Önceki sürümün uzak GitHub Actions sonucu ayrıca doğrulanmış: run 46689330020, verify succeeded (2m 22s). Marka commit'inin CI sonucu ayrıca kontrol edilir; önceki sonuç yeni commit'in kanıtı değildir.
- [x] Gerçek OCR holdout raporu ve bilinen yanlış negatifler kaydedilmiş; 59 TP, 2 FP, 13 FN.
- [x] Kullanıcı MIT lisansını seçti; LICENSE eklendi.
- [x] Son yayın kararı kaydedildi: mevcut Public görünürlüğe dokunulmayacak; demo ve release yayını bekletilecek.
- [x] İzlenen kaynak ve 15 commit'in metin farkları üzerinde gizli anahtar kalıpları/gizli dosya adları tarandı; eşleşme yok. Bu sınırlı tarama tam güvenlik garantisi değildir; mevcut Public görünürlük bu çalışma tarafından açılmadı.
- [ ] Cloud'da Python ve apt paketleri gerçekten kurulmuş; `tur` + `eng` doğrulanmış.
- [ ] Demo uploader içermez; backend örnek allowlist'i çalışır; `DOCSHIELD_MODE=local` bulutta kullanılmaz.
- [ ] Bağımsız ikinci cihaz/ağda HTTPS, soğuk açılış, analiz, düzenleme, indirme ve mobil görünüm doğrulanmış.
- [ ] Yalnız doğrulanmış gerçek URL README'ye eklenmiş.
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

`assets/screenshots` altındaki görseller gerçek Chromium oturumundan, yalnız sentetik belgelerle üretilir. Sosyal önizleme hedefi 1200×630'dur. Görüntülerde hesap bildirimi, token, kişisel dosya yolu veya gerçek belge bulunmamalıdır.

30–45 saniyelik gerçek ekran kaydı planı:

1. 0–5 sn: Veilnexa ve paylaşım öncesi hassas veri problemi.
2. 5–15 sn: sentetik örneği aç ve Analiz et.
3. 15–25 sn: bir adayı sil, yeni kutu çiz, taşı ve boyutlandır.
4. 25–35 sn: inceleme onayı, önce/sonra, PNG indir.
5. 35–45 sn: yalnız doğrulanmış GitHub/demo bağlantıları ve rapordan bir sentetik ölçüm.

Gerçek yerel Veilnexa oturumundan **43,8 saniyelik** kayıt hazırlandı: `artifacts/veilnexa-demo.mp4` (H.264, 1440×1000, ses yok, Türkçe altyazı görüntüye işlendi). Ayrı altyazı: `artifacts/veilnexa-demo.tr.srt`. Örnek seçimi, gerçek OCR, kutu çizme/taşıma/boyutlandırma/silme, inceleme onayı, kalıcı PNG sansürü ve indirme gösterilir. Kayıt sentetik belge kullanır; son karede canlı demonun henüz yayımlanmadığı belirtilir. İlk ekran ve sansürlü çıktı kareleri incelendi. Video yerel, Git dışında tutulan bir teslimdir; yüklenmedi veya yayımlanmadı. `assets/screenshots` ve sosyal önizleme yeni markayla yenilendi; mevcut tasarım korundu.

## LinkedIn — kullanıcı paylaşım taslağı

Bu taslak yayımlanmadı. Yayın beklerken canlı demo iddiası içermez; paylaşımı kullanıcı yapar.

> Veilnexa — Privacy Beyond the Surface.
>
> Intelligent Sensitive Data Redaction Studio: belge ve ekran görüntülerindeki hassas alanları paylaşmadan önce kullanıcı incelemesiyle kalıcı olarak sansürleyen projem. Önceki adı DocShield; aynı işlevsellik ve tasarım yeni marka adıyla devam ediyor.
>
> Türkçe/İngilizce Tesseract OCR, T.C. kimlik/TR IBAN/telefon/e-posta adayları, elle düzenlenen kutular ve metadata taşımayan PNG çıktısı.
>
> 93 otomatik test geçti. Sabit 20 belgeli sentetik holdout'ta precision %96,72, recall %81,94, F1 %88,72; 13 kaçırılan alan ve 2 yanlış pozitif var. Bunlar gerçek belge performansı değildir; insan incelemesi gerekir. Demo modu yalnız kurgu örnekleri kabul eder.
>
> GitHub: https://github.com/pellindemirell/veilnexa · Canlı demo ve v0.1.0 release yayını şu anda beklemede.
>
> #Python #SoftwareDevelopment #DataPrivacy #ComputerVision

İlk paylaşım gerçek kısa videoyla yapılır. Kullanıcı isterse gönderiyi profil Öne Çıkanlar bölümüne ekler. Sonraki içerik konusu OCR token koordinatları veya metadata kontrolü olabilir. İlk 7 gün yalnız anonim platform istatistikleri ve gönüllü geri bildirimler izlenir; kullanıcı verisi takip eden tracker eklenmez. OpenSource etiketi yalnız uygun proje lisansı ve public repo olduğunda kullanılır.
