# Veilnexa — paylaşım materyalleri

Durum: hazırlanmış taslaklar; LinkedIn'e gönderilmedi. Main merge, yeni canlı sürüm ve nihai lansman/release ayrı onay bekler. Video gerçek yerel adaydan çekilmiştir; mevcut Cloud main demosuyla sürüm farkı açıkça belirtilir.

Marka: **Veilnexa** · **Privacy Beyond the Surface** · **Intelligent Sensitive Data Redaction Studio**.

## Türkçe LinkedIn taslağı

Veilnexa — Privacy Beyond the Surface.

Belge ve ekran görüntülerindeki hassas alanları paylaşmadan önce incelemek ve kalıcı olarak kapatmak için geliştirdiğim Intelligent Sensitive Data Redaction Studio'nun yeni OCR adayını hazırladım.

Tesseract Türkçe/İngilizce OCR; kimlik, TR IBAN, telefon ve e-posta adayları; elle düzenlenen kutular ve kaynak metadata taşımayan PNG çıktısı. Yeni akışta yön kontrolü, seçilmiş OCR geçişleri, deskew/büyütme ve çok satırlı eşleme birlikte çalışıyor.

Optimizasyondan önce sabitlenen 108 bağımsız sentetik belgede eski pipeline 302 TP / 4 FP / 82 FN, aday 384 TP / 0 FP / 0 FN verdi. Aday precision/recall/F1 %100, piksel kapsaması %99,90; i7-13700H Windows referansında P95 2,92 sn. Fazla sansür oranı %18,59’dan %21,04’e çıktı. Bu sınırlı, tek font ailesiyle üretilmiş setteki sonuçlar gerçek belge garantisi değildir; insan incelemesi gerekir.

Gerçek ürün akışı videoda. Aday kod ve benchmark: https://github.com/pellindemirell/veilnexa/tree/codex/recall-launch-readiness

Mevcut main demosu: https://veilnexa.streamlit.app/ — yalnız kurgusal örnekler; yeni recall akışı henüz bu demoya alınmadı. Birleştirme/yayın onayı bekliyor.

#Python #OpenSource #DataPrivacy #ComputerVision

## English LinkedIn draft

Veilnexa — Privacy Beyond the Surface.

I have prepared a new OCR candidate for Veilnexa, an Intelligent Sensitive Data Redaction Studio for reviewing sensitive regions before sharing document images.

Turkish/English Tesseract OCR identifies candidate Turkish IDs, TR IBANs, phone numbers and email addresses. Users edit the boxes and explicitly approve a new PNG with permanently blackened pixels and no source metadata. The candidate combines orientation checks, selected OCR passes, deskew/upscaling and bounded multiline reconstruction.

On 108 independent synthetic documents frozen before optimization, the baseline produced 302 TP / 4 FP / 82 FN and the candidate 384 TP / 0 FP / 0 FN. Candidate precision/recall/F1 were 100%, pixel coverage 99.90%, and P95 analysis 2.92 s on the documented i7-13700H Windows reference. Excess redaction increased from 18.59% to 21.04%. These limited, single-font synthetic results do not establish real-document accuracy or safety; human review remains necessary.

The video shows the actual local candidate. Code and benchmark: https://github.com/pellindemirell/veilnexa/tree/codex/recall-launch-readiness

Current main demo: https://veilnexa.streamlit.app/ — fictional examples only. The new recall pipeline is not deployed there yet; merge/publication approval is pending.

#Python #OpenSource #DataPrivacy #ComputerVision

## Kullanım

Üç gerçek ekran: assets/screenshots. Aynı 1200×630 sosyal şablon: assets/social-preview.png. Gerçek video ve altyazı: assets/promo/veilnexa-demo.mp4 ve veilnexa-demo.tr.srt. Videodaki benchmark ayrı kilitli 108 değerlendirme belgesine aittir; eski 20 belgenin tarihsel metrikleriyle karıştırılmaz. Yayın sonrası metin ancak gerçekten onaylı sürüm canlıda tekrar doğrulandığında güncellenir; yayınlanmış release linki yokken link uydurulmaz.
