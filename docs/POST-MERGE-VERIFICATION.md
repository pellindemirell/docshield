# Veilnexa — onay sonrası tarihsel kabul raporu

2 Aralık 2026 teslim devamı: kullanıcı zorunlu kapılar sağlanınca otonom Release yetkisi verdi; artık yeni onay beklenmiyor. Aşağıdaki eski yayın/onay durumları tarihsel kayıttır. Windows paketi, yeni CI uyumluluk kanıtı ve güncel engeller için [nihai teslim raporunu](FINAL-DELIVERY-REPORT.md) esas alın.

2 Aralık 2026. Kullanıcı PR #14 main merge ve aynı Cloud uygulamasının otomatik güncellemesini açıkça onayladı. [PR #14](https://github.com/pellindemirell/veilnexa/pull/14) **d82d6529ff0d367ce470c75e9e3c6bf81d4329f7** merge commit'iyle birleştirildi; 13 geliştirme/faz commit'i ve önceki geçmiş aynen korundu. Yerel main fast-forward ile origin/main'e eşitlendi. Uygulama/repo/branch silinmedi, URL ve Public görünürlük aynı.

| Kontrol | Durum | Kanıt |
|---|---|---|
| Marka değişikliği | PASS | Veilnexa, slogan ve açıklama yerel/main/canlıda doğru |
| GitHub senkronizasyonu | PASS | Onaylı merge #14; yerel main/origin aynı; dondurulmuş algoritma canlıya yüklendi |
| Public repository | PASS | pellindemirell/veilnexa, ID1479507942 |
| MIT lisansı | PASS | Orijinal LICENSE blob'u aynı |
| Recall optimizasyonu | PASS | 108 sette384TP/0FP/0FN; P/R/F1%100; kapsama%99,90; P952,920sn |
| Bağımsız benchmark | PASS | Ayrık36 development/108 evaluation, optimizasyon öncesi veri ve test öncesi kaynak kilidi; tek final karşılaştırma |
| Otomatik testler | PASS | Mevcut93 değişmedi;125 yerel tam tur +freeze gate; Linux126,0 başarısız |
| Linux CI | PASS | PR son HEAD push/PR46753890732/46753900358 success; merge main46754749874 success |
| Issue #11 | OPEN | Yeni sürüm canlı kabulü geçti; runtime/dependency eşitliği kararı açık |
| Issue #12 | OPEN | Release/final yayın ayrı onay bekler |
| Recall issue #13 | CLOSED | Sayısal, QA ve onaylı entegrasyon kabul koşulları tamamlandı |
| Streamlit canlı demo | PASS | https://veilnexa.streamlit.app/ — yeni pipeline, iki temiz anonim context |
| Tam ortam eşitliği | BLOCKED | Cloud3.14.10/PyArrow24, yerel/CI3.13 ve pin26.0.1 farklı; fark açıklanarak rollout onaylandı |
| Güncel README | PASS | Yeni main/canlı durumu, gerçek metrikler ve sınırlar eşitlendi |
| Tanıtım videosu | PASS | Gerçek akış43,92sn; güncellenmiş canlı URL son kartı, H.264/1440×1000 |
| GitHub Release | READY | Açıklama hazır; ayrı onay gelmediğinden tag/release yok |
| LinkedIn materyalleri | READY | TR/EN güncel taslaklar hazır, paylaşılmadı |

## Canlı yeni sürüm kanıtı

Cloud logları main kodunu21:58:31 UTC'de çekti ve21:58:42'de Updated app bildirdi. İlk dosya çekimi sırasında geçici src.high_recall import hatası logda görüldü; güncelleme tamamlandıktan sonra aşağıdaki akış geçti. Yeni kod geldiği görüldükten sonra Chromium oturumları sıfırdan açıldı; önceki oturum tekrar kullanılmadı.

