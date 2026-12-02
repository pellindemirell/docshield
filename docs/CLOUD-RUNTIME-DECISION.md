# Mevcut Community Cloud ortamı — uyumluluk kararı

2 Aralık 2026. Mevcut uygulama ve `https://veilnexa.streamlit.app/` korunur; uygulama silinmez, yeniden oluşturulmaz ve depo görünürlüğü değiştirilmez.

## Doğrulanan fark

| Profil | Python | PyArrow | Streamlit | Kanıt |
|---|---|---|---|---|
| Windows paket girdisi / yerel | 3.13.14 | 26.0.1 | 1.67.0 | Resmî embedded runtime ve sabit requirements/constraints |
| Yeni Linux CI, 3.13 serisi | 3.13.18 | 26.0.1 | 1.67.0 | 126 test, 25,42 sn |
| Mevcut Cloud'da görülen sürüm çiftini yeniden üreten Linux CI | 3.14.10 | 24.0.0 | 1.67.0 | 126 test, 31,28 sn; pip check başarılı |

Son iki satır [CI 46888330425](https://github.com/pellindemirell/veilnexa/actions/runs/46888330425), kaynak `751c6ff27d741eccbf991eda84ff99a617e2ed78`. İkinci profilde önce sabitlenmiş paketler kurulup yalnız PyArrow 24.0.0 wheel'i açıkça seçildi; kaydedilen gerçek sürüme assertion uygulandı. Python 3.14 ile PyArrow 26'yı test eden önceki koşu gerçek Cloud çiftinin kanıtı olarak kullanılmadı. Gerçek OCR `tur+eng`, demo/local erişim sınırı, kutu düzenleme ve PNG piksel/metadata indirme dahil mevcut 126 test iki profilde geçti.

## Güvenli yaklaşım ve kalan koşul

Uyumluluk riski artık gözlemlenen çift için sürekli CI ile izlenir. Sabitlenmiş uygulama/benchmark girdileri değiştirilmez; bağımsız 108 belge yeniden ayarlanmaz veya tekrar benchmark edilmez. Bu kontrol bütün Cloud imajının birebir kopyası, canlı sunucudan `pip freeze` veya tam ortam eşitliği iddiası değildir. Canlı akışın mevcut anonim kabul kayıtları ayrı kanıttır.

[Streamlit'in resmî yönergesine](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app/upgrade-python) göre mevcut uygulamanın Python sürümü ancak silip yeniden deploy edilerek değiştirilebilir. Kullanıcının silmeme koşuluyla Python 3.13'e tam eşitleme gerçekleştirilemez; bu sınır aşılmadı. PyArrow farkının platformdaki kesin kök nedeni doğrulanmış değildir. Aynı iki sürümün testleri geçmesi bu kök nedenin çözüldüğü anlamına gelmez.

**Uyumluluk testi PASS; tam runtime/dependency eşitliği BLOCKED.** #11 mevcut eşitleme koşulu nedeniyle açık kalır. Mevcut üretim ortamında doğrulanmamış paket yükseltmesi veya gereksiz reboot yapılmadı. Bu durum #12/Release raporunda açıkça belirtilir; kalan kabul koşulu tamamlanmış gösterilmez.
