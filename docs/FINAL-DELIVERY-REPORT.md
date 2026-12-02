# Veilnexa — teslim ve kalan kabul koşulları

**2 Aralık 2026 · Genel durum: BLOCKED, Completed değil.** Windows adayı üretildi, lisans/bütünlük denetimi ve geliştirici makinesinde gerçek EXE akışı geçti. Temiz Windows kabulü ve tam Cloud ortam eşitliği tamamlanmadı; Release yayımlanmadı. Kullanıcının zorunlu koşullardan sonra otonom yayın yetkisi var; yeniden onay beklenmiyor.

## Windows paketi

- Dosya: `dist/windows-x64-candidate/Veilnexa-Windows-x64.zip` — **113.800.751 bayt**. Yanında `.zip.sha256` dosyası bulunur. Bu yerel adaydır; halka açık indirme bağlantısı değildir.
- SHA-256: `79736f209bbb7dafd32adab4953d492d980d34fb5ff88e25fc55ec2aeaf77644`.
- Paket kaynak commit'i: [`3e446a46c32d7c3c2e4a4740ee29fda5ecf0fe92`](https://github.com/pellindemirell/veilnexa/commit/3e446a46c32d7c3c2e4a4740ee29fda5ecf0fe92). Temiz commit edilmiş worktree; CPython 3.13.14 x64, PyInstaller 6.16.0, statik Tesseract 5.5.5, Leptonica 1.87.0, libpng 1.6.59 ve zlib 1.4. Girdi ve kaynak hash'leri paket içindeki BUILD/vendor kayıtlarında.
- EXE SHA-256: `89ada34c8b3edf728148d88f5e3a560b8958bcfdcd0be6aa01a29455cec9b8ae`. Authenticode durumu **NotSigned**; güvenlik korumaları değiştirilmedi.
- [Paket bütünlüğü](benchmarks/windows-package-integrity.json): ZIP CRC, 35 runtime dağıtımının bildirim hash'leri, 6 ek Python native bildirimi, OCR/model hash'leri, EPL kaynak erişimi ve yalnız beş public kurgu örneği PASS. Paketli 21 dondurulmuş kaynak dosyası orijinal hash'lerle aynı. Gizli dosya adları yok; uygulama metninde sınırlı credential kalıbı taraması eşleşme bulmadı. Bu kontroller kapsamlı güvenlik garantisi değildir.
- [Lisans incelemesi](WINDOWS-LICENSE-AUDIT.md), [gerçek wheel envanteri](benchmarks/windows-runtime-license-inventory.json), [157 native PE dosyasının importları](benchmarks/windows-native-imports.json). Paket dışında görülen importlar Windows sistem DLL'leri; bu statik kontrol dinamik yükleme veya temiz OS kanıtı değildir.

## Kabul ve test sonuçları

