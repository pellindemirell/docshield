# Veilnexa Desktop: Windows x64

**Durum: kaynak kodu ve kabul aracı hazır; Windows dağıtım dosyası henüz doğrulanmadı.** Bir ZIP üretilebilse bile temiz ortam kabulü ve bileşen lisans denetimi tamamlanmadan yayımlanmaz. Var olmayan bir indirme bağlantısını paylaşmayın.

## Tasarım

PyInstaller yalnız küçük konsol başlatıcısını `Veilnexa.exe` olarak derler. Streamlit'in statik web dosyalarını ve platforma özel bağımlılıklarını tek dosya içine sıkıştırmak yerine Python'un Windows x64 gömülü dağıtımının yanında, kendi `packages/` dizininde koruyoruz. Dağıtım makinelerindeki Python, Git ve Tesseract'a güvenmiyoruz. [CPython gömülü dağıtımı](https://docs.python.org/3.13/using/windows.html#the-embeddable-package), [PyInstaller lisansı](https://pyinstaller.org/en/stable/license.html).

Başlatıcı kendi dizinini bulur, alt sürece yalnız paketli OCR motorunu ve dil verisini gösterir, bir boş IPv4 portuyla başlar ve Streamlit'i yalnız `127.0.0.1` üzerinde açar. Dinleyicinin kendi alt sürecine ait olduğu ve Streamlit sağlık uç noktası doğrulanmadan tarayıcı açılmaz. Başlatıcı penceresinde Enter veya Ctrl+C işlemi kapatır; Windows Job Object, başlatıcı beklenmedik biçimde kapandığında alt süreçlerin çalışmaya devam etmesini önler. Pakete yalnız demoda görünen beş kurgu örnek dahil edilir; değerlendirme görüntüleri dağıtılmaz. Tasarımın Windows davranışı ayrıca sınanmalıdır.

## Derleme girdileri

