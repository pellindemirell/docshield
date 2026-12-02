# Veilnexa — paylaşım materyalleri

Güncel metinler, CV açıklaması, kullanım rehberi ve grafik: [portföy paketi](marketing/README.md). Aşağıdaki metinler önceki yayın hazırlığının kaydıdır.

Durum: hazırlanmış taslaklar; LinkedIn'e gönderilmedi. Main merge ve mevcut Cloud güncellemesi açık onayla tamamlandı; kullanıcı zorunlu kapılardan sonra otonom Release yetkisi verdi; temiz Windows ve açık ortam koşulları beklenir. Video, canlıya alınan aynı dondurulmuş akışın gerçek yerel kaydıdır.

Marka: **Veilnexa** · **Privacy Beyond the Surface** · **Intelligent Sensitive Data Redaction Studio**.

## Türkçe LinkedIn taslağı

Veilnexa — Privacy Beyond the Surface.

Belge ve ekran görüntülerindeki hassas alanları paylaşmadan önce incelemek ve kalıcı olarak kapatmak için geliştirdiğim Intelligent Sensitive Data Redaction Studio'nun güncel OCR akışını hazırladım.

Tesseract Türkçe/İngilizce OCR; kimlik, TR IBAN, telefon ve e-posta adayları; elle düzenlenen kutular ve kaynak metadata taşımayan PNG çıktısı. Yeni akışta yön kontrolü, seçilmiş OCR geçişleri, deskew/büyütme ve çok satırlı eşleme birlikte çalışıyor.

Optimizasyondan önce sabitlenen 108 bağımsız sentetik belgede eski pipeline 302 TP / 4 FP / 82 FN, aday 384 TP / 0 FP / 0 FN verdi. Aday precision/recall/F1 %100, piksel kapsaması %99,90; i7-13700H Windows referansında P95 2,92 sn. Fazla sansür oranı %18,59’dan %21,04’e çıktı. Bu sınırlı, tek font ailesiyle üretilmiş setteki sonuçlar gerçek belge garantisi değildir; insan incelemesi gerekir.

Gerçek ürün akışı videoda. Kod ve benchmark: https://github.com/pellindemirell/veilnexa

Canlı demo: https://veilnexa.streamlit.app/ — yalnız kurgusal örnekler. Yeni akış main ve canlıda doğrulandı; GitHub Release temiz Windows kabulü ve açık ortam koşulları nedeniyle bekliyor.

#Python #OpenSource #DataPrivacy #ComputerVision

## English LinkedIn draft

Veilnexa — Privacy Beyond the Surface.

I have prepared a new OCR candidate for Veilnexa, an Intelligent Sensitive Data Redaction Studio for reviewing sensitive regions before sharing document images.

Turkish/English Tesseract OCR identifies candidate Turkish IDs, TR IBANs, phone numbers and email addresses. Users edit the boxes and explicitly approve a new PNG with permanently blackened pixels and no source metadata. The candidate combines orientation checks, selected OCR passes, deskew/upscaling and bounded multiline reconstruction.

On 108 independent synthetic documents frozen before optimization, the baseline produced 302 TP / 4 FP / 82 FN and the candidate 384 TP / 0 FP / 0 FN. Candidate precision/recall/F1 were 100%, pixel coverage 99.90%, and P95 analysis 2.92 s on the documented i7-13700H Windows reference. Excess redaction increased from 18.59% to 21.04%. These limited, single-font synthetic results do not establish real-document accuracy or safety; human review remains necessary.

The video shows the actual local application with the same frozen pipeline now deployed. Code and benchmark: https://github.com/pellindemirell/veilnexa

Live demo: https://veilnexa.streamlit.app/ — fictional examples only. The new pipeline was merged and verified live with approval. The GitHub release awaits clean Windows acceptance and the unresolved environment gate.

#Python #OpenSource #DataPrivacy #ComputerVision

## Kullanım

Üç gerçek ekran: assets/screenshots. Aynı 1200×630 sosyal şablon: assets/social-preview.png. Gerçek video ve altyazı: assets/promo/veilnexa-demo.mp4 ve veilnexa-demo.tr.srt. Videodaki benchmark ayrı kilitli 108 değerlendirme belgesine aittir; eski 20 belgenin tarihsel metrikleriyle karıştırılmaz. Yayın sonrası metin ancak gerçekten onaylı sürüm canlıda tekrar doğrulandığında güncellenir; yayınlanmış release linki yokken link uydurulmaz.

Windows paket adayı için ayrı 20 bilinen sentetik belge gözleminde 70 TP/0 FP/2 FN ve P95 3,252 sn ölçüldü; bu rakamlar yukarıdaki tarihsel 108 belgelik Windows/Tesseract5.5.3 sonucunun yerine geçmez. Paket Tesseract5.5.5 kullanır ve 108 belgede yeniden ölçülmedi. Doğrulanmış doğrudan indirme linki henüz yok. [Güncel teslim durumu](FINAL-DELIVERY-REPORT.md).
