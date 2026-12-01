# Veilnexa lansman hazırlığı — 2 Aralık 2026

**Onay sonrası güncel durum:** PR #14, d82d652 ile main’e merge edildi; mevcut Cloud yeni akışı yükledi ve anonim kabul tekrar geçti. Recall #13 tamamlanıp kapatıldı; #11 ortam farkı, #12 ayrı release/final lansman için açık. Aşağıdaki önceki kayıtlar kendi zamanlarına aittir. Güncel tablo: [POST-MERGE-VERIFICATION.md](POST-MERGE-VERIFICATION.md).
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

## Faz 5 — tek seferlik bağımsız benchmark

Kaynak/dependency26 dosya hash'i ve aday seçimi b53db50 commit'iyle sabitlendikten sonra108 evaluation belge açıldı. Final testten sonra algoritma veya parametre değiştirilmedi. Eski ve yeni pipeline aynı koşullarda, sırayı belge bazında değiştirerek ölçüldü. Dosyalar: docs/benchmarks/independent-recall-v1.json/.md; veri açılış kaydı: data/recall-v1/evaluation-opened.json.

| Ölçüm | Aynı108 belgede baseline | Dondurulmuş aday |
|---|---:|---:|
| TP / FP / FN | 302 / 4 / 82 | 384 / 0 / 0 |
| Precision | %98,69 | %100 |
| Recall | %78,65 | %100 |
| F1 | %87,54 | %100 |
| Hassas piksel kapsaması | %76,08 | %99,90 |
| Fazla sansür / kapatılan alan | %18,59 | %21,04 |
| P50 analiz | 0,387 sn | 1,415 sn |
| P95 analiz | 0,572 sn | 2,920 sn |
| Örneklenmiş süreç ağacı RSS | 158,4 MiB | 173,3 MiB |
| OCR hatası | 0 | 0 |

Minimum ve ideal recall, precision/F1, kapsama ve referans P95 hedefleri bu tek sentetik karşılaştırmada sağlandı. P95 sınırına yalnız yaklaşık80ms pay vardır; genel cihaz/Cloud hız garantisi değildir. Fazla sansür ve gecikme arttı. Tek font/sınırlı şablon çeşitliliği, programatik sentetik veri ve IoU0.5 ölçütü gerçek belge genellemesini kanıtlamaz; insan incelemesi zorunlu. Tür/kalite bazında tüm sonuçlar ve örneklenmiş bellek yöntemi rapordadır. Orijinal20 belge ile tarihsel59/2/13 sonucu değiştirilmedi.

Freeze bütünlüğü için ek test sonradan eklendi: iki veri/hash testi0,88sn içinde geçti (biri125-test turunda zaten vardı). Böylece126 farklı otomatik kontrol vardır; bütün126'nın Linux çalışması ayrıca izlenir. Ölçümden sonra kaynak değişikliği benchmark'ı sessizce geçersiz kılamaz.

## Faz 8 — mevcut Streamlit main doğrulaması

Onaylanan işlem yalnız aynı uygulamanın reboot'u oldu; URL/repo/branch değiştirilmedi ve uygulama silinmedi. [https://veilnexa.streamlit.app/](https://veilnexa.streamlit.app/) iki boş cookie/storage ile açılan ayrı Chromium context'inde HTTPS sertifika kontrolü açıkken doğrulandı. Veilnexa başlık/wordmark/açıklaması, sentetik örnek, gerçek OCR4 aday (tur+eng runtime ön kontrolü), çiz/taşı/resize/sil, onay kapısı, PNG adı/indirme, RGB ve boş metadata geçti. İndirilen görüntünün tüm pikselleri kaynak + seçili4 siyah kutuyla karşılaştırıldı. İkinci anonim oturumda `?DOCSHIELD_MODE=local` dosya yüklemeyi etkinleştiremedi; demo kaldı. İkinci fiziksel cihaz kullanılmadı; bağımsız oturum koşulu sağlandı.

Tekrarlanabilir açık canlı smoke script'i scripts/verify_live_demo.py; kanıt docs/benchmarks/live-main-qa.json, yerel gerçek ekran/PNG artifacts/live-qa altında. Mevcut main'in işlevsel canlı kontrolü PASS, **tam sürüm/ortam senkronizasyonu BLOCKED**: recall branch'i henüz merge/deploy onayına gitmedi, Cloud Python3.14.10/PyArrow24 kullanıyor; yerel/CI3.13 ve constraints PyArrow26.0.1. Platform değişikliği logda açıkça gözlendi. [Resmî Streamlit yönergesi](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/upgrade-python) Python sürüm değişiminin silip yeniden deploy gerektirdiğini söylüyor. Kullanıcı mevcut uygulamayı silmeyi yasakladığından bu yapılmadı. Ortam uyumu için sonraki karar mevcut canlıyı koruyarak3.14'ü ayrıca tam doğrulamak veya ayrı açık bir kapsam kararıdır; bu aşamada başarı olarak işaretlenmez.

## Faz 9 — portföy materyalleri

Yeni adayın gerçek yerel uygulamasından43,92sn H.264/1440×1000 video üretildi; ses yok, Türkçe altyazı ayrı ve görüntüye işlenmiş. Sentetik belge/OCR/kutu çiz-taşı-resize-sil/onay/önce-sonra/PNG indirme gerçek etkileşimdir. Video yalnız doğrulanmış108-belge sayılarını gösterir ve mevcut-main demo ile yeni adayın canlıya alınmadığını ayırır. İlk ve sansürlü çıktı kareleri görsel olarak kontrol edildi. Kaynaklar assets/promo/veilnexa-demo.mp4/.tr.srt; üç gerçek aday ekranı ve aynı1200×630 sosyal şablon yenilendi. UI/CSS/logo tasarımı aynı.

Release açıklaması docs/RELEASE-NOTES-v0.1.0.md ve Türkçe/İngilizce paylaşım taslakları docs/MARKETING.md incelemeye hazırdır. Hiçbir LinkedIn gönderisi, tag veya GitHub Release yayımlanmadı. Yerel portable FFmpeg yalnız üretim aracı; uygulama bağımlılıkları değiştirilmedi (doğrudan mevcut NumPy pininin belirtilmesi ve benchmark psutil dışında).

## Faz 10 — final denetim

Linux CI46751149057: **126 passed in24.89s**, apt tur+eng, pip check, compile, tüm testler ve eski holdout success. Sonraki ac1a0aa CI46751934863 de success. [Draft PR #14](https://github.com/pellindemirell/veilnexa/pull/14) incelemeye açıldı; main ve canlıda algoritma değiştirilmedi. Issue #11/#12/#13 gerçek kanıtlarla güncellendi, hepsi OPEN tutuldu. 279 izlenen dosya/89 okunabilir metin ve tüm geçmişin credential kalıp taramasında eşleşme0;72 korunan orijinal dosya Git blob'u aynı. İki kullanıcı Markdown dosyası izlenmeden korunur. Tam sonuç tablosu,191 dosyalık envanter, commit'ler ve kalan onay/ortam engelleri [FINAL-AUDIT.md](FINAL-AUDIT.md) içinde. Bu rapor commit'inin CI sonucu teslimde ayrıca kontrol edilir.
