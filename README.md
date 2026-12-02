# Veilnexa

**Privacy Beyond the Surface**

Intelligent Sensitive Data Redaction Studio — Türkçe odaklı, insan incelemeli görüntü sansürleme stüdyosu.

## Veilnexa nedir?

Belge veya ekran görüntüsü paylaşırken kimlik, banka ve iletişim bilgilerini gözden kaçırmak kolaydır. Veilnexa bu alanları inceleme adayı olarak işaretler; son kararı kullanıcı verir. Çıktı, seçilen alanların gerçekten siyah piksellerle değiştirildiği yeni bir görüntüdür.

PNG/JPEG içindeki T.C. kimlik, TR IBAN, Türkiye telefonu ve e-posta adaylarını OCR ile bulur. Kutuları inceleyin, çizin, taşıyın veya boyutlandırın; onaydan sonra seçilen pikselleri opak siyaha dönüştüren yeni PNG indirin.

**Sürüm adayı: v0.1.0; yeni OCR main ve canlı demoda.** [Public GitHub deposu](https://github.com/pellindemirell/veilnexa), [MIT lisansı](LICENSE). [PR #14](https://github.com/pellindemirell/veilnexa/pull/14) açık kullanıcı onayıyla merge edildi. Aynı [canlı demo](https://veilnexa.streamlit.app/) yeni kaynak yüklendikten sonra iki temiz anonim Chromium oturumunda OCR, kutu düzenleme ve gerçek PNG indirme/piksel/metadata kontrolünü geçti. GitHub Release için temiz Windows x64 paket doğrulaması bekleniyor. LinkedIn taslakları yayımlanmadı. [Güncel kabul tablosu](docs/POST-MERGE-VERIFICATION.md).

![Veilnexa inceleme stüdyosu](assets/screenshots/02-review-editor.png)

[Ana ekran](assets/screenshots/01-sample-selection.png) · [Önce/sonra](assets/screenshots/03-before-after.png) · [43,92 sn gerçek aday videosu](assets/promo/veilnexa-demo.mp4) · [1200×630 kapak](assets/social-preview.png). [Release açıklaması](docs/RELEASE-NOTES-v0.1.0.md) ve [TR/EN LinkedIn taslakları](docs/MARKETING.md) incelemeye hazır; yayımlanmadı.

## Ne yapar?

- PNG/JPEG doğrulama: en fazla 10 MiB, 12 milyon piksel, 6000 px kenar. EXIF yön düzeltme; şeffaflığı beyaz zeminle birleştirme.
- Tesseract `tur+eng` ile konum bilgili OCR; satır içindeki parçalı alanları eşleştirme. Düşük güvenli tokenlar da incelenir.
- TCKN ve TR IBAN checksum, Türkiye telefon biçimi, pratik ASCII e-posta kuralları. OCR kaynaklı IBAN O/0 ve I/1 karışıklıkları kesinleştirilmeden inceleme adayıdır.
- Custom Components v2 ile çift yönlü SVG düzenleyici: çizme, seçme, silme, taşıma, köşe tutamaçlarıyla boyutlandırma, X/Y/genişlik/yükseklik alanları ve klavye alternatifleri.
- Onaylı alanları kalıcı piksel değişimiyle kapatma; kaynak metadata içermeyen RGB PNG, önce/sonra önizleme ve indirme.

OCR hazır Tesseract teknolojisidir; model eğitimi yapılmadı. Projeye özel geliştirilen kısımlar kural dedektörleri, token/koordinat eşlemesi, inceleme düzenleyicisi, redaksiyon ve doğrulamadır. Dış OCR API'si, GPU, LLM, hesap veya veri tabanı yoktur.

Teknolojiler: Python, Streamlit Custom Components v2, Pillow, NumPy ve Tesseract/pytesseract; saf HTML/CSS/JavaScript SVG editörü. Doğrulama pytest ve gerçek Chromium/Playwright ile yapılır; benchmark bellek ölçümü psutil kullanır. Güncel OCR akışı yön kontrolü, seçilmiş üç geçiş (PSM6, sparse PSM11, yerel eşikleme), koşullu deskew/büyütme, çok satırlı eşleme ve kaynak koordinatlarında kutu füzyonu içerir. CLAHE ve geniş karakter düzeltmesi yalnız deney seçenekleridir, zorunlu akışta değildir.

[Portföy ve paylaşım materyalleri](docs/marketing/README.md) · [Windows kullanım rehberi](docs/marketing/WINDOWS-KULLANIM.md) · [Teslim ve kabul durumu](docs/FINAL-DELIVERY-REPORT.md) · [Windows paketleme durumu](docs/WINDOWS-DESKTOP.md)

Windows dağıtım adayı ve SHA-256 yerelde üretildi; temiz Windows x64 kabulü geçmeden halka açık paket indirme bağlantısı yayımlanmaz. [Yeniden dağıtım lisans incelemesi](docs/WINDOWS-LICENSE-AUDIT.md) · [Cloud sürüm farkı ve iki profilin CI kanıtı](docs/CLOUD-RUNTIME-DECISION.md).

## İki çalışma modu

| Mod | Girdi | Kullanım |
|---|---|---|
| Demo (varsayılan) | Manifestteki 5 sentetik örnek | Gerçek belge yükleme yok; bilinmeyen ortam değeri de bu moda düşer |
| Yerel (`DOCSHIELD_MODE=local`) | PNG/JPEG ve sentetik örnekler | Yalnız kendi bilgisayarınızda, `127.0.0.1` üzerinde |

Tarayıcı dosyayı Streamlit sunucusuna gönderir; OCR tarayıcının içinde çalışmaz. Gerçek belgeler için yalnız yerel modu kullanın. Yerel modu buluta deploy etmeyin. Otomatik tespit alan kaçırabilir; paylaşmadan önce tüm belgeyi gözle kontrol edin. Format/checksum tutarlılığı aidiyet doğrulaması değildir. Hukuki uyumluluk veya kusursuz güvenlik garantisi yoktur.

PDF, video, yüz tanıma, NER, el yazısı garantisi, hesaplar ve abonelikler bu sürüme dahil değildir. EXIF bilgisi olmayan dönük görüntüler ve satır sonuna bölünen alanlar elle incelenmelidir.

## Windows / PowerShell kurulumu

Doğrulanan geliştirme ortamı: Python **3.13.14**, Streamlit **1.67.0**, Pillow **13.0.0**, pytesseract **0.3.13**, Tesseract **5.5.3.20260724**. Tam paket sürümleri `constraints.txt` içindedir. `py` launcher bu makinede Python bulamadığından `python` kullanıldı.

```powershell
git clone https://github.com/pellindemirell/veilnexa.git
cd veilnexa
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m playwright install chromium
```

Tesseract ve Türkçe/İngilizce dil paketlerini [resmî Windows yönergesine](https://tesseract-ocr.github.io/tessdoc/Installation.html#windows) göre ayrıca kurun. İhtiyaç varsa yalnız terminal oturumunda yolu tanımlayın:

```powershell
$env:DOCSHIELD_TESSERACT_CMD = 'C:\Program Files\Tesseract-OCR\tesseract.exe'
& $env:DOCSHIELD_TESSERACT_CMD --version
& $env:DOCSHIELD_TESSERACT_CMD --list-langs
```

Listede hem `tur` hem `eng` olmalıdır. Kodda kişisel makine yolu sabitlenmez. Bu çalışma dizininde hazırlanan portable `.tools/tesseract` ortamı varsa aşağıdaki yardımcı script onu kullanır; `.tools` Git'e eklenmez ve klonla gelmez. Türkçe yol içeren portable ortam için yardımcı script göreli `TESSDATA_PREFIX` ayarlar.

```powershell
# Varsayılan güvenli demo
.\scripts\start.ps1

# Gerçek belgeyle yalnız yerel çalışma
.\scripts\start.ps1 -Mode local -Port 8502

# Tüm testler (gerçek OCR ve gerçek Chromium dahil)
.\scripts\test.ps1 -q
```

Script çalıştırma politikanız izin vermiyorsa politikayı değiştirmeden doğrudan komutları kullanın:

```powershell
$env:DOCSHIELD_MODE = 'local'
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

## Linux kurulumu

```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr tesseract-ocr-tur tesseract-ocr-eng
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m playwright install --with-deps chromium
tesseract --list-langs
.venv/bin/python -m pytest -q
DOCSHIELD_MODE=local .venv/bin/python -m streamlit run app.py --server.address 127.0.0.1
```

Windows yerel sonuçları ile Linux CI sonucu ayrı kaydedilir: [uygulama durumu](docs/IMPLEMENTATION-STATUS.md). Yalnız çalıştırma için `requirements.txt` yeterlidir; pytest/Playwright geliştirme bağımlılığıdır. Node derlemesi gerekmiyor; bileşenin HTML/CSS/JS dosyaları sürümleniyor.

## Test ve değerlendirme

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe scripts/evaluate.py --output-dir artifacts/original-holdout
.\.venv\Scripts\python.exe scripts/generate_samples.py
```

Tesseract PATH'te değilse önce ortam değişkenini tanımlayın. Portable ortamda `TESSDATA_PREFIX='.tools/tesseract/tessdata'` de gereklidir. OCR ortamı yoksa gerçek OCR testleri başarısız olur; sahte sonuçla geçmez. Yalnız OCR gerektirmeyen kontroller: `python -m pytest -m "not ocr and not browser"`.

[Ölçüm raporu](docs/EVALUATION.md) sabit 20 belgeli sentetik holdout'ta gerçek OCR sonuçlarını içerir; bunlar gerçek belge performansı değildir. Tür eşitliği ve union IoU ≥ 0.5 ile bire bir eşleme; precision/recall/F1, piksel kapsaması, fazla kapatılan alan ve p50/p95 süreleri raporlanır. Henüz doğrulanmamış uzak CI başarısı iddia edilmez.

1 Aralık 2026 doğrulaması: **93 yerel test geçti** (gerçek OCR ve 3 Chromium E2E dahil). [Linux CI çalışması](https://github.com/pellindemirell/veilnexa/actions/runs/46689330020) başarılı. Windows sentetik holdout: precision **%96,72**, recall **%81,94**, F1 **%88,72**, piksel kapsaması **%83,89**; **13 FN** ve **2 FP**. Bu rakamlar gerçek belge garantisi değildir; kalite grupları ve yanlış negatifler raporda yer alır.

2 Aralık aday kalite kapısı: **125 test geçti**, hata/başarısız/atlanan yok; mevcut93 ve32 yeni test. [Geliştirme deneyleri](docs/benchmarks/development-ablation-initial.md), [aday seçimi](docs/benchmarks/development-chosen.md), [veri protokolü](data/recall-v1/PROTOCOL.md). 36 geliştirme ve108 yeni değerlendirme belgesinin şablon aileleri ayrıldı ve hash'leri optimizasyondan önce kilitlendi. Geliştirme skorları bağımsız başarı olarak sunulmaz; eski20 belge ve docs/evaluation.json tarihsel baseline olarak korunur.

Ek freeze bütünlüğü testiyle **126 farklı kontrol** vardır; [merge main CI](https://github.com/pellindemirell/veilnexa/actions/runs/46754749874) başarılı. [PR #14](https://github.com/pellindemirell/veilnexa/pull/14) merge edildi; [güncel kabul tablosu](docs/POST-MERGE-VERIFICATION.md), [geliştirme dosya/commit envanteri](docs/FINAL-AUDIT.md).

Nihai bağımsız karşılaştırma, aday kaynak hash'leri dondurulduktan sonra tek kez yapılır. Tür eşitliği ve union IoU>=0.5 eşlemesi, TP/FP/FN, tür/kalite grupları, hassas piksel kapsaması, fazla sansür, P50/P95 ve örneklenmiş süreç ağacı belleği raporlanır. Referans: i7-13700H, 31,7 GiB RAM, Windows/Python 3.13.14, OMP_THREAD_LIMIT=1. Gerçek belgeler ve farklı cihazlar için hız/başarı garantisi yoktur.

**Tek seferlik bağımsız sonuç — 108 yeni sentetik belge:**

| Ölçüm | Aynı sette önceki pipeline | Dondurulmuş aday |
|---|---:|---:|
| TP / FP / FN | 302 / 4 / 82 | 384 / 0 / 0 |
| Precision | %98,69 | %100 |
| Recall | %78,65 | %100 |
| F1 | %87,54 | %100 |
| Hassas piksel kapsaması | %76,08 | %99,90 |
| Fazla sansür oranı | %18,59 | %21,04 |
| P50 / P95 analiz | 0,387 / 0,572 sn | 1,415 / 2,920 sn |
| Örneklenmiş tepe süreç ağacı RSS | 158,4 MiB | 173,3 MiB |

[Tam rapor ve tür/kalite dökümü](docs/benchmarks/independent-recall-v1.md), [ham ölçüm JSON'u](docs/benchmarks/independent-recall-v1.json). Bu sette bütün hedefler sağlandı; tek font/sınırlı şablon çeşitliliği gerçek belge genellemesini kanıtlamaz. P95 hedefinde yaklaşık80ms pay vardır. Daha fazla kapsama, daha fazla sansür ve gecikme getirdi. Yeni setin baseline skorları ile eski20 belgenin tarihsel skorları farklı veri setleri oldukları için karıştırılmamalıdır.

## Mimari ve gizlilik

```mermaid
flowchart LR
  A[Yerel PNG/JPEG veya demo örneği] --> B[Doğrulama ve EXIF]
  B --> C[Tesseract tur+eng]
  C --> D[Satır/token haritası ve kurallar]
  D --> E[İnsan incelemesi ve SVG editörü]
  E --> F[Revizyona bağlı onay]
  F --> G[Opak RGB pikseller ve temiz PNG]
```

Kutular EXIF normalize edilmiş orijinal görüntüde yarı açık piksel aralıklarıdır. Her belge ayrı kimlik ve revizyon alır; eski olaylar reddedilir. Düzenleme/yeniden analiz belge onayını ve çıktısını iptal eder. Temizle, oturumdaki belgeyi ve çıktıyı kaldırır.

Görüntüler ve OCR metni global cache'e, uygulama loguna veya kullanıcı veri deposuna yazılmaz. pytesseract kısa ömürlü geçici dosyalar kullanır ve normal başarı/hata akışında temizler. İşletim sistemi, tarayıcı veya host düzeyinde kesin bellek silme iddiası yoktur. [Gizlilik sınırları](docs/PRIVACY.md), [mimari sözleşme](docs/ARCHITECTURE.md), [sentetik veri](docs/DATA.md).

## Yayın ve katkı

Mevcut Streamlit uygulaması aynı repo/main/app.py bağlantısıyla korunuyor. Kullanıcı mevcut main için yeniden başlatmayı onayladı; marka düzeldi. Recall akışı onaylı PR #14 merge ve otomatik mevcut-uygulama güncellemesiyle main/canlıda. Kullanıcı zorunlu kabul koşulları sağlandığında paketli release için otonom yayın yetkisi verdi; temiz Windows kabulü ve açık ortam koşulları bekleniyor. Cloud loglarında Python3.14.10 ve platformun PyArrow26.0.1→24.0.0 değişikliği görüldü. İki sürüm çifti CI'da ayrı ayrı test edildi; tam ortam eşitliği iddia edilmez. Yeni deployment, URL veya görünürlük değişikliği yapılmadı. Ayrıntılar: [Cloud kararı](docs/CLOUD-RUNTIME-DECISION.md), [yayın kapıları](docs/RELEASE.md).

Bağımlılık/font lisansları proje lisansından ayrıdır. Noto Sans, OFL-1.1 ile kendi lisans metniyle birlikte dağıtılır. Proje kaynak kodu MIT lisanslıdır; mevcut LICENSE ve tarihsel telif satırı korundu. [Üçüncü taraf bileşenler](docs/THIRD-PARTY.md).

Geri bildirim ve test örnekleri yalnız sentetik olmalı; gerçek kimlik, banka, telefon, müşteri belgesi veya secret içeren issue/PR göndermeyin.