1. Windows x64, standart geliştirici hesabı, Git, CPython **3.13.14 x64** ve ayrı build venv; uygulama bağımlılıkları repo kilitleriyle kurulur. Final kullanıcının bunları kurması amaçlanmıyor.
2. [Python.org](https://www.python.org/downloads/release/python-31314/) kaynağından sürüme ait x64 gömülü ZIP (`python-3.13.14-embed-amd64.zip`). Arşivi resmi yayın kanıtı ile doğrulayın ve SHA-256 kaydedin.
3. Lisansları/dağıtım hakları kontrol edilmiş **Windows x64 taşınabilir** OCR ZIP'i. Kökünde `tesseract.exe`, gerektirdiği tüm yerel DLL'ler, `tessdata/eng.traineddata`, `tessdata/tur.traineddata`, `licenses/` ve `vendor-inventory.json` olmalı. ZIP yapısı `ocr/` dizinine açılır; ZIP'in kendi üst klasörü olmamalı. [Tesseract Windows kaynakları](https://tesseract-ocr.github.io/tessdoc/Installation.html#windows) upstream başlangıç noktasıdır; bir kurulum paketinin veya mevcut bilgisayardaki DLL'lerin hash'i tek başına yeniden dağıtım hakkı veya doğrulanmış kaynak anlamına gelmez. Kaynaktan oluşturulabilir veya uygun üçüncü taraf artifact sağlanabilir; doğrulanmış kaynağı ve sürümü pinleyin. Her DLL ile dil dosyasının kaynağı/sürümü, lisansı, bildirimleri ve gerekiyorsa karşılık gelen kaynak/yeniden bağlama yükümlülükleri dosyalansın. Örnek envanter şeması:

```json
{
  "origin": "Doğrulanan yayın/kaynak URL'si ve commit",
  "version": "Tesseract paketinin kesin sürümü",
  "source_and_license_review": "Bileşen envanteri ve yeniden dağıtım incelemesine referans"
}
```

Lisans kanıtı olmadan bir OCR girdisini alıp yayımlamayın. Python paket bilgileri `PYTHON-DEPENDENCIES.json` ve wheel `*.dist-info` içinde; CPython ve PyInstaller bildirimleri paket içinde; OCR lisansları `ocr/licenses/` içinde. Bunları ve gömülü yerel kütüphaneleri yayın öncesi tek envanter olarak gözden geçirin.

## Derleme

Temiz, commit edilmiş checkout kullanın. Hazırlanan OCR ve Python ZIP'leri ile çıktı klasörünü checkout dışında tutun. PowerShell:

```powershell
python -m venv C:\build\veilnexa-venv
$python = 'C:\build\veilnexa-venv\Scripts\python.exe'
& $python -m pip install "PyInstaller==6.16.0"
& $python -m unittest discover -s desktop -v

& $python desktop\build_windows.py `
  --python-zip C:\inputs\python-3.13.14-embed-amd64.zip --python-sha256 '<verified SHA-256>' `
  --ocr-zip C:\inputs\verified-tesseract-x64.zip --ocr-sha256 '<verified SHA-256>' `
  --output C:\build\veilnexa-candidate
```

Yeni ayrılmış bir build venv yolu kullanın. Derleyici doğruladığı commit'i ve girdi hash'lerini `BUILD.json` içine kaydeder, izole PATH altında x64 Python importları ve OCR dil verisini sınar, ZIP ve `.zip.sha256` üretir. Bu, temiz ortam kabulü değildir. Etiketlenmiş derleme kaynak commit'i doğrulama raporu ile eşleşmelidir.

## İki aşamalı kabul

1. **Otomasyon:** ZIP'i farklı yerde çıkarın (boşluk ve Türkçe karakterli bir yol da sınayın). Geliştirici ortamında `requirements-dev.txt` ve Chromium mevcutken, aşağıdaki araç çıkarılmış **EXE**'yi başlatır. Yerel moda fixture yükler, gerçek OCR ile 4 aday arar, kutu siler/ekler, inceleme onayı olmadan dışa aktarımı engeller, indirilen PNG'nin her pikselini ve metadata'sını karşılaştırır, Enter ile sunucunun kapandığını doğrular. Çıktıdaki SHA-256 ve commit'i saklayın. GitHub'ın önceden Python ve Git içeren çalışma makinesi bu aşamayı çalıştırabilir, ancak temiz işletim sistemi değildir.

   ```powershell
   python desktop\verify_windows_package.py --package 'C:\build\çıkarılan dosyalar\Veilnexa-Windows-x64' --fixture data\sample\public\sample-01.png
   ```

2. **Temiz Windows x64, manuel:** Mevcut/onaylı bir [Windows Sandbox](https://learn.microsoft.com/en-us/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-configure-using-wsb-file) veya temiz bir Windows x64 test makinesi kullanın. Güvenlik korumaları çalışır durumda kalmalı. Ağ kapalı, girdi klasörü salt okunur olacak şekilde yalnız ZIP, SHA-256 ve sentetik örneği aktarın; uygulamayı test makinesinde yazılabilir bir klasöre çıkarın. Python/Git/Tesseract’ın sistemde kurulu olmadığını (bir mağaza takma adı kurulum değildir) ve standart kullanıcıyla çalıştığınızı belgeleyin. Ayrıca geliştirici bilgisayarındaki Visual C++ DLL’lerine, tarayıcıya veya kurulu OCR kütüphanelerine gizli bağımlılık olmadığını kontrol edin; yalnız Windows bileşenleri ve mevcut varsayılan tarayıcıya güvenilebilir. `Get-FileHash -Algorithm SHA256` sonucu ile sidecar'ı karşılaştırın. EXE'ye çift tıklayın ve varsayılan tarayıcının açıldığını, `127.0.0.1` adresini, sentetik PNG'de gerçek OCR sonuçlarını, kutu düzenlemeyi ve PNG indirmeyi kontrol edin. Enter sonrası önceki adresin artık cevap vermediğini doğrulayın. Windows sürümü/temizlik kanıtı, tarih, ZIP SHA-256, commit ve sonuçları raporlayın. Windows koruması engellerse korumayı kapatmayın; testi BLOCKED olarak kaydedin.

İndirilen imzasız dosyalar SmartScreen uyarısı gösterebilir; Smart App Control veya kurum politikası dosyayı engelleyebilir. SHA-256, dosyanın yayımlanan kopyayla aynı olduğunu kontrol eder; dosyanın güvenli olduğunu kanıtlamaz. Kullanıcıdan korumayı kapatması istenmez. [Microsoft SmartScreen ve Smart App Control açıklaması](https://learn.microsoft.com/tr-tr/windows/apps/package-and-deploy/smartscreen-reputation).

İki kabul aşaması ve lisans incelemesi PASS olduğunda ZIP ve SHA-256 dosyasını GitHub Release'e ekleyin. İndirilen release kopyasının hash'i ile test edilen hash'i eşleştirmeden LinkedIn/README için bağlantı yazmayın.
