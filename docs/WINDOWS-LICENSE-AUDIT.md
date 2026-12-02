# Windows dağıtım lisansları — 2 Aralık 2026

Bu inceleme, sürümü ve kaynağı sabitlenmiş Windows adayına uygulanır. Projenin MIT lisansı bağımlılıkların lisanslarının yerine geçmez. Kaynak lisanslarının yeniden dağıtıma izin verdiği ve aşağıdaki şartların paketleme tarifiyle karşılandığı kontrol edildi. Son ZIP'in bildirim/hash doğrulaması ve temiz Windows kabulü ayrı kanıtlardır; bir lisans envanteri temiz ortam testi değildir.

## OCR ve dil modelleri

| Bileşen | Kaynak / sürüm | Şart ve karşılığı |
|---|---|---|
| Tesseract | 5.5.5, `4292f6890aa86ef64eba32090358f40f69dd6d28` | Apache-2.0; özgün LICENSE ve varsa NOTICE korunur. Kaynak değiştirilmez, derleme seçenekleri kaydedilir. |
| Leptonica | 1.87.0, `13275a278eb55b5746e33f95fbf5a2c8f604b3ab` | BSD-2-Clause; telif, koşullar ve sorumluluk reddi `ocr/licenses/leptonica-LICENSE.txt` içinde. |
| libpng / zlib | vcpkg `fc552522c802fb725096eae0db11a108133b08e7`, 1.6.59#1 / 1.4 | libpng / Zlib bildirimleri ve SPDX dökümleri kopyalanır. Statik bağlama bu bildirimleri kaldırmaz. |
| `eng` / `tur` modelleri | tessdata_fast `65727574dfcd264acbb0c3e07860e4e9e9b22185` | Apache-2.0; iki modelin SHA-256 değeri ve tam LICENSE korunur. |

