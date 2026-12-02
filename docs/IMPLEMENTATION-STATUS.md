# Veilnexa uygulama durumu

## Güncel durum | 2 Aralık 2026

- **BLOCKED, Completed değil.** P01–P10 tekrar uygulanmadı. Repo görünürlüğü Public ve MIT/commit geçmişi korunur.
- [PR #20](https://github.com/pellindemirell/veilnexa/pull/20): Windows kaynak/paketleme ve lisans kontrolleri, mevcut Cloud çiftinin CI doğrulaması, yeni teslim kanıtları. Paket kaynak commit'i `3e446a46c32d7c3c2e4a4740ee29fda5ecf0fe92`; uygulamanın dondurulmuş 26 girdisi aynı.
- Gerçek yerel `Veilnexa-Windows-x64.zip` **113.800.751 bayt**, SHA-256 `79736f209bbb7dafd32adab4953d492d980d34fb5ff88e25fc55ec2aeaf77644`. Lisans ve bütünlük kontrolü; geliştirici Windows'ta EXE/Edge ile PNG+JPEG OCR, kutular, onay, tam PNG pikselleri/metadata ve kapanış PASS. Temiz Windows ve varsayılan tarayıcı aktarımı **NOT RUN**.
- 11 paketleme kontrolü ve [Windows native CI](https://github.com/pellindemirell/veilnexa/actions/runs/46892744954) PASS. [İki Linux profilinde](https://github.com/pellindemirell/veilnexa/actions/runs/46892734397) **126'şar test PASS**; orijinal 93 test korunuyor.
- Mevcut [canlı demo](https://veilnexa.streamlit.app/) ve anonim işlevsel kabulü korunur. Python3.14.10/PyArrow24 profili CI'da doğrulandı; tam eşitlik, silip yeniden deploy gerektirdiği için **BLOCKED**, #11 açık.
- Paket runtime'ının 20 bilinen eski holdout belgesinde ayrı gözlem ölçümü: 70 TP/0 FP/2 FN, P95 3,252 sn. Bu koşudan sonra ayar yapılmadı. Tarihsel 108 belge/384-0-0 ve P95 2,920 sn ile eski 20 belge/59-2-13 raporları değiştirilmedi; 108 set yeniden çalıştırılmadı.
- Kullanıcı zorunlu koşullardan sonra otonom Release yetkisi verdi; yeni onay beklenmiyor. Temiz Windows kabulü ve açık koşullar nedeniyle tag/Release/indirme linki oluşturulmadı. #12/#16 açık; LinkedIn gönderisi yok.
- Merkezi portfolio-roadmap deposu başlangıçta boş bulundu. PROJECT-STATUS.md `012db14482d8a92f57014eebc3579c15df4054f9` commit’iyle gönderildi; Veilnexa BLOCKED, Completed değil. BillParse başlatılmadı; projects/02-billparse.md henüz yok.
- Ayrıntılar: [Nihai teslim raporu](FINAL-DELIVERY-REPORT.md), [lisanslar](WINDOWS-LICENSE-AUDIT.md), [Cloud kararı](CLOUD-RUNTIME-DECISION.md).

## Tarihsel faz notları

Aşağıdaki kayıtlar önceki tarihlerdeki durumu gösterir. Açık issue, yayın ve ortam bilgileri için yukarıdaki güncel bölümü kullanın.

Hedef: v0.1.0. Tarih: 1 Aralık 2026. Yerel branch: `main`.

**Güncel durum:** Public repo ve MIT korunur. Onaylı reboot sonrası mevcut main demosu Veilnexa markasıyla anonim işlevsel kontrolü geçti. Recall adayı ayrı branch'te; main merge, aday canlı güncelleme ve release/final lansman onay bekler. Cloud runtime farkı açıktır. Aşağıdaki P01–P12 tablosu ve önceki onay kayıtları tarihseldir; yeni görev kanıtları [LAUNCH-AUDIT.md](LAUNCH-AUDIT.md) içindedir.

2 Aralık 2026 ilk denetiminde mevcut Cloud uygulaması bulundu; o anda canlı wordmark eskiydi. Repository/QA/lansman hazırlığı ve bağımsız recall geliştirmesi `codex/recall-launch-readiness` branch'inde yürütülüyor. Sonraki doğrulanmış durum aşağıdadır.

Yeni görev güncellemesi: onaylı mevcut-main reboot sonrası canlı wordmark düzeldi. [Main demosu](https://veilnexa.streamlit.app/) iki temiz anonim Chromium oturumunda gerçek OCR, çiz/taşı/resize/sil, inceleme onayı, tam PNG piksel/metadata/indirme ve ziyaretçinin local modu açamaması testlerini geçti. Aday henüz canlı değil; Cloud3.14.10/PyArrow24 ile yerel/CI3.13 pinleri farklı. Bağımsız108 belgede dondurulmuş aday384/0/0, P/R/F1%100, kapsama%99,90, P95 2,920sn; mevcut20 belge ve59/2/13 baseline korunuyor.125-test tam turu geçti; ek freeze testiyle126 farklı kontrol var. Yeni Linux CI sonucu ayrıca doğrulanacak; P11/P12 tamamlandı sayılmadı.

Son kanıt: Linux CI [46751149057](https://github.com/pellindemirell/veilnexa/actions/runs/46751149057) **126 passed in24.89s**, tüm adımlar success; sonraki ac1a0aa [46751934863](https://github.com/pellindemirell/veilnexa/actions/runs/46751934863) success. [Draft PR #14](https://github.com/pellindemirell/veilnexa/pull/14) açıldı. #11/#12/#13 güncel ve OPEN; hiçbir issue kapatılmadı. Main85b2a97 korundu.43,92sn gerçek aday videosu, TR/EN taslaklar ve release açıklaması hazır. Nihai tablo, değiştirilen dosyalar, commit'ler ve onay kapıları: [FINAL-AUDIT.md](FINAL-AUDIT.md).

Durumlar: TODO, IN_PROGRESS, PASS, BLOCKED. PASS yalnız gerçekleşmiş kabul koşulları içindir. Uzak CI ile yerel sonuçlar ayrı izlenir. GitHub Issues mevcut olmadığında bu dosya yerel kayıt olarak kullanılır.

| Faz | Durum | Kanıt / komut | Test sayısı | Commit | Açık risk / sonraki adım |
|---|---|---|---|---|---|
| P01 Başlangıç | PASS | Private repo ve origin doğrulandı; push exit 0 | 0 | cc31279 | [Issue 1](https://github.com/pellindemirell/docshield/issues/1) tamamlandı |
| P02 Ortam/OCR | PASS | Python 3.13.14; pip install exit 0; gerçek OCR 44 token; tur+eng | Smoke 1 | 57a9526 | Tesseract 5.5.3.20260724, proje içi portable; Linux/Cloud ayrıca doğrulanacak |
| P03 Kapsam/gizlilik | PASS | Fail-closed backend ve AppTest; compileall exit 0 | 93 test içinde | 060d755 | [Issue 3](https://github.com/pellindemirell/docshield/issues/3) tamamlandı |
| P04 Sentetik veri | PASS | generate_samples.py exit 0: 40 belge, 5 public; manifest/geometri doğrulandı | 8 | b3aa681 | [Issue 4](https://github.com/pellindemirell/docshield/issues/4); Noto OFL-1.1; gerçek veri yok |
| P05 Görüntü doğrulama | PASS | Bozuk/limit/alpha/EXIF/animasyon/bomb/allowlist testleri | 93 test içinde | b8bbf06 | [Issue 5](https://github.com/pellindemirell/docshield/issues/5) tamamlandı |
| P06 OCR/eşleme | PASS | Gerçek Tesseract tur+eng, EXIF fixture ve geçici dosya temizliği testleri geçti | 2 gerçek OCR entegrasyonu + eşleme unit testleri | 949619d | [Issue 6](https://github.com/pellindemirell/docshield/issues/6) tamamlandı |
| P07 Dedektörler | PASS | Checksum, sınır/negatif/parçalı alan ve OCR IBAN belirsizliği testleri geçti | 93 test içinde | bc8d293 | [Issue 7](https://github.com/pellindemirell/docshield/issues/7); aidiyet doğrulanmaz |
| P08 UI/düzenleyici | PASS | Gerçek Chromium: çiz/sil/taşı/resize/sayısal düzenle; belge/revizyon, yeniden analiz, mobil zoom, yerel upload, OCR hatası | 3 E2E | e372d60 | [Issue 8](https://github.com/pellindemirell/docshield/issues/8) tamamlandı |
| P09 PNG redaksiyon | PASS | İndirilen PNG tüm pikseller karşılaştırıldı; metadata ve onay iptali doğrulandı | Unit + gerçek indirme E2E | 9a463e8 | [Issue 9](https://github.com/pellindemirell/docshield/issues/9) tamamlandı |
| P10 Test/ölçüm/CI | PASS | pytest: 93 passed, exit 0; pip check exit 0; Linux verify succeeded; evaluate.py exit 0 | 93 yerel; 20 holdout belge | 122ccfd | [Issue 10](https://github.com/pellindemirell/docshield/issues/10); [CI](https://github.com/pellindemirell/docshield/actions/runs/46689330020) başarılı |
| P11 Canlı demo | BLOCKED | Deploy onayı alındı; Cloud giriş ekranına ulaşıldı; canlı yayın yapılmadı | Yerel demo güvenliği E2E geçti | b2c4cf8 | [Issue 11](https://github.com/pellindemirell/docshield/issues/11) açık: kullanıcı Cloud girişi/şart kabulü, platform erişimi ve ikinci cihaz gerekli |
| P12 Sürüm/portföy | BLOCKED | MIT eklendi; README, 3 gerçek ekran görüntüsü, 1200×630 sosyal görsel hazır | Görseller incelendi | 87498d2; MIT 2fd3a44 | [Issue 12](https://github.com/pellindemirell/docshield/issues/12) açık: tag/release onayı ve gerçek ekran kaydı henüz yok |

P02 kaydı: [Issue 2](https://github.com/pellindemirell/docshield/issues/2) tamamlandı. GitHub eklentisi yeni repoda 404 verdiği için 12 faz kaydı yetkili tarayıcı oturumunda oluşturuldu; yinelenen issue yok.

## Son doğrulama ve ölçümler

- Kaynak sürümü: `87498d27653cd25ee16b86307cf449e5b1f84e17`; sonraki rapor commit'leri yalnız belgeleri günceller.
- `python -m pytest -q --tb=short --basetemp artifacts/validated-tests`: **93 passed in 43.89s**, exit **0**. Bu komut gerçek tur+eng Tesseract ve Chromium'u çalıştırdı; OCR yerine sahte sonuç konmadı. Mock timeout testi ayrı bir hata-akışı testidir.
- `python -m pip check`: No broken requirements found, exit **0**. `node --check src/ui/editor_assets/editor.js` ve `compileall`: exit **0**.
- Linux GitHub Actions: [run 46689330020](https://github.com/pellindemirell/docshield/actions/runs/46689330020), commit `87498d2`, verify **succeeded**, 2m 22s. Apt OCR kurulumu, pip kurulumu, unit/integration/Chromium ve holdout adımları başarılı; hiçbir zorunlu adım continue-on-error değil.
- `python scripts/evaluate.py`: exit **0**, 20 holdout belge, 59 TP / 2 FP / 13 FN; precision **%96,72**, recall **%81,94**, F1 **%88,72**. Hassas piksel kapsaması **%83,89**; fazla kapatılan alan oranı **%24,77**. OCR hatası 0. p50 **0,427 sn**, p95 **0,503 sn**. Detaylar EVALUATION.md / evaluation.json.
- Bilinen yanlış negatifler: EXIF'siz 90° dönük grupta 8, çok satırlı e-posta grubunda 2, bulanık grupta 2, düşük çözünürlükte 1. Bunlar küçük sentetik set sonuçlarıdır; insan incelemesi zorunlu.
- `python scripts/create_social_preview.py`: exit **0**; gerçek uygulama ekranıyla 1200×630 görsel üretildi ve görsel olarak incelendi. Video üretilmedi; çekim adımları RELEASE.md içinde.

## Geliştirme sırasında düzeltilen hatalar

İlk unit turunda yabancı ülke kodundan yerel telefon kuyruğu yakalanması düzeltildi. Gerçek tarayıcı testleriyle bileşen durum/trigger ayrımı, kayıt sonrası kontrol durumları, ekran koordinatı yuvarlaması, aynı adlı örnek seçimi ve analiz düğmesinin yenilenmesi düzeltildi. Başarısız turlar PASS sayılmadı; yukarıdaki son grup tamamı yeşildir.

## Yayın durumu ve sonraki adım

Repo **Private** ve `main` branch'inde. Kullanıcı 1 Aralık 2026'da MIT lisansını ve yalnız sentetik demo deploy'unu açıkça onayladı. LICENSE eklendi. Public repo ve v0.1.0 tag/GitHub release onayı verilmedi; bunlar oluşturulmadı. Platform hesabı/yetkisi, canlı HTTPS ve ikinci cihaz doğrulaması olmadan P11 PASS yapılmayacak. P11'in onay engeli kalktı; platform adımları sürüyor. P12'de lisans engeli kalktı; gerçek kayıt ve release hâlâ bekliyor.

Streamlit Cloud'da `https://share.streamlit.io/` giriş ekranı görüldü. “Continue to sign-in” yanında kullanım şartlarının kabul edildiği bildiriliyor. Hesap girişi ve bu şart kabulü kullanıcıya bırakıldı; butona basılmadı ve yeni GitHub OAuth yetkisi verilmedi. Kullanıcı giriş yapıp kontrolü geri verdiğinde repo/branch/app.py ile deploy sürdürülecek. Bu bir uygulama/test hatası değil, harici hesap adımıdır. Cloud ortamında sistem paketlerinin kurulumu henüz doğrulanmış değildir; Linux CI kurulumu doğrulanmıştır.

P01–P10 GitHub issue'ları tamamlandı olarak kapatıldı; P11–P12 açık bırakıldı. Kullanıcının çalışma klasörüne eklediği `01-docshield.md` ve `DOCSHIELD-CODEX-MASTER.md` dosyaları değiştirilmedi veya izinsiz commit edilmedi.

## Ortam

- Çalışma dizini başlangıçta boştu; kullanıcı dosyası değiştirilmedi.
- `python --version`: Python 3.13.14 (exit 0). Windows `py` launcher kurulum bulamıyor; komutlarda `python` kullanılacak.
- `gh auth status`: geçersiz CLI oturumu (exit 1); parola veya token okunmadı.
- Bağlı GitHub hesabı: `pellindemirell`. GitHub repo görünürlüğü: kullanıcı Private seçti.
- İlk pip denemesi sandbox DNS erişiminde başarısız (exit 1); proje sanal ortamına ağ erişimi ile yeniden kurulum başlatıldı.
- `git push -u origin main` exit 0; Git credential manager mevcut erişimi kullandı. Yeni parola/token alınmadı.
- Tesseract conda-forge Windows paketi bulunamadı. Resmî Windows dağıtımı ve 7-Zip MSI dosya çıkarımıyla yalnız `.tools` altında portable ortam hazırlandı; sistem kurulumu yapılmadı. `TESSDATA_PREFIX` göreli ASCII yolu, Türkçe çalışma dizininde native dosya yolu hatasını önler.
- Streamlit AppTest sandbox içinde bekledi; yükseltilmiş yerel çalıştırmada exit 0, exception yok. Önizleme sadece loopback üzerinde.

## Veilnexa marka değişikliği — 1–2 Aralık 2026

- Başlangıç commit'i `864608acf34cec7c7fc3185c8a574fb4def935f1`; izlenen dosyalarda başlangıç diff'i boştu. Kullanıcıya ait iki izlenmeyen Markdown dosyası değiştirilmedi ve commit kapsamına alınmadı. P01–P10 yeniden uygulanmadı.
- Mevcut repo silinmeden `docshield` → `veilnexa` olarak yeniden adlandırıldı. GitHub repo kimliği **1479507942** aynı; önceki 15 commit ve 12 issue korundu. Yeni adres ve origin: `https://github.com/pellindemirell/veilnexa.git`.
- Repo görünürlüğü işlem öncesinde **Public** idi. Kullanıcı bunu öğrendikten sonra görünürlüğe dokunulmamasını ve yayının bekletilmesini istedi. Görünürlük değiştirilmedi; Cloud deploy'u, tag veya release oluşturulmadı. Kullanıcı Cloud girişini tamamladığını bildirmiş olsa da canlı HTTPS, canlı tur+eng OCR, canlı demo yükleme engeli ve canlı PNG indirme doğrulanmış değildir. P11 tamamlanmış sayılmaz.
- Başlık, marka metni, tarayıcı başlığı, ürün açıklaması ve indirilen PNG adı Veilnexa olarak güncellendi. Slogan **Privacy Beyond the Surface**, açıklama **Intelligent Sensitive Data Redaction Studio**. Teknik `DOCSHIELD_*` ortam değişkenleri, çalışan modül/fonksiyon/bileşen tanımlayıcıları korundu.
- Altı değişen Python dosyasının AST karşılaştırması yalnız metin sabitlerinin değiştiğini doğruladı. UI CSS'i ve logo SVG simgesi aynı; favicon aynı. Backend/OCR/dedektör/redaksiyon/editör kodu, bağımlılık ve Cloud ayarları, MIT LICENSE, veri manifesti ve sabit değerlendirme raporları dahil 30 korunan dosya başlangıç SHA-256 değerleriyle aynı.
- 40 sentetik görsel yalnız başlık marka metni için yeniden üretildi; anotasyonlar ve manifest değişmedi. Mevcut üç gerçek uygulama ekran görüntüsü ile aynı şablondaki 1200×630 sosyal görsel yeni marka metniyle yenilendi. Testlerde yalnız indirme dosya adı beklentisi güncellendi; test silinmedi veya devre dışı bırakılmadı.
- `python -m pytest -q --tb=short --junitxml=artifacts/branding-tests.xml --basetemp artifacts/branding-pytest`: **93 passed in 49.62s**, exit **0**. Gerçek tur+eng OCR, hassas veri tespiti, kutu düzenleme, demo allowlist/yükleme engeli ve indirilen PNG pikselleri/metadata testleri dahil. `pip check`: exit **0**, bozuk bağımlılık yok. Python **3.13.14**; requirements/constraints/packages dosyaları değiştirilmedi.
- Uygulama `127.0.0.1:8501` üzerinde başlatıldı; gerçek tarayıcıda Veilnexa, slogan, açıklama ve sentetik demo ekranı görsel olarak doğrulandı. Cloud ortamı için başarı iddiası yok.
- İzlenen 105 dosyanın okunabilir metinlerinde ve önceki 15 commit'in metin farklarında özel anahtar/servis tokenı kalıpları ve gizli dosya adları tarandı; eşleşme **0**. Bu sınırlı tarama genel güvenlik garantisi değildir. Ayrıntılı yerel rapor: `artifacts/branding-security-review.json`.
- P12 yerel materyalleri hazırlandı: gerçek uygulamadan **43,8 sn** H.264 video `artifacts/veilnexa-demo.mp4`, Türkçe altyazı `artifacts/veilnexa-demo.tr.srt`, yenilenmiş ekranlar/sosyal görsel ve RELEASE.md içinde LinkedIn taslağı. Video yalnız sentetik belge kullanır, yerel tutulur; hiçbir platformda yayımlanmadı. Release ve canlı demo beklediği için P12 tamamlanmış sayılmaz.
- Marka commit'inden sonra [GitHub Actions](https://github.com/pellindemirell/veilnexa/actions/workflows/ci.yml) ayrıca kontrol edilir; önceki yeşil CI sonucu yeni commit için kanıt sayılmaz. Commit sonrası doğrulanmış sonuç teslim raporunda verilir.
- Tarihsel DocShield geliştirme kayıtları, eski commit/issue bağlantıları, MIT telif satırı ve sabit performans sonuçları korunmuştur. Uzak depoda eski adla görülen geçmiş referanslar marka değişikliği için yeniden yazılmadı.
- Push öncesinde uzak depoya kullanıcı tarafından `7277a740db21cebb0fa8d757f6db18c34137d671` (`Added Dev Container Folder`) eklendiği görüldü. Bu commit ve `.devcontainer/devcontainer.json` aynen korundu; tek marka commit'i onun üzerine yerleştirildi. Yeni dosyada gizli anahtar görülmedi; ancak Python 3.11 imajı, sabitlenmemiş ek Streamlit kurulumu ve CORS/XSRF korumalarını kapatan Codespaces başlatma seçenekleri içeriyor. Bu yapılandırma marka değişikliğinin parçası değildir, Python 3.13 doğrulamasına dahil değildir ve Cloud yayın yapılandırması olarak doğrulanmamıştır. Marka kapsamında değiştirilmedi; yayın yeniden ele alındığında ayrıca incelenmelidir.
