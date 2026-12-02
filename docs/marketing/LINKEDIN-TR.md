Bir ekran görüntüsünü paylaşmadan önce içinde kalan bir IBAN'ı ya da telefon numarasını gözden kaçırmak çok kolay. Bu yüzden Veilnexa'yı geliştirdim.

Veilnexa, PNG ve JPEG görsellerinde T.C. kimlik numarası, TR IBAN, telefon ve e-posta olabilecek alanları işaretliyor. İşaretleri kontrol edip taşıyabilir, silebilir ya da eksik bir alanı kendiniz ekleyebilirsiniz. Onaydan sonra seçtiğiniz pikselleri kalıcı olarak karartan yeni bir PNG indiriyorsunuz.

Türkçe ve İngilizce metni okumak için Tesseract kullandım. Geliştirdiğim kısımlar, okunan bilgiyi belgedeki yerine bağlayan kurallar, kutu düzenleyici ve PNG çıktı akışı oldu. Aynı 108 bağımsız kurgusal belgede önceki sürüm işaretlenmesi gereken 384 alanın 302'sini, güncel sürüm 384'ünü buldu. Bu test gerçek belgelerde kusursuz tespit anlamına gelmiyor. Paylaşmadan önce tüm belgeyi gözden geçirmek önemli.

Denemek için:
1. https://veilnexa.streamlit.app/ adresini açıp kurgusal bir örnek seçin.
2. Analizden sonra kutuları kontrol edin, gerekirse düzenleyin.
3. İncelemeyi onaylayın ve yeni PNG'yi indirin.

Gerçek bir belgeniz varsa yalnızca kendi bilgisayarınızda çalışan yerel modu kullanın. Windows kurulumu ve adım adım kullanım: https://github.com/pellindemirell/veilnexa/blob/main/docs/marketing/WINDOWS-KULLANIM.md

Kaynak kod ve ölçümler: https://github.com/pellindemirell/veilnexa

Windows adayı farklı bir native OCR sürümü kullanıyor. Özgün 20 bilinen kurgu belgede ayrı ölçüm 70 doğru tespit, 0 yanlış pozitif, 2 kaçırılan alan ve P95 3,252 sn verdi; 108 belgelik önceki sonuç pakete taşınarak garanti edilmiyor.

Editör notu — henüz paylaşmayın: Temiz Windows kabulü ve paketli Release bekleniyor. Doğrulanmış doğrudan indirme bağlantısı oluşmadığından bu taslağa eklenmedi. Güncel durum: https://github.com/pellindemirell/veilnexa/blob/main/docs/FINAL-DELIVERY-REPORT.md

#Python #AçıkKaynak #VeriGizliliği