| Koşul | Sonuç | Kanıt / sınır |
|---|---|---|
| Yeniden dağıtım bildirimleri | PASS | Apache/BSD/MIT/PSF/Zlib/OFL; seçilen FTL, PyInstaller/GCC istisnaları, Microsoft Windows koşulları ve certifi/elkjs kaynak erişimi pakette korunur. |
| ZIP + SHA-256 üretimi | PASS | Yukarıdaki gerçek yerel dosya; 6.184 ZIP girdisi, kayıtlı temiz kaynak commit'i. |
| Geliştirici Windows x64 / gerçek EXE | PASS | [PNG ve JPEG kayıtları](benchmarks/windows-desktop-qa.json); Türkçe ve boşluklu dizinden EXE, loopback, gerçek OCR4, kutu ekle/sil, inceleme onayı, gerçek indirme, tüm pikseller, RGB/boş metadata ve Enter sonrası kapanış. |
| Temiz Windows x64, Python/Git/Tesseract kurulu değil | **BLOCKED / NOT RUN** | Mevcut Windows 11 Pro 10.0.26300 geliştirici bilgisayarı temiz değil. Sandbox executable yok; özellik sorgusu yükseltme gerektiriyor. Docker CLI var, daemon named pipe yok. Uygun, erişilebilir temiz konuk bulunmadı. [Ortam kaydı](benchmarks/windows-clean-environment.json). |
| Standart kullanıcı + varsayılan tarayıcıya otomatik aktarım, temiz OS | **NOT RUN** | Host yönetici değil; otomasyon EXE'yi `--no-browser` ile çalıştırıp Edge'i ayrı açtı. Bu, temiz OS veya varsayılan tarayıcı aktarımı olarak sayılmadı. |
| Paketleme kontrolleri | PASS | 11 kaynak/paketleme testi. Windows native derleme + paketli PNG/JPEG [CI 46892744954](https://github.com/pellindemirell/veilnexa/actions/runs/46892744954) başarılı. Hazır GitHub runner da temiz son kullanıcı OS'si değildir. |
| Mevcut uygulama testleri | PASS | [CI 46892734397](https://github.com/pellindemirell/veilnexa/actions/runs/46892734397): Python 3.13.18/PyArrow 26.0.1 **126 geçti, 28,92 sn**; Python 3.14.10/PyArrow 24.0.0 **126 geçti, 24,84 sn**. Orijinal 93 test korunuyor. |
| Kaynak/benchmark kilidi | PASS | 26 dondurulmuş dosyanın normalize hash kontrolü ayrıca geçti. Algoritma, UI, ingress, dedektör, PNG sansürü ve kök requirements/constraints değiştirilmedi. |
| Cloud sürüm eşitliği | **BLOCKED** | Gerçek Cloud sürüm çifti CI'da test edildi; Python sürümünü eşitlemek mevcut uygulamayı silip yeniden kurmayı gerektiriyor. Kullanıcının silmeme şartı korunur. PyArrow override kök nedeni doğrulanmadı. [Karar](CLOUD-RUNTIME-DECISION.md). |
| Paketli GitHub Release ve anonim indirme hash'i | **NOT RUN** | Temiz Windows kabulü ve açık ortam koşulu sağlanmadan tag/Release/asset yayımlanmadı. Doğrulanmış doğrudan indirme URL'si yok. |
| README / rehber / LinkedIn doğrudan indirme linkleri | **BLOCKED** | Gerçekte bulunmayan link eklenmedi; taslaklar bekleyen kapıyı açıkça gösterir. LinkedIn gönderisi yapılmadı. |
| Merkezi portfolio-roadmap durumu | PASS | [PROJECT-STATUS.md](https://github.com/pellindemirell/portfolio-roadmap/blob/main/PROJECT-STATUS.md), commit `012db14482d8a92f57014eebc3579c15df4054f9` gönderildi; durum BLOCKED, Completed değil. |
| BillParse'a otomatik geçiş | **NOT STARTED** | Veilnexa tamamlanmadı. Ayrıca mevcut portfolio-roadmap deposu başlangıçta boştu; projects/02-billparse.md bulunamadı. Eksik yönerge uydurulmadı. |

Yerel varsayılan Chromium yardımcısı tamamlanmadı ve durduruldu; aynı mevcut kabul aracı `--browser-channel msedge` ile iki biçimde geçti. Chromium Windows CI'da geçti. Bu ortam farkı saklanmadı, güvenlik ayarı devre dışı bırakılmadı.

## Yeni native runtime ölçümü; tarihsel sonuçlardan ayrı

Paketin kendi CPython 3.13.14, wheel'leri ve Tesseract 5.5.5'iyle özgün **20 bilinen sentetik holdout** belgesinde tek gözlem koşusu: **70 TP / 0 FP / 2 FN**, precision %100, recall %97,22, F1 %98,59; OCR hatası 0; P50 **1,482 sn**, P95 **3,252 sn**. [Ham kayıt](benchmarks/windows-native-regression.json) ve [çalıştırılan ölçüm kodu](benchmarks/windows-native-regression.py). OMP_THREAD_LIMIT=1. Bu yeni bağımsız/blind test değildir; önceki aynı-pipeline/native-motor kontrolü olmadan farkın nedenini Tesseract'a bağlamıyoruz. P95 bu koşuda 3 saniyeyi aştı; performans riski olarak kalır. İki alan kaçırıldı; insan incelemesi zorunlu. Bu koşudan sonra ayar veya algoritma değiştirilmedi.

Tarihsel 20 belge / 59-2-13 ölçümü ve 108 bağımsız belge / 384-0-0, kapsama %99,90, P95 2,920 sn sonuçları değiştirilmedi. [Bağımsız rapor](benchmarks/independent-recall-v1.md) kendi eski runtime/donanım koşulları içindir; Windows 5.5.5 paketi veya gerçek belgeler için yeniden kullanılarak garanti verilmez. Kilitli 108 belge yeniden çalıştırılmadı, geliştirme için açılmadı.

## Mevcut teslimler ve kalan sıra

[Canlı sentetik demo](https://veilnexa.streamlit.app/), repo/main/app.py bağlantısı ve Public görünürlük korunur. Anonim HTTPS/OCR/edit/onay/PNG/gerçek yükleme engeli daha önce doğrulandı; [canlı kanıt](benchmarks/live-recall-qa.json). P01–P10 yeniden uygulanmadı. MIT, geçmiş commit/issue kayıtları, gerçek üç ekran, kapak ve 43,92 saniyelik H.264 video korunur. [Portföy materyalleri](marketing/README.md).

1. Erişilebilir, uygun lisanslı temiz Windows x64 konuğunda aynı ZIP/SHA ile çevrimdışı standart kullanıcı kabulü, varsayılan tarayıcı aktarımı ve güvenlik davranışını doğrulayın. Yönetici/UAC veya güvenlik engeli aşılmaz.
2. #11'in tam eşitlik koşulunu silmeme şartıyla çözmek mümkün olmadığından açık tutun; CI uyumluluğunu ortam eşitliği diye raporlamayın. Yeni native P95/kaçırma sınırını sürüm notlarında koruyun.
3. Bütün zorunlu kapılar doğrulanırsa mevcut otonom yetkiyle v0.1.0 Release, Windows ZIP/SHA ve hazır medya yayımlanır. Anonim indirilen aynı baytların hash'i doğrulanıp README/rehber/LinkedIn'e gerçek bağlantılar eklenir.
4. Ardından merkezi durum Completed yapılır ve mevcut gerçek BillParse yönergesi okunarak sonraki proje başlatılır. Bugün bu geçiş yapılmadı.

[PR #20](https://github.com/pellindemirell/veilnexa/pull/20) bu devam çalışmasının CI, lisans ve teslim kanıtlarını taşır. [#11](https://github.com/pellindemirell/veilnexa/issues/11), [#12](https://github.com/pellindemirell/veilnexa/issues/12) ve [#16](https://github.com/pellindemirell/veilnexa/issues/16) açık tutulur. [Release listesi](https://github.com/pellindemirell/veilnexa/releases) yayımlanmış paket bağlantısı olarak sunulmaz. Yeni ücretli teknoloji, hesap veya abonelik kullanılmadı.
