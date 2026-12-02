# Veilnexa | Portföy ve tanıtım paketi

**Privacy Beyond the Surface** · MIT lisanslı **Intelligent Sensitive Data Redaction Studio**

[Kaynak kod](https://github.com/pellindemirell/veilnexa) · [Canlı demo](https://veilnexa.streamlit.app/) (yalnızca kurgusal örnekler) · [Windows yerel kullanım rehberi](WINDOWS-KULLANIM.md)

## Yayına hazır taslaklar

- [Türkçe LinkedIn gönderisi](LINKEDIN-TR.md)
- [English LinkedIn post](LINKEDIN-EN.md)
- [Teknik, sade ve CV açıklamaları](PROJE-ACIKLAMALARI.md)

Metinler taslaktır; LinkedIn'de paylaşılmadı. Doğrulanmış taşınabilir Windows paketi ve indirme bağlantısı olmadan kurulum gerektirmeyen sürüm duyurulmaz.

## Gerçek uygulama görselleri

| Varlık | Dosya |
|---|---|
| Kurgusal örnek seçimi | [01-sample-selection.png](../../assets/screenshots/01-sample-selection.png) |
| OCR kutularını inceleme ve düzenleme | [02-review-editor.png](../../assets/screenshots/02-review-editor.png) |
| Sansürden önce ve sonra | [03-before-after.png](../../assets/screenshots/03-before-after.png) |
| LinkedIn kapak görseli, 1200 × 630 | [social-preview.png](../../assets/social-preview.png) |
| Gerçek uygulama videosu, 43,92 saniye | [veilnexa-demo.mp4](../../assets/promo/veilnexa-demo.mp4) |
| Türkçe video altyazısı | [veilnexa-demo.tr.srt](../../assets/promo/veilnexa-demo.tr.srt) |

Video paylaşırken Türkçe altyazıyı da ekleyin. Görseller ve video kurgusal örnekleri gösterir.

## Bağımsız benchmark

![108 sentetik belgede önceki ve güncel OCR: precision %98,69 → %100, recall %78,65 → %100, F1 %87,54 → %100, piksel kapsaması %76,08 → %99,90](benchmark-karsilastirma.svg)

[Grafiği PNG olarak indir](benchmark-karsilastirma.png) · [Bağımsız rapor](../benchmarks/independent-recall-v1.md) · [Ham ölçüm JSON'u](../benchmarks/independent-recall-v1.json)

Grafikte iki sürüm de **aynı 108 kurgusal belgeyle** ölçüldü. Fazla kapatılan alan %18,59'dan %21,04'e, P95 analiz süresi referans Windows ortamında 0,572'den 2,920 saniyeye yükseldi. Tek font ailesi ve sınırlı şablonlar gerçek belge performansını kanıtlamaz. Eski 20 belgeli tarihsel ölçümü bu grafikle doğrudan kıyaslamayın.
