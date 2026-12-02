# Veilnexa | Kısa anlatımlar

## Teknik

Veilnexa, görüntülerdeki hassas alanların insan incelemesiyle kapatılmasını sağlayan MIT lisanslı bir araçtır. Tesseract/pytesseract, Türkçe ve İngilizce OCR ile metni ve konumunu okur. Python kuralları T.C. kimlik numarası, TR IBAN, Türkiye telefon numarası ve e-posta için aday bölgeleri belirler. Çoklu OCR geçişleri, yön kontrolü, koşullu düzleştirme ve büyütme ile kutular kaynak koordinatlarına eşlenir.

Streamlit Custom Components v2 içindeki SVG editörü HTML/CSS/JavaScript ile kutu ekleme ve düzenleme sunar. Kullanıcı onayı sonrası Pillow ve NumPy ile seçili pikseller opak siyahla değiştirilir; yeni PNG kaynak metadata'sını taşımaz. Public demo yalnızca ürünle gelen kurgusal görselleri açar. Yerel mod kişisel PNG/JPEG dosyalarını `127.0.0.1` üzerindeki uygulamada işler; harici OCR API'si kullanılmaz. Bir model sıfırdan eğitilmedi.

Pytest regresyonları ve Chromium/Playwright testleri OCR, kutu düzenleme, onay ve PNG davranışını kontrol eder. Karşılaştırma ayrıntıları için [bağımsız benchmark](../benchmarks/independent-recall-v1.md) ve [mimari doküman](../ARCHITECTURE.md).

## Teknik bilgisi olmayan biri için

Bir dekontun ekran görüntüsünü göndereceğini ama IBAN'ının görünmesini istemediğini düşün. Veilnexa, IBAN gibi görünmemesi gereken yerleri işaretliyor. Sen de atladığı yerleri ekliyor ve kapatılmasını istemediğin yerleri kaldırıyorsun. Onay verince bu alanlar, yeni görselin içinde kalıcı olarak siyaha dönüşüyor. İnternetteki demo kurgusal belgelerle denemek için; kendi belgeni kullanacaksan uygulamayı kendi bilgisayarında açıyorsun.

## CV

**Veilnexa | Python, Streamlit, Tesseract, Playwright**
Kullanıcı onaylı hassas veri sansürleme aracı geliştirdim. Türkçe ve İngilizce OCR adaylarını düzenlenebilir SVG kutularına bağladım; kaynak metadata'sını aktarmayan PNG çıktısı ve kurgusal verilerle çalışan herkese açık demo hazırladım. OCR akışını aynı 108 bağımsız sentetik belgede önceki sürümle karşılaştırdım.

**EN · Veilnexa | Python, Streamlit, Tesseract, Playwright**
Built a human-reviewed image redaction tool with Turkish and English OCR, editable SVG regions, PNG exports without source metadata, and a synthetic-only public demo. Compared both OCR pipelines on the same 108 independent synthetic documents.
