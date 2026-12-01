# Veilnexa lansman hazırlığı — 2 Aralık 2026

## Faz 1 — Repository audit

- Başlangıç: yerel `main` ve uzak `origin/main` aynı `85b2a972517187eff80bddee8d7e6d595cb07774`; 17 commit. Fetch ve uzak branch/tag listesi doğrulandı. Tag veya release yok.
- Origin: `https://github.com/pellindemirell/veilnexa.git`. Public repo, aynı kimlik `1479507942`; MIT lisansı mevcut. Görünürlük ve geçmiş değiştirilmiyor.
- Commit edilmemiş iki kullanıcı belgesi (`01-docshield.md`, `DOCSHIELD-CODEX-MASTER.md`) korunuyor ve kapsam dışında bırakılıyor. Başlangıçta izlenen dosyalarda diff yok.
- Issue #1–#10 CLOSED; #11 ve #12 OPEN. Recall için benzer issue bulunmadı. Açık issue açıklamalarındaki Private/eski marka/kayıt yok bilgileri güncellenecek; kabul koşulları gerçekleşmeden kapatılmayacak.
- Son main CI: [46744397684](https://github.com/pellindemirell/veilnexa/actions/runs/46744397684), `85b2a97`, success. Yeni geliştirme için ayrı Linux CI gereklidir.
- Streamlit hesabında mevcut uygulama görüldü: `veilnexa ∙ main ∙ app.py`, adres `https://veilnexa.streamlit.app/`. Uygulama açılıyor; sekme başlığı ve slogan Veilnexa iken iç wordmark hâlâ DocShield görünüyor. Kaynak ile çalışan ortam arasında fark var. Yeni deployment/reboot/URL değişikliği yapılmadı. Python sürümü ve anonim işlevsel akış henüz doğrulanmadı.
- Geliştirme branch'i: `codex/recall-launch-readiness`; main'e birleştirme ve canlı güncelleme için kullanıcı onayı beklenecek.
- Kullanıcının Dev Container commit'i aynen korunuyor. Python 3.11 imajı ve CORS/XSRF kapatma seçenekleri üretim doğrulaması değildir; mevcut güvenli Streamlit config'i korunur.

## Faz 2 — Complete rebranding

Kaynak marka denetimi PASS: app.py başlığı/sloganı/PNG adı, src/ui/styles.py marka/açıklaması, README, sosyal görsel ve sentetik başlıklar Veilnexa. Favicon ve logo simgesinde eski marka metni yok; tasarım aynı. DOCSHIELD_* ve çalışan teknik tanımlayıcılar geriye uyumluluk için korunuyor; LICENSE telif satırı ve tarihsel kayıtlar yeniden yazılmıyor. Origin ve GitHub adı doğru. Cloud wordmark tutarsızlığı hâlâ BLOCKED; çalışan uygulama yeni bir onay olmadan güncellenmeyecek.

## Benchmark yöntemi

Önce bağımsız veri sabitlenecek, sonra yalnız geliştirme verisiyle deney yapılacak. Önceden var olan 20 holdout belge/manifest ve eski benchmark raporu korunacak. En az 100 yeni bağımsız belge, şablon aileleri geliştirme setinden ayrı olacak şekilde hash kilidiyle sürümlenecek. Nihai holdout yalnız seçilen pipeline dondurulduktan sonra bir kez eski/yeni karşılaştırmasına açılacak; hedefler tutmazsa sonuçlar değiştirilmeden raporlanacak.

Önceki V1.1 talimatlarının ayrı bir dosyası bu çalışma alanında bulunmadı; kullanıcının bu görevdeki açık hedefleri ve algoritma listesi uygulanır. Testler ve demo güvenlik kısıtlamaları gevşetilmeyecek. Ücretli servis veya gerçek kullanıcı belgesi kullanılmayacak.

## Faz 3 — Issue management

GitHub bağlayıcısının issue yazma isteği 403, gh oturumu geçersiz olduğundan mevcut yetkili GitHub tarayıcı oturumu kullanıldı. #11 ve #12 açıklamaları mevcut Public repo, bulunan canlı URL, eski canlı wordmark, gerçek yerel video ve onay kapılarıyla güncellendi; ikisi de OPEN. Benzer issue bulunmadıktan sonra [#13 — Improve OCR recall to 95–98% with independent validation](https://github.com/pellindemirell/veilnexa/issues/13) oluşturuldu; baseline, sabit bağımsız set, hedefler, ablation ve koordinat kabul kriterleri açıkça kaydedildi. Hiçbir issue kapatılmadı. Baseline regresyon: **93 passed in 40.28s**, gerçek OCR/Chromium dahil.

## Faz 5 ön koşulu — veri kilidi

Faz 4 optimizasyonundan önce `data/recall-v1` içinde 36 geliştirme / 108 bağımsız değerlendirme belgesi ve hash kilidi üretildi. Şablon aileleri ayrık; dokuz kalite grubu ve negatifler var. Üretici lock üzerine yazmayı reddediyor; tüm 144 görüntü hash'i ve aile ayrımı doğrulandı. Mevcut sample manifesti, 20 holdout belge ve benchmark raporu aynen korundu. Final değerlendirme henüz açılmadı. Protokol: data/recall-v1/PROTOCOL.md.

## Faz 4 — development deneyleri ve aday seçimi

İlk 12 profilin tüm sonuçları docs/benchmarks/development-ablation-initial.json/.md içinde. Development baseline: TP95/FP3/FN33, recall74,22%. Yön düzeltme86,72%; PSM11 ile96,09%; PSM6+11 ile96,88%. Deskew/büyütme, sparse PSM ve yerel eşikleme tamamlayıcı bulundu. CLAHE ve geniş karakter düzeltmesi seçilen zorunlu akışa alınmadı; geliştirme denemeleri API seçenekleri olarak deney modülünde kalır.

Üç geçiş + küçük kutu önceliği development128/0/0, coverage97,14% verdi. Ek2px koruma deneyi eşleşmeyi122/6/6'ya düşürdü, reddedildi. Son seçim: yön kontrollü PSM6, deskew/upscale PSM11, deskew/upscale yerel eşikleme PSM6; çok satırlı parçalar ve karşılaştırılabilir kutuların union füzyonu. Büyük kutu anlaşmazlığında eşikleme/deskew geometrisi öncelikli; ek koruma payı yok. Tüm geçişler ortak30sn deadline kullanır.

Seçilen development sonucu: **TP128/FP0/FN0; precision/recall/F1 %100; kapsama %99,28; P95 2,268 sn**. Bunlar yalnız ayarlama verisidir, final başarı iddiası değildir. Ara başarılı ve reddedilen deneyler de development-*.json dosyalarında korunmuştur. Uygulamanın yalnız analiz çağrısı aday pipeline'a bağlandı; UI/CSS/editör/girdi allowlist'i/PNG redaksiyon kodu ve MIT aynı. NumPy zaten sabitli2.5.5 sürümünde doğrudan bağımlılık olarak belirtildi; psutil7.2.2 yalnız ölçüm/geliştirme bağımlılığıdır.

## Faz 6 — yerel kalite kapısı

Bağımsız set açılmadan önce **125 test geçti, 60,78 sn; failure/error/skipped0**: mevcut93 korunarak32 yeni dönüşüm, füzyon, çok satır, veri kilidi, deadline ve gerçek OCR entegrasyonu eklendi. Üç Chromium E2E, tüm indirilen PNG pikselleri, metadata temizliği ve demo fail-closed testleri dahil. pip check başarılı. Kanıt: docs/benchmarks/qa-local.json ve yerel artifacts/launch-candidate-tests.xml.

Dev Container Python3.13 olarak eşitlendi; sabitlenmemiş ikinci Streamlit kurulumu, genel apt upgrade ve CORS/XSRF kapatma bayrakları kaldırıldı. Var olan kullanıcı commit'i tarihte korunuyor. Container'ın kendisi bu makinede çalıştırılmadı; Python3.13 Windows ve Linux CI ayrı doğrulanır. Cloud sürümüne dokunan değişiklik yapılmadı.

Kullanıcı mevcut main için reboot'u açıkça onayladı. Aynı Cloud uygulaması/URL yeniden başlatıldı; **Veilnexa wordmark artık doğru**. Loglarda `veilnexa/main/app.py`, tur+eng apt kurulumu, Python3.14.10 ve platformun PyArrow26.0.1→24.0.0 değişikliği doğrulandı. Recall branch'i Cloud'a bağlanmadı. Bu runtime farklılığı giderilmiş gibi gösterilmez; anonim işlevsel test ayrıca kaydedilecek.
