# İkinci El Araç Fiyat Tahmini (Streamlit Cloud)

Bu proje, **BGP 215 (1) Bulut Bilişim ve Yapay Zeka** dersi (Konu 19: Ücretsiz Platformda Yayın - Streamlit Cloud) kapsamında hazırlanmıştır.

## Proje Bağlantıları
* **Canlı Uygulama (Streamlit Cloud):** https://arac-fiyat-tahmini-bugra.streamlit.app
* **GitHub Deposu:** https://github.com/EyyupBugraozturk/arac-fiyat-tahmini
* **Akış Şeması:** [docs/akis_semasi.md](docs/akis_semasi.md)
* **Geliştirme Notları:** [NOTLAR.md](NOTLAR.md)

## Problem Tanımı
Kullanıcının girdiği araç özelliklerine (model yılı, kilometre, motor gücü, yakıt ve vites tipi) göre ikinci el araç piyasa fiyatını tahmin eden bir web uygulaması geliştirmek ve ücretsiz bir bulut platformunda yayınlamaktır.

## Veri Kaynağı
Projede gerçek kişi veya kurum verisi kullanılmamış; `train_model.py` içindeki `veri_uret()` fonksiyonu ile gerçek piyasa mantığına uygun **800 satırlık sentetik veri** üretilmiştir (`outputs/sentetik_arac_verisi.csv`).
Sentetik veri kullanıldığı için harici veri seti bağlantısı yoktur; rastgele_tohum=42 parametresiyle kod çalıştırılarak yeniden üretilebilir.

## Çalıştırma Adımları
```bash
python -m pip install -r requirements.txt
python train_model.py
python -m streamlit run app.py
```

## Model Sonuçları ve Çıktılar
| Metrik | Değer |
|---|---|
| MAE (Ortalama Mutlak Hata) | 59,773 TL |
| RMSE (Kök Ortalama Kare Hata) | 76,465 TL |
| R² (Açıklayıcılık Oranı) | 0.9538 |

![Gerçek Fiyat vs Tahmin Edilen Fiyat](outputs/gercek_vs_tahmin.png)

## Sınırlılıklar
1. **Sentetik veri kullanımı:** Model gerçek ilan verisiyle değil, tanımlı formül ve gürültüyle üretilmiş sentetik veriyle eğitilmiştir; gerçek piyasa fiyatlarıyla birebir örtüşmeyebilir.
2. **Eksik araç özellikleri:** Boya, değişen, tramer kaydı, hasar durumu, donanım paketi ve marka/model bilgisi modele dahil edilmemiştir.
3. **Ekonomik ve bölgesel faktörler:** Enflasyon, döviz kuru değişimleri ve şehir/bölge bazlı fiyat farkları hesaba katılmamaktadır.
4. **Arayüz ve eğitim aralığı farkı:** Eğitim verisindeki `km` (10.000–299.999) ve `motor_gucu` (75–219 HP) aralığı ile arayüzdeki sınırlar (0–400.000 km, 60–300 HP) birebir örtüşmemektedir; Random Forest ekstrapolasyon yapamadığı için bu aralık dışındaki girdilerde tahmin uç değerlerde sabitlenir.

## Kullanılan Resmi Kaynaklar
* Streamlit Community Cloud Dokümantasyonu: https://docs.streamlit.io/deploy/streamlit-community-cloud (Erişim Tarihi: 23.12.2026)
* Scikit-learn RandomForestRegressor: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestRegressor.html (Erişim Tarihi: 23.12.2026)