01:00:19 Europe/Istanbul'da **iki anonim context**: HTTPS sertifika doğrulaması açık; Veilnexa başlık/marka/açıklaması, sentetik örnek, tur+eng runtime kontrolünden geçen gerçek OCR4 aday, kutu çiz/taşı/resize/sil, onaydan önce kapalı export, gerçek PNG indirme, RGB/boş metadata, bütün piksellerin kaynak+seçili siyah kutularla eşitliği PASS. İkinci context'te ziyaretçi `?DOCSHIELD_MODE=local` ile uploader açamadı. İkinci fiziksel cihaz iddiası yok.

Kanıt: [live-recall-qa.json](benchmarks/live-recall-qa.json). Önceki main smoke kaydı live-main-qa.json olarak tarihsel korunur. Checker script'inin metadata açıklaması eski aday/canlı ayrımını otomatik iddia etmeyecek şekilde düzeltildi; işlevsel test mantığı aynı.

## Ölçümler ve korunan sınırlar

Aynı108 belgede önceki pipeline302/4/82 ve recall%78,65; yeni384/0/0 ve%100. Precision%98,69→%100, F1%87,54→%100, piksel kapsaması%76,08→%99,90, fazla sansür%18,59→%21,04, P50 0,387→1,415sn, P95 0,572→2,920sn, örneklenmiş süreç ağacı RSS158,4→173,3MiB. Referans i7-13700H/31,7GiB Windows/Python3.13.14, OMP_THREAD_LIMIT=1; tür/kalite/negatif ve yöntem [bağımsız raporda](benchmarks/independent-recall-v1.md).

Algoritma ve dondurulmuş26 kaynak/dependency dosyası final testten sonra değişmedi; yeni metrik elde etmek için final108 set tekrar açılmadı. Eski20 belge ve tarihsel59/2/13 raporu korunur. UI/CSS/logo, asıl dedektörler, giriş allowlist'i, PNG sansürü, eski93 test ve MIT aynı. P95 hedef payı yaklaşık80ms, tek font/sentetik şablon sınırı, fazla sansür/gecikme artışı ve insan incelemesi gereği devam eder.

Portföyün ilk otomatik ekran yakalamasında yükleme iskeleti görüldü; bu görsel, gerçek tanıtım kaydının tamamen açılmış ana ekran karesiyle yenilendi. İnceleme ve önce/sonra görselleri de gerçek uygulama çıktılarıdır; uygulama veya test mantığı değiştirilmedi. Video son kartı artık doğrulanmış canlı adresi gösterir.

## Kalan kararlar

- Mevcut Cloud Python3.14.10/PyArrow24 farkıyla güncelleme kullanıcıya açıklanıp onaylandı. [Streamlit Python değiştirme yönergesi](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/upgrade-python) silip yeniden deploy gerektiriyor; mevcut uygulamayı silmeme şartı korundu. Onay, tam ortam eşitliği sağlandı anlamında raporlanmaz; #11 açık.
- v0.1.0 tag/GitHub Release ve LinkedIn/final lansman ayrı onay bekler. Açıklama ve materyaller güncel main/canlıya göre hazırdır; yayınlanmış release bağlantısı yoktur.
- Credential kalıpları/gizli dosya envanteri ve korunan72 dosya denetimi [güvenlik kaydında](benchmarks/security-audit.json); sınırlı tarama tam güvenlik garantisi değildir.

## Commit ve dosya envanteri eki

Önceki13 faz commit'i ve191 dosya [geliştirme denetiminde](FINAL-AUDIT.md) listelenir. Ardından onaylı merge d82d652 ve bu onay-sonrası kanıt/belge/video durum güncellemesi gelir. İlave dosyalar: `docs/benchmarks/live-recall-qa.json`, `docs/POST-MERGE-VERIFICATION.md`; toplam193 değişen dosya. Script yalnız rapor metadata'sı, video yalnız son canlı bağlantı kartı için güncellendi. Algoritma hash'leri aynı. İki izlenmeyen kullanıcı Markdown dosyası commit edilmedi.
