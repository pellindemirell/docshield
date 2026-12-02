# Windows'ta Veilnexa'yı kullanma

Sadece denemek için [canlı demoyu](https://veilnexa.streamlit.app/) açıp kurgusal bir görsel seçin. Kişisel belgeleri yalnızca kendi bilgisayarınızda çalışan yerel modda açın.

Taşınabilir Windows ZIP adayı henüz temiz Windows x64 kabulünden geçmediği için yayımlanmış paket indirme bağlantısı yok. [Güncel teslim durumu](../FINAL-DELIVERY-REPORT.md) ve [lisans incelemesi](../WINDOWS-LICENSE-AUDIT.md) bu kapıyı izler. Aşağıdaki kaynak ZIP'i, bağımsız EXE paketi değildir.

## Kaynak kodla kurulum

Bu yöntem Python ve Tesseract kurulumu gerektirir; kurulum gerektirmeyen bağımsız bir Windows paketi değildir. Geliştirme ortamında doğrulanan sürümler ve sorun giderme adımları için [ana kurulum kılavuzuna](../../README.md#windows--powershell-kurulumu) bakın.

1. Python 3.13'ü kurun. [Tesseract Windows kurulum yönergesini](https://tesseract-ocr.github.io/tessdoc/Installation.html#windows) izleyin; Türkçe (`tur`) ve İngilizce (`eng`) dil dosyalarının ikisini de ekleyin.
2. [GitHub projesini](https://github.com/pellindemirell/veilnexa) açın. **Code → Download ZIP** ile kaynak kod ZIP'ini indirin ve tümünü çıkarın. Çıkan klasörde `app.py` dosyası görünür. Bu adım için Git gerekmez.
3. Klasörde PowerShell açıp şu komutları çalıştırın:

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements.txt
   tesseract --list-langs
   ```

   Son komutta `tur` ve `eng` görünmeli. Komut tanınmıyorsa aşağıdaki yolu kendi Tesseract konumunuzla eşleştirin ve dili doğrulayın:

   ```powershell
   $env:DOCSHIELD_TESSERACT_CMD = 'C:\Program Files\Tesseract-OCR\tesseract.exe'
   & $env:DOCSHIELD_TESSERACT_CMD --list-langs
   ```

4. Aynı PowerShell penceresinde uygulamayı yalnızca bu bilgisayardan erişilebilecek şekilde başlatın:

   ```powershell
   $env:DOCSHIELD_MODE = 'local'
   .\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8502
   ```

5. Tarayıcınızda `http://127.0.0.1:8502` adresini açın. Adres çubuğunda `127.0.0.1` gördüğünüzü ve yerel yükleme alanının göründüğünü kontrol edin. 8502 doluysa komuttaki portu ve tarayıcı adresini aynı boş portla değiştirin.

## Belgeyi inceleyip indirme

1. İlk denemeyi kurgusal bir örnekle yapın; sonra yerel modda PNG veya JPEG dosyanızı seçin. PDF bu sürümde desteklenmez.
2. Analizi başlatın. Belgeyi baştan sona gözle kontrol edin. Bir alan atlandıysa kendiniz kutu çizin; yanlış işaretleri silin veya düzeltin.
3. İncelemeyi onaylayın ve yeni PNG'yi indirin. Paylaşmadan önce indirdiğiniz dosyayı açıp hassas bölgelerin gerçekten kapandığını kontrol edin; orijinali değil yeni PNG'yi paylaşın.
4. İşiniz bitince PowerShell'de **Ctrl+C** ile yerel sunucuyu durdurun.

OCR tarayıcı içinde çalışmaz; tarayıcı görüntüyü aynı bilgisayardaki sunucuya iletir. Yerel modu bir bulut sunucusuna koymayın. Otomatik tespit, her hassas alanın bulunduğunu garanti etmez.
