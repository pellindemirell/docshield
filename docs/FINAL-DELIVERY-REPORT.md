# Veilnexa | Teslim ve kabul raporu

**2 Aralık 2026 · Genel durum: BLOCKED.** Mevcut sentetik demo çalışıyor. Temiz Windows x64 kabulü, paketli GitHub Release ve Cloud/yerel ortam farkı açık. Bu belge tamamlanmamış koşulları kapatmaz.

## Ürün ve doğrulanmış kaynak

Veilnexa, PNG/JPEG belgelerdeki T.C. kimlik numarası, TR IBAN, telefon ve e-posta adaylarını Türkçe/İngilizce Tesseract OCR ile işaretler. Kullanıcı kutuları seçer, düzenler ve onaylar; uygulama yeni bir RGB PNG'de seçili pikselleri kalıcı olarak siyaha dönüştürür ve kaynak metadata'sını taşımaz. Herkese açık demo sadece kurgusal örneklerle çalışır. Kişisel belgeler için kendi bilgisayarında loopback yerel modu kullanılır.

- [Public GitHub deposu](https://github.com/pellindemirell/veilnexa) · [Canlı demo](https://veilnexa.streamlit.app/) · [MIT lisansı](../LICENSE)
- Son doğrulanmış uzak main: [`0f549604f594159f35664fb257ca86b21a1e3479`](https://github.com/pellindemirell/veilnexa/commit/0f549604f594159f35664fb257ca86b21a1e3479); [bu commit'in Linux CI'ı](https://github.com/pellindemirell/veilnexa/actions/runs/46756901181) başarılı.
- Canlıda doğrulanmış OCR kaynağı ve [merged PR #14](https://github.com/pellindemirell/veilnexa/pull/14): `d82d6529ff0d367ce470c75e9e3c6bf81d4329f7`. Tarihsel recall dalı `6749086b9e9218346e0b050f1acb588d4afaafb4` olarak korundu.
- [GitHub Release sayfası](https://github.com/pellindemirell/veilnexa/releases): kontrol anında yayın veya tag yok. v0.1.0 ve Windows doğrudan indirme bağlantıları henüz mevcut değil. [Sürüm notu taslağı](RELEASE-NOTES-v0.1.0.md).

## Fazlar

| Faz | Durum | Kanıt veya açık koşul |
|---|---|---|
| 01 · Kaynak ve çalışma ortamı | BLOCKED | Uzak `main` ve recall dalı ayrı klonda incelendi; Git geçmişine dokunulmadı. Önceki proje kayıtları [burada](IMPLEMENTATION-STATUS.md). Windows'ta eski çalışma dizini/commit edilmemiş dosyalar doğrulanamadı; bunlara bu çalışmada dokunulmadı. |
| 02 · Marka | PASS | Canlıda Veilnexa başlığı/wordmark ve Privacy Beyond the Surface görüldü. Repo açıklaması güncel. Teknik `DOCSHIELD_*` anahtarları ve tarihsel MIT telif satırı işlev veya geçmiş korunması için bırakıldı. |
| 03 · Recall | PASS | Kaynak hash'leri sabit; [seçim ve ablation kayıtları](benchmarks/development-chosen.md) yön kontrolü, deskew/büyütme, PSM, eşikleme, çok satırlı eşleme, koordinat ve kutu birleşimini belgeliyor. CLAHE ve geniş karakter düzeltme varsayılan değil. |
| 04 · Bağımsız benchmark | PASS | [Ayrılmış 36 geliştirme/108 test belgesi ve protokol](../data/recall-v1/PROTOCOL.md), [nihai karşılaştırma](benchmarks/independent-recall-v1.md), [ham JSON](benchmarks/independent-recall-v1.json), [değiştirilmeyen eski JSON](evaluation.json). |
| 05 · Kalite | PASS | Bu çalışma Linux/Python 3.13.5, gerçek Tesseract 5.5.0 `tur+eng` ve Playwright Chromium 159.0.8154.6 ile `pytest -q` çalıştırdı: **126 geçti (son tur 30,80 sn)**; 3 gerçek Chromium E2E dahil. [Merge CI](https://github.com/pellindemirell/veilnexa/actions/runs/46754749874) ve son uzak main CI da başarılı. |
| 06 · Gizlilik | PASS | [Gizlilik sözleşmesi](PRIVACY.md), backend allowlist ve yerel mod otomatik testleri; canlıda uploader görülmedi. Kaynakta seçili credential kalıplarında eşleşme yok; PyPI `pip-audit` kurulu 42 Python paketinde bilinen kayıt bulmadı. Bu sınırlı kontroller tam güvenlik denetimi veya Tesseract DLL taraması değildir. |
| 07 · Windows Desktop | BLOCKED | Başlatıcı, paketleyici, Windows kaynak CI tanımı, EXE kabul aracı ve [derleme rehberi](WINDOWS-DESKTOP.md) hazır; **4 paketleme kaynak testi geçti**, ayrıca [Windows runner kaynak kontrolleri](https://github.com/pellindemirell/veilnexa/actions/runs/46825116603) başarılı. Bu, temiz ortamda çalıştırılabilir paket kabulü değildir. Yeniden dağıtımı belgelenmiş Windows OCR girdisi ve temiz Windows x64 üzerinde ZIP/EXE, OCR, düzenleme, indirme, kapanış ve SHA-256 kabulü bekleniyor. Mevcut bilgisayar temiz dağıtım ortamı değil. |
| 08 · Kullanıcı deneyimi | PASS | Ana örnek → analiz → kutu ekle/sil → açık onay → PNG indirme akışı yeniden geçti. Önceki E2E mobil görünüm/sayısal ve klavye etkileşimini kapsıyor; kapsamlı erişilebilirlik denetimi yapılmış sayılmaz. Görsel tasarım değiştirilmedi. |
| 09 · GitHub / proje yönetimi | BLOCKED | [#11](https://github.com/pellindemirell/veilnexa/issues/11), [#12](https://github.com/pellindemirell/veilnexa/issues/12) açık, [#13](https://github.com/pellindemirell/veilnexa/issues/13) mevcut ve kapalı. [PR #15](https://github.com/pellindemirell/veilnexa/pull/15) paketleme ve tanıtım değişikliklerini taşıyor; [#16](https://github.com/pellindemirell/veilnexa/issues/16) Windows dağıtım kabulü için açıldı. Release ve ortam farkı kapanışları bekliyor. |
| 10 · Canlı yayın | PASS | Mevcut URL üzerinde anonim erişim, doğru marka, 5 örnek, 4 OCR adayı, kutu ekleme/silme, onay ve indirme yeni bir anonim tarayıcıda geçti. İndirilen 1200×800 RGB PNG'de metadata yoktu ve incelenen kimlik kutusu tamamen siyahtı; önceki [tam piksel QA](benchmarks/live-recall-qa.json) ayrı kanıttır. Yeni deployment/reboot gerektirmedi. |
| 10 · Cloud ile tam ortam eşitliği | BLOCKED | [Kayıt](POST-MERGE-VERIFICATION.md): Cloud Python 3.14.10/PyArrow 24.0.0, yerel ve CI Python 3.13/PyArrow 26.0.1. Mevcut uygulamanın silinip yeniden kurulması kapsam dışı. |
| 11 · GitHub Release | BLOCKED | Temiz Windows kabulünden geçmemiş paket yayımlanmadı. [Yayın kontrol listesi](RELEASE.md). |
| 12 · Portföy | BLOCKED | [Portföy paketi](marketing/README.md): TR/EN LinkedIn taslakları, üç proje açıklaması, Windows kaynaktan kullanım rehberi, grafik (SVG/PNG), 3 gerçek ekran, 1200×630 kapak, 43,92 sn H.264 video ve altyazı hazır. Doğrulanmış Windows release bağlantısı henüz eklenemez; LinkedIn'de paylaşım yapılmadı. |
| 13 · Teslim ve denetim | PASS | Bu rapor oluşturuldu; engeller ve önceki kanıtlar ayrıldı. GitHub'a aktarım [PR #15](https://github.com/pellindemirell/veilnexa/pull/15) ile izlenebilir. |
| Proje 2 | NOT APPLICABLE | Veilnexa Definition of Done karşılanmadığı için başka projeye veya panoya yazılmadı. |

## Ölçümler

| Veri ve sürüm | P / R / F1 | Piksel kapsaması | TP / FP / FN | P50 / P95 | Fazla alan | Örneklenmiş tepe RSS |
|---|---|---|---|---|---|---|
| 20 belge, tarihsel baseline | %96,72 / %81,94 / %88,72 | %83,89 | 59 / 2 / 13 | 0,427 / 0,503 sn | %24,77 | Ölçülmedi |
| Aynı 108 belge, önceki akış | %98,69 / %78,65 / %87,54 | %76,08 | 302 / 4 / 82 | 0,387 / 0,572 sn | %18,59 | 158,4 MiB |
| Aynı 108 belge, güncel akış | %100 / %100 / %100 | %99,90 | 384 / 0 / 0 | 1,415 / 2,920 sn | %21,04 | 173,3 MiB |

İlk satır farklı veri setidir. Tek font ailesi, sınırlı sentetik örnek çeşitliliği, IoU eşiği ve ölçüm donanımı nedeniyle sonuçlar gerçek belgeler veya Cloud gecikmesi için garanti vermez. OCR ayrıntıları ve tür/kalite kırılımı: [EVALUATION.md](EVALUATION.md). Bu çalışmadaki ayrı Linux kalite koşusu eski 20 sentetik örnek üzerinde 60 TP / 2 FP / 12 FN ve 0 OCR hatası üretti. Ortamı farklı bu kontrol 108 belgeli kıyasın tekrarı değildir ve yayımlanmış ölçümlerin yerine geçmez.

## İzlenebilirlik

- Açık issue'lar ve kapanış koşulları: [#11](https://github.com/pellindemirell/veilnexa/issues/11), [#12](https://github.com/pellindemirell/veilnexa/issues/12); recall [#13](https://github.com/pellindemirell/veilnexa/issues/13) önceki akışta kapatıldı. Bu rapor bir issue güncelleme makbuzu değildir.
- Mevcut geliştirme geçmişi ve faz commit'leri: [FINAL-AUDIT.md](FINAL-AUDIT.md). Bu teslim çalışmasının yerel commit'leri: `1235806` tanıtım, `5ddd27d` yayın belgeleri, `210c73a` Windows başlatıcı ve paketleme, `c055611` yalnız allowlist örneklerinin paketlenmesi. Bunların aynı ağaç içeriğini taşıyan uzak commit'leri, Windows uyumluluk düzeltmesiyle birlikte [PR #15](https://github.com/pellindemirell/veilnexa/pull/15) üzerindedir. Güncel uzak başlık için PR'ın commit listesini kullanın.
- Görsel/video konumları: `assets/screenshots/`, `assets/social-preview.png`, `assets/promo/`. Tanıtım dosyaları: `docs/marketing/`. Teknik bilgi: [Mimari](ARCHITECTURE.md), [Gizlilik](PRIVACY.md), [Bağımlılıklar](THIRD-PARTY.md), [Changelog](../CHANGELOG.md).
- Ücretsiz kullanılan servisler: Public GitHub, Linux GitHub Actions ve mevcut Streamlit Community Cloud. OCR yerel Tesseract alt sürecinde; ücretli OCR API'si, depolama veya abonelik alınmadı.
- Sonraki işlem: Lisansı doğrulanmış OCR girdisiyle aday paketi derleyin. Temiz Windows kabulü ve doğrulanmış SHA-256 ile paketli release'i yayımlayın. #11'in runtime farkı çözülmeden veya kabul kapsamı açıkça güncellenmeden kapatmayın.
