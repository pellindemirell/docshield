# Veilnexa — final audit / 2 Aralık 2026

**Onay sonrası güncel durum:** PR #14, d82d652 ile main’e merge edildi; mevcut Cloud yeni akışı yükledi ve anonim kabul tekrar geçti. Recall #13 tamamlanıp kapatıldı; #11 ortam farkı, #12 ayrı release/final lansman için açık. Aşağıdaki önceki kayıtlar kendi zamanlarına aittir. Güncel tablo: [POST-MERGE-VERIFICATION.md](POST-MERGE-VERIFICATION.md).
İnceleme: [Draft PR #14](https://github.com/pellindemirell/veilnexa/pull/14). Branch: `codex/recall-launch-readiness`. Main `85b2a97` olarak korundu; force push/hard reset/silme/merge yapılmadı. Public repo ve MIT değişmedi. İki izlenmeyen kullanıcı Markdown dosyası korunuyor, commit edilmedi.

| Kontrol | Durum | Kanıt |
|---|---|---|
| Marka değişikliği | PASS | Kaynak + onaylı reboot sonrası canlı Veilnexa; slogan/açıklama aynı |
| GitHub senkronizasyonu | PASS | Yerel geliştirme branch'i origin ile eşit; PR #14; main ayrı korundu |
| Public repository | PASS | pellindemirell/veilnexa, ID1479507942 |
| MIT lisansı | PASS | LICENSE Git blob'u başlangıçla aynı |
| Recall optimizasyonu | PASS | Kilitli108 sette P/R/F1%100, kapsama%99,90, P952,920sn |
| Bağımsız benchmark | PASS | 36 development/108 evaluation, aile/hash kilidi b978613; aday freeze b53db50; tek final açılışı |
| Otomatik testler | PASS | Mevcut93 değişmedi;125 yerel tam tur +ek freeze testi; Linux126 geçti/0 başarısız |
| Linux CI | PASS | [46751149057](https://github.com/pellindemirell/veilnexa/actions/runs/46751149057):126 passed24,89sn; [46751934863](https://github.com/pellindemirell/veilnexa/actions/runs/46751934863):ac1a0aa success |
| Issue #11 | OPEN | Mevcut main anonim kabul geçti; aday/ortam eşitlemesi açık |
| Issue #12 | OPEN | Materyaller hazır, final yayın/release onayı açık |
| Recall issue #13 | OPEN | Bağımsız hedefler sağlandı, PR inceleme/onaylı entegrasyon açık |
| Streamlit canlı demo | PASS | [Mevcut main](https://veilnexa.streamlit.app/), iki anonim context, gerçek OCR/edit/onay/PNG |
| Tam yerel/GitHub/canlı sürüm eşitliği | BLOCKED | Aday merge/deploy onayı yok; Cloud3.14.10/PyArrow24 ile yerel/CI3.13 pin26.0.1 farklı |
| Güncel README | PASS | Gerçek metrikler, karşılaştırma, kurulum, sınırlar ve mevcut-main demo ayrımı |
| Tanıtım videosu | PASS | assets/promo/veilnexa-demo.mp4, gerçek aday,43,92sn,H.264,1440×1000 |
| GitHub Release | READY | docs/RELEASE-NOTES-v0.1.0.md taslak; tag/release oluşturulmadı |
| LinkedIn lansman materyalleri | READY | docs/MARKETING.md TR/EN; paylaşılmadı |

## Aynı bağımsız108 belgede eski/yeni

| Ölçüm | Önceki pipeline | Dondurulmuş aday |
|---|---:|---:|
| TP/FP/FN |302/4/82 |384/0/0 |
| Precision |98,69% |100% |
| Recall |78,65% |100% |
| F1 |87,54% |100% |
| Hassas piksel kapsaması |76,08% |99,90% |
| Fazla sansür oranı |18,59% |21,04% |
| P50/P95 |0,387/0,572sn |1,415/2,920sn |
| Örneklenmiş tepe süreç ağacı RSS |158,4MiB |173,3MiB |

Tam tür/kalite/negatif dökümü: [rapor](benchmarks/independent-recall-v1.md) / [JSON](benchmarks/independent-recall-v1.json). CPU i7-13700H,31,7GiB RAM, Windows/Python3.13.14, OMP_THREAD_LIMIT=1. Bellek10ms örneklenmiş Python+Tesseract RSS; anlık tepeyi kaçırabilir. Final108 verisine bakılarak algoritma tekrar ayarlanmadı. Tek font/programatik şablon aileleri gerçek belge genellemesini kanıtlamaz. P95 hedef payı yaklaşık80ms; fazla sansür ve gecikme arttı.

Orijinal20 belgede tarihsel59/2/13, precision96,72/recall81,94/F188,72/kapsama83,89% ve427/503ms raporu korunur; farklı setler birbiriyle doğrudan algoritma farkı gibi kıyaslanmaz. docs/evaluation.json ve data/sample dosyaları aynıdır.

## Test, güvenlik ve canlı kanıtlar

- Yerel mevcut93 baseline40,28sn; aday125 tam test60,78sn, failure/error/skipped0; ek iki veri/hash testi geçti (biri tam turda zaten vardı). Linux126 passed24,89sn; OCR/Chromium/PNG piksel/metadata/demo sınırı ve original holdout adımları success. Nihai yalnız-belge commit'inin CI sonucu teslim mesajında ayrıca verilir.
- Yeni32 algoritma/veri testi ve1 source-freeze testi eklendi. Eski testler değişmedi/silinmedi/devre dışı bırakılmadı. 26 kaynak/dependency hash'i benchmark'a bağlıdır.
- Onaylı mevcut-main reboot dışında canlı işlem yapılmadı. İki boş-cookie/storage Chromium context'i HTTPS sertifika doğrulaması açıkken gerçek OCR, draw/move/resize/delete, onay kapısı, PNG adı/indirme, RGB/boş metadata ve tüm çıktı piksellerini doğruladı. Ziyaretçi query'si local upload'u açamadı. İkinci fiziksel cihaz iddiası yok. Kanıt: [live-main-qa.json](benchmarks/live-main-qa.json).
- 279 izlenen dosya envanteri,89 okunabilir UTF-8 dosya ve tüm branch geçmişinin metin farklarında credential kalıpları:0 eşleşme; gizli dosya adı0. [Sınırlı tarama raporu](benchmarks/security-audit.json). Bu kapsamlı güvenlik garantisi değildir. Son rapor dosyaları yalnız bu sayıları içerir.
- 72 korunan orijinal dosya blob'u doğrulandı: tüm eski testler, MIT, UI/CSS/logo/editör, girdi güvenlik sınırı, redaksiyon, OCR/dedektör baseline'ı, orijinal veri ve değerlendirme JSON'u dahil. Çalışma mantığı değişimi yalnız istenen recall analizindedir. NumPy mevcut2.5.5 pininde doğrudan belirtildi; psutil7.2.2 yalnız ölçüm bağımlılığıdır.
- Dev Container3.13/sabitli kurulum/varsayılan CORS-XSRF olarak düzeltildi; container'ın kendisi ayrıca çalıştırılmadı. Gerçek uygulama tasarımı değiştirilmedi. Video ve sosyal görsel gerçek aday ekranlarını kullanır; final metriklerin sentetik sınırları ve adayın henüz canlı olmadığı yazılıdır.

## Kalan onaylar ve engeller

1. PR #14 main'e birleştirilmeden ve Cloud'un main takibi nedeniyle aday otomatik canlıya güncellenmeden önce açık kullanıcı onayı gerekiyor. Mevcut-main reboot onayı bunu kapsamaz.
2. Cloud loglarında Python3.14.10 ve platform PyArrow26.0.1→24.0.0 müdahalesi doğrulandı. [Resmî yönerge](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/upgrade-python), Python değiştirmek için silip yeniden deploy gerektiğini söylüyor. Kullanıcı silmeyi yasakladığı için yapılmadı. Mevcut canlıyı koruyarak3.14 uyumunu tam doğrulama/ortam farkı için açık karar gerekli; tam eşitlik PASS değildir.
3. Yeni aday canlıya alınırsa canlı kabul tekrar yapılmalı. GitHub v0.1.0 tag/release ve LinkedIn/final lansman ayrı onay bekler. Release bağlantısı henüz yok; uydurulmadı.
4. Bağlayıcı issue/PR yazmada403 verdi, gh oturumu geçersizdi; görevde yetkilendirilen mevcut GitHub tarayıcı oturumuyla #11/#12/#13 güncellendi ve draft #14 açıldı. Erişim kontrolleri aşılmadı. #1–#10 kapalı korundu; hiçbir issue kapatılmadı, recall yinelenmedi.

## Faz commit'leri

| Commit | Açıklama |
|---|---|
| `3f58299` | docs(audit): record repository and existing deployment state |
| `ee18a8a` | docs(branding): verify Veilnexa source and flag stale live wordmark |
| `0099189` | docs(issues): reconcile launch gates and track independent recall work |
| `b978613` | test(benchmark): freeze family-disjoint recall datasets before optimization |
| `15eff97` | feat(ocr): evaluate orientation preprocessing and multiline recall candidates |
| `a65e528` | feat(ocr): select measured three-pass recall pipeline with coordinate fusion |
| `2be2a0c` | test(qa): validate recall geometry and preserve secure demo boundaries |
| `b53db50` | test(benchmark): freeze tested candidate before independent evaluation |
| `beb5859` | test(benchmark): record one-shot independent recall and latency comparison |
| `5a0aca3` | docs(product): synchronize architecture privacy and verified benchmark claims |
| `378fa6e` | docs(deploy): verify anonymous main demo and document runtime drift |
| `ac1a0aa` | docs(launch): prepare actual product video and bilingual portfolio materials |
| Bu raporu içeren son HEAD | docs(audit): record final launch readiness and approval gates |

## Değiştirilen dosyalar

Toplam 191 dosya; aşağıdaki envanter final rapor/güvenlik dosyalarını da içerir.

| Dosya | Gerekçe |
|---|---|
| `.devcontainer/devcontainer.json` | Doğrulanmış Python3.13 hedefi, sabitli kurulum ve varsayılan güvenlik korumaları. |
| `.gitattributes` | Kilitli JSON hash’lerinin platformlar arasında LF ile korunması. |
| `README.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `app.py` | Yalnız analiz çağrısını aday pipeline’a bağlama; UI aynı. |
| `assets/promo/veilnexa-demo.mp4` | Gerçek aday ekranı, aynı sosyal şablon veya gerçek tanıtım videosu/altyazı. |
| `assets/promo/veilnexa-demo.tr.srt` | Gerçek aday ekranı, aynı sosyal şablon veya gerçek tanıtım videosu/altyazı. |
| `assets/screenshots/01-sample-selection.png` | Gerçek aday ekranı, aynı sosyal şablon veya gerçek tanıtım videosu/altyazı. |
| `assets/screenshots/02-review-editor.png` | Gerçek aday ekranı, aynı sosyal şablon veya gerçek tanıtım videosu/altyazı. |
| `assets/screenshots/03-before-after.png` | Gerçek aday ekranı, aynı sosyal şablon veya gerçek tanıtım videosu/altyazı. |
| `assets/social-preview.png` | Gerçek aday ekranı, aynı sosyal şablon veya gerçek tanıtım videosu/altyazı. |
| `data/recall-v1/PROTOCOL.md` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/candidate-freeze.json` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-000.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-001.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-002.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-003.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-004.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-005.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-006.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-007.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-008.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-009.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-010.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-011.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-012.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-013.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-014.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-015.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-016.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-017.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-018.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-019.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-020.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-021.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-022.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-023.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-024.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-025.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-026.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-027.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-028.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-029.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-030.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-031.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-032.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-033.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-034.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/development/development-035.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation-opened.json` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-000.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-001.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-002.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-003.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-004.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-005.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-006.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-007.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-008.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-009.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-010.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-011.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-012.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-013.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-014.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-015.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-016.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-017.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-018.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-019.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-020.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-021.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-022.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-023.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-024.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-025.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-026.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-027.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-028.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-029.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-030.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-031.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-032.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-033.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-034.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-035.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-036.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-037.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-038.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-039.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-040.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-041.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-042.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-043.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-044.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-045.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-046.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-047.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-048.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-049.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-050.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-051.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-052.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-053.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-054.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-055.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-056.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-057.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-058.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-059.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-060.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-061.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-062.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-063.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-064.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-065.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-066.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-067.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-068.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-069.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-070.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-071.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-072.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-073.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-074.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-075.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-076.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-077.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-078.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-079.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-080.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-081.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-082.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-083.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-084.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-085.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-086.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-087.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-088.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-089.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-090.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-091.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-092.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-093.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-094.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-095.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-096.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-097.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-098.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-099.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-100.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-101.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-102.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-103.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-104.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-105.jpg` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-106.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/evaluation/evaluation-107.png` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/lock.json` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `data/recall-v1/manifest.json` | Ön kayıtlı sentetik development/evaluation verisi, anotasyon, hash/protokol veya aday/açılış kilidi. |
| `docs/ARCHITECTURE.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/DATA.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/EVALUATION.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/FINAL-AUDIT.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/IMPLEMENTATION-STATUS.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/LAUNCH-AUDIT.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/MARKETING.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/PRIVACY.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/RELEASE-NOTES-v0.1.0.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/RELEASE.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/THIRD-PARTY.md` | Güncel ürün/teknik/lansman dokümantasyonu, gerçek kanıtlar ve açık onay kapıları. |
| `docs/benchmarks/development-ablation-initial.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/development-ablation-initial.md` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/development-chosen.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/development-chosen.md` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/development-combination-v1.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/development-rejected-padding.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/independent-recall-v1.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/independent-recall-v1.md` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/live-main-qa.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/qa-local.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `docs/benchmarks/security-audit.json` | Gerçek deney/benchmark/QA/güvenlik kanıtı; başarısız development denemeleri de korunur. |
| `requirements-dev.txt` | Mevcut NumPy pininin doğrudan bildirimi veya yalnız benchmark psutil bağımlılığı. |
| `requirements.txt` | Mevcut NumPy pininin doğrudan bildirimi veya yalnız benchmark psutil bağımlılığı. |
| `scripts/benchmark_recall.py` | Tekrarlanabilir sentetik üretim, gerçek OCR ölçüm/rapor veya anonim canlı kabul aracı. |
| `scripts/generate_recall_benchmark.py` | Tekrarlanabilir sentetik üretim, gerçek OCR ölçüm/rapor veya anonim canlı kabul aracı. |
| `scripts/render_recall_report.py` | Tekrarlanabilir sentetik üretim, gerçek OCR ölçüm/rapor veya anonim canlı kabul aracı. |
| `scripts/verify_live_demo.py` | Tekrarlanabilir sentetik üretim, gerçek OCR ölçüm/rapor veya anonim canlı kabul aracı. |
| `src/high_recall.py` | İstenen bağımsız recall pipeline ve dönüşüm/çok satır/füzyon geliştirmesi. |
| `tests/integration/test_high_recall.py` | Yeni algoritma/koordinat/dataset/source-freeze kontrolleri; mevcut testlere dokunulmadı. |
| `tests/unit/test_high_recall.py` | Yeni algoritma/koordinat/dataset/source-freeze kontrolleri; mevcut testlere dokunulmadı. |
| `tests/unit/test_recall_dataset.py` | Yeni algoritma/koordinat/dataset/source-freeze kontrolleri; mevcut testlere dokunulmadı. |
