VEILNEXA | Windows x64

1. ZIP dosyasının tamamını yerel bir klasöre çıkarın. ZIP içinden başlatmayın.
2. Çıkan klasörde Veilnexa.exe'yi açın. Siyah başlatıcı penceresini açık tutun.
3. Tarayıcı otomatik açılmazsa penceredeki 127.0.0.1 adresini tarayıcıya yazın.
4. PNG/JPEG belgenizi seçin, analiz edin ve tüm alanları gözle kontrol edin.
   Gerekirse kutu ekleyin, değiştirin veya silin. Onaydan sonra PNG'yi indirin.
5. İşiniz bitince başlatıcı penceresinde Enter'a basın. Tarayıcı sekmesini kapatabilirsiniz.

Uygulama yalnız kendi bilgisayarınıza bağlanır. Gerçek belgeleri herkese açık web
demosuna yüklemeyin. Otomatik tespit her hassas alanı bulmayabilir; paylaşmadan
önce çıktı dosyasını da gözden geçirin. Kaynak dosya değiştirilmez.

İmzasız derlemeler Windows SmartScreen uyarısı gösterebilir. Bu uyarı kendi
başına dosyanın güvenli olduğunu veya zararlı olduğunu kanıtlamaz. Dosyayı yalnız
doğrulanmış GitHub Releases sayfasından alın, SHA-256 dosyasını karşılaştırın ve
Windows veya kurum güvenlik politikanız engelliyorsa çalıştırmayın.

Python ve Python bağımlılıkları runtime/ içindedir. OCR bileşenlerinin
bildirimleri ocr/licenses/ dizinindedir. BUILD.json kaynak commit ve paket
girdisi bütünlüğünü, PYTHON-DEPENDENCIES.json Python paket envanterini belirtir.
Ek native Python bildirimleri third-party/python/ altındadır. Paketlenen tüm
bağımlılıklar kendi lisansını korur; THIRD-PARTY-TERMS.txt ve
LICENSE-INVENTORY.json dosyalarını da okuyun ve yeniden dağıtımda koruyun.