Kesin kaynaklar ve indirilen girdi hash'leri [kilit dosyasında](../desktop/ocr_vendor_lock.json). Motor yalnız Leptonica/PNG/zlib ile statik x64 derlenir; curl, archive, OpenMP ve ek görüntü kodekleri kapalıdır. `dumpbin` sistem dışı/ağ DLL bağımlılıklarında derlemeyi reddeder. Geliştirici makinesinden rastgele DLL kopyalanmaz. Tesseract'ın [sabit kaynak lisansı](https://github.com/tesseract-ocr/tesseract/blob/4292f6890aa86ef64eba32090358f40f69dd6d28/LICENSE) esas alındı.

## Python, başlatıcı ve yerel kütüphaneler

Resmî Python.org **CPython 3.13.14 x64 embedded** arşivi kullanılır; SHA-256: `90b4e5b9898b72d744650524bff92377c367f44bd5fbd09e3148656c080ad907`. İzole resmî runtime sorgusu Python 3.13.14, OpenSSL 3.0.21, SQLite 3.50.4 ve zlib 1.3.1 döndürdü. Kaynak sürüm tarifi [CPython get_externals.bat](https://github.com/python/cpython/blob/fd17997c3866d61e0e7bd8201b1d8f35b40a40bd/PCbuild/get_externals.bat) ile eşleştirildi.

| Bileşen | Şart ve paket içi karşılığı |
|---|---|
| CPython | PSF-2.0 ve tarihsel BeOpen/CNRI/CWI koşulları; özgün `runtime/LICENSE.txt` tutulur. Python kaynakları değiştirilmez; `_pth` yalnız uygulamaya özel arama yolunu ayarlar. |
| Standart kütüphane | Sürüme ait tam `Doc/license.rst`, incorporated software telifleriyle `third-party/python/` altında; kendi PSF metni bu teliflerin yerine geçirilmez. |
| OpenSSL 3.0.21 | Apache-2.0; CPython'un kullandığı kaynak commit'inin LICENSE metni ayrıca sabit hash ile eklenir. |
| Expat / libffi | MIT; Expat COPYING ayrıca eklenir, libffi bildirimi özgün Python LICENSE içinde korunur. |
| zlib 1.3.1 / bzip2 1.0.8 | Zlib / bzip2 permissive koşulları; zlib ayrıca eklenir, bzip2 tam bildirimi Python LICENSE içinde. |
| mpdecimal 4.0.0 | BSD-2-Clause; sürüme ait 2008–2024 telifli COPYRIGHT ayrıca eklenir. |
| liblzma (XZ 5.2.5) | Bu sürümün liblzma kodu public domain; sürüme ait COPYING eklenir. XZ komut satırı araçları ve GPL yapı betikleri dağıtılmaz. |
| SQLite 3.50.4 | [SQLite public domain bildirimi](https://www.sqlite.org/copyright.html); ücretli lisans gerektirmiyor. |
| Microsoft Distributable Code | Python Windows binary ek koşulları tutulur ve son kullanıcıya `THIRD-PARTY-TERMS.txt` içinde aktarılır. Windows dışına yeniden dağıtım, marka/telif silme, Microsoft onayı izlenimi ve kötü amaçlı kullanım yasakları korunur. Debug redistributable veya Windows sistem DLL'i kopyalanmaz. |
| PyInstaller 6.16.0 | Değiştirilmemiş bootloader GPL istisnasıyla kullanılır; [resmî istisna](https://pyinstaller.org/en/v6.16.0/license.html) çıktının bağımlılık lisanslarıyla uyumlu başka lisansla dağıtımına izin verir. COPYING ve ilgili bildirimler korunur. |

Ek metinlerin tam kaynak commit'leri/hash'leri [python_native_notices.json](../desktop/python_native_notices.json) içindedir; uyuşmazlıkta paketleme durur. [Microsoft yeniden dağıtım yönergesi](https://learn.microsoft.com/en-us/cpp/windows/redistributing-visual-cpp-files?view=msvc-170) gereği yeniden dağıtım hakkı sınırsız varsayılmaz. Kullanılan Community araçları açık kaynak projenin derlenmesi içindir; sistem çapında runtime kurulumu yapılmaz.

## Python wheel'leri, frontend ve font

`requirements.txt` / `constraints.txt` değiştirilmez. `pip --only-binary=:all: --report` ile her wheel'in kökeni ve hash'i `PYTHON-DEPENDENCIES.json` içine kaydedilir. Paketleyici bütün runtime dağıtımlarını tarar; lisans dosyası olmayan dağıtımda durur. `LICENSE-INVENTORY.json` sürümleri, metadata lisanslarını ve gerçekten bulunan bildirimlerin SHA-256 değerlerini kaydeder. Metadata etiketinin bulunması tek başına hukuk incelemesi sayılmaz.

- Streamlit 1.67.0 wheel'inde eksik olan LICENSE ve frontend NOTICES, sabit upstream commit/hash'ten `third-party/streamlit/` altına alınır. Wheel'in statik frontend dosyaları değiştirilmez.
- Frontend kilidi `elkjs 0.9.3` sürümünü doğruladı. EPL-2.0 tam metni NOTICES içinde; ayrıca `third-party/elkjs/SOURCE.txt` kaynak erişimi yönergesini içerir: wrapper `a8304cf79fde75bc2ab1a89d28320f53f8637436`, ELK 0.9.1 `62d5909f96fad541bc101ad52dabaece6b7eab7e` ve resmî 0.9.3 sürüm notunun belirttiği #955 düzeltmesi `7ca51784e42a24201f29bc13e458728b6fc61cdc`. Bunlar kaynak ve derleme yönergelerine erişim sağlar; binary'nin yeniden üretildiği iddiası değildir. JSZip için MIT, DOMPurify için Apache-2.0 seçilir; Source Code/Sans/Serif fontlarının OFL metinleri korunur.
- certifi 2026.11.20 MPL-2.0 metni wheel'de korunur; aynı sürümün erişilebilir kaynak arşivi URL/hash'i `third-party/certifi/SOURCE.txt` içinde sunulur. Değiştirilmiş certifi/CA deposu dağıtılmaz.
- Pillow 13.0.0'ın MIT-CMU metni ve tüm kodek bildirimleri korunur: Brotli, FreeType, HarfBuzz, Little CMS, AVIF, libjpeg-turbo, libpng, WebP, OpenJPEG, TIFF, XZ ve zlib-ng. FreeType için **FTL seçeneği** ve gerekli ürün atfı kullanılır. Alternatif GPL metninin aynı bildirimde bulunması FTL seçimini ortadan kaldırmaz. Windows wheel'inde RAQM/libimagequant yok; libavif'in Android/GDK geliştirme betikleri uygulama olarak paketlenmez.
- NumPy 2.5.5, OpenBLAS/LAPACK ve GCC runtime bildirimleri dahil korunur. GCC runtime'ın GPL-3.0 metni **GCC Runtime Library Exception 3.1** ile birlikte tutulur; değiştirilmemiş upstream wheel kullanılır.
- PyArrow 26.0.1 tam LICENSE/NOTICE ile korunur; içindeki eski OpenSSL/SSLeay ve IJG atıfları `THIRD-PARTY-TERMS.txt` içinde ayrıca verilir. Apache lisansı diğer native bileşenlerin koşullarının yerine geçirilmez.
- Altair, AnyIO, attrs, charset-normalizer, click, colorama, h11, idna, itsdangerous, Jinja2, jsonschema/specifications, MarkupSafe, narwhals, packaging, pandas, protobuf, pydeck, pytesseract, python-dateutil, python-multipart, referencing, requests, rpds-py, starlette, typing_extensions, tzdata, urllib3, uvicorn, watchdog ve websockets lisans/telif dosyaları kendi dist-info dizinlerinde korunur; sürüme ait tam liste son ZIP envanteridir. BSD/MIT/Apache/PSF bildirimleri, gerekiyorsa NOTICE ve sorumluluk retleri çıkarılmaz.
- Paketli Noto Sans Regular'ın SIL OFL-1.1 metni `app/assets/fonts/OFL.txt` içindedir; font değiştirilmez veya ayrı satılmaz. Playwright/pytest/Git/FFmpeg son kullanıcı paketinin bağımlılığı değildir.

## Yayın kararı

Lisans koşulları son ZIP'te dosya/hash bazında doğrulanmalı; ardından temiz Windows x64 kabulü yapılmalıdır. Eski bir CI koşusunun silinmiş geçici ZIP hash'i yeni paketin kabulü için kullanılamaz. Şu belge tek başına Release onayı veya temiz Windows PASS kaydı değildir. Son durum ve pakete özgü kanıt: [teslim raporu](FINAL-DELIVERY-REPORT.md).
