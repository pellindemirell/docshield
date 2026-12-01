# v0.1.0 sürüm adayı ve yayın yönergesi

**Canlı yayın henüz doğrulanmadı.** Repo Private. Kullanıcı 1 Aralık 2026'da MIT lisansını ve yalnız sentetik örnekli demo deploy'unu onayladı. LICENSE eklendi; platform erişimi ve dağıtım doğrulaması izleniyor. Public repo ve GitHub release onayı verilmedi; tag henüz oluşturulmadı.

Mevcut harici adım: `https://share.streamlit.io/` hesabında giriş. Giriş ekranı kullanım şartlarının kabulünü içerdiğinden kullanıcı bu adımı tamamlamalıdır. Hesap girişi veya yeni GitHub erişim izni otomatik kabul edilmedi. Girişten sonra aşağıdaki repo/branch/app.py ayarları uygulanacak; Private repo korunacak.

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

- [x] Son kaynak commit'i üzerinde 93 yerel test başarılı; pytest exit 0.
- [x] Uzak GitHub Actions sonucu ayrıca doğrulanmış: run 46689330020, verify succeeded (2m 22s).
- [x] Gerçek OCR holdout raporu ve bilinen yanlış negatifler kaydedilmiş; 59 TP, 2 FP, 13 FN.
- [x] Kullanıcı MIT lisansını seçti; LICENSE eklendi.
- [x] Kullanıcı yalnız sentetik örnekli canlı demo deploy'unu, kaynak repo Private kalacak şekilde onayladı.
- [ ] Public repo gerekiyorsa bunun için ayrı açık onay alınmış; private tercih kendiliğinden değiştirilmemiş.
- [ ] Cloud'da Python ve apt paketleri gerçekten kurulmuş; `tur` + `eng` doğrulanmış.
- [ ] Demo uploader içermez; backend örnek allowlist'i çalışır; `DOCSHIELD_MODE=local` bulutta kullanılmaz.
- [ ] Bağımsız ikinci cihaz/ağda HTTPS, soğuk açılış, analiz, düzenleme, indirme ve mobil görünüm doğrulanmış.
- [ ] Yalnız doğrulanmış gerçek URL README'ye eklenmiş.
- [ ] Tag yokluğu kontrol edilip kullanıcı onayıyla v0.1.0 tag/release hazırlanmış.

## Community Cloud ekran adımları

Güncel resmî kaynaklar 1 Aralık 2026'da kontrol edildi: [bağımlılıklar](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies), [durum/sınırlamalar](https://docs.streamlit.io/deploy/streamlit-community-cloud/status), [deploy](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app).

1. Kullanıcı Streamlit Community Cloud hesabında giriş yapar. Hesap açma, şart kabulü veya geniş GitHub yetkisi istenirse kullanıcı tamamlar.
2. Private repo erişimi için platformun istediği GitHub yetkileri ve deploy key mekanizmasını kullanıcı inceler; mevcut Private repo tercihi değiştirilmez. Kaynak görünürlüğü ile uygulama erişimini ayrı değerlendirir.
3. **Create app** alanında repository `pellindemirell/docshield`, branch `main`, main file path `app.py` seçilir.
4. Advanced settings içinde Python 3.13 seçeneğinin gerçekten mevcut olduğu doğrulanır. Yerelde bu sürüm doğrulandı; başka sürüme test yapmadan geçilmez.
5. Ortamda `DOCSHIELD_MODE` tanımlanmaz (varsayılan demo) veya açıkça `demo` kullanılır. `local` hiçbir zaman verilmez. Harici OCR secret/API anahtarı gerekmez.
6. `requirements.txt`/`constraints.txt` Python paketlerini, `packages.txt` apt sistem paketlerini tanımlar. Build logunda Tesseract ve tur/eng kurulumu doğrulanır. Ücretsiz kaynak sınırları o günkü platform ekranından kontrol edilir; ücretsiz çalışma garanti edilmez.
7. Kullanıcı deploy'u onayladıktan sonra **Deploy** yapılır. Ücretli plan, domain veya tunnel kullanılmaz.
8. Gerçek HTTPS adresinde örnek seç → analiz → kutu düzenle → onay → PNG indir akışı ikinci cihazda denenir. Ancak bundan sonra canlı URL ve yayın durumu güncellenir.

## Ekran kaydı ve portföy

`assets/screenshots` altındaki görseller gerçek Chromium oturumundan, yalnız sentetik belgelerle üretilir. Sosyal önizleme hedefi 1200×630'dur. Görüntülerde hesap bildirimi, token, kişisel dosya yolu veya gerçek belge bulunmamalıdır.

30–45 saniyelik gerçek ekran kaydı planı:

1. 0–5 sn: DocShield ve paylaşım öncesi hassas veri problemi.
2. 5–15 sn: sentetik örneği aç ve Analiz et.
3. 15–25 sn: bir adayı sil, yeni kutu çiz, taşı ve boyutlandır.
4. 25–35 sn: inceleme onayı, önce/sonra, PNG indir.
5. 35–45 sn: yalnız doğrulanmış GitHub/demo bağlantıları ve rapordan bir sentetik ölçüm.

Gerçek ekran kaydı henüz üretilmedi. Maket video, gerçek ürün kaydı olarak sunulmaz. Kullanıcı Windows ekran kayıt aracıyla yalnız uygulama penceresini kaydedip bildirimleri kapatarak bu akışı çekebilir.

## LinkedIn — yayın sonrası kullanıcı taslağı

Bu metin şu an yayımlanacak bir lansman değildir. Canlı demo doğrulandıktan sonra gerçek bağlantı ve ölçümlerle tamamlanır; paylaşımı kullanıcı yapar.

> DocShield ile belge ve ekran görüntülerindeki hassas alanları, paylaşmadan önce kullanıcı incelemesiyle kalıcı olarak sansürlemek için bir araç geliştirdim.
>
> Türkçe/İngilizce Tesseract OCR, T.C. kimlik/TR IBAN/telefon/e-posta adayları, elle düzenlenen kutular ve metadata taşımayan PNG çıktısı.
>
> Testler ve küçük sentetik holdout sonuçları: [docs/EVALUATION.md içindeki doğrulanmış değerler]. Demo yalnız kurgu örnekleri kabul eder; otomatik tespit alan kaçırabilir.
>
> Demo: [yalnız doğrulanmış URL] · GitHub: [erişilebilir repo URL]
>
> #Python #SoftwareDevelopment #DataPrivacy #ComputerVision

İlk paylaşım gerçek kısa videoyla yapılır. Kullanıcı isterse gönderiyi profil Öne Çıkanlar bölümüne ekler. Sonraki içerik konusu OCR token koordinatları veya metadata kontrolü olabilir. İlk 7 gün yalnız anonim platform istatistikleri ve gönüllü geri bildirimler izlenir; kullanıcı verisi takip eden tracker eklenmez. OpenSource etiketi yalnız uygun proje lisansı ve public repo olduğunda kullanılır.
