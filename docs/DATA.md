# Sentetik veri seti

Kaynak: `scripts/generate_samples.py`. Seed: 20261201; sürüm: 1. Üretilen 40 belge kurgu içerir; gerçek belge toplanmaz. 20 development ve ayrı seed/şablon grubuyla 20 holdout. İlk 5 development örneği public allowlist'tedir. Değerlendirme holdout üzerinde yapılır; geliştirme sonuçları final metrik diye sunulmaz.

Şablonlar: müşteri formu, fatura, destek mesajı, belge paylaşımı. Gruplar: clean, spaced, blurred, low_resolution, exif, rotated, multiline, punctuation, negative. Görüntüler ve beklenen kutular aynı üretimden çıkar. Ölçek ve 90 derece dönüşüm anotasyonlara da uygulanır; EXIF örneğinin anotasyonu normalize edilmiş görüntü koordinatındadır. Çok satırlı e-posta bilinçli bir sınırlama örneğidir. Döndürülmüş görüntü EXIF olmadan otomatik düzeltilmez.

Public TCKN ve IBAN değerleri checksum açısından bilerek geçersizdir; `needs_review` adaylarıdır. E-postalar rezerv `example.org` alanındadır. Telefonlar kurgu etiketiyle sunulur; numaraların atanmadığı iddia edilmez. İzole checksum testleri herhangi bir kişiye/hesaba sorgu göndermez, hesap aidiyeti iddia etmez.

Font: Noto Sans Regular, SIL Open Font License 1.1. Font ve lisans `assets/fonts` altında; kaynak: https://github.com/notofonts/noto-fonts. Fontun Türkçe karakterleri üretimde kullanılır. Proje kodunun lisans kararı font lisansından ayrıdır; kullanıcı kararı beklenir. Sentetik görseller proje içinde test/demo amaçlı üretilmiştir, üçüncü taraf belge içermez.

Yeniden üretim: `.venv/Scripts/python.exe scripts/generate_samples.py`. Aynı font/Pillow sürümü ve seed ile aynı ortamda görüntü/manifest yeniden üretilebilir; rasterizer/platform farkları piksel farkına yol açabilir. 40 örnek gerçek belge performansını temsil etmez. El yazısı, farklı yazı tipleri ve ağır bozulmalar kapsam dışıdır.
