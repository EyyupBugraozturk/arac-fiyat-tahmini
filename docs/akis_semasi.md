# Proje Akış Şeması

Aşağıdaki şema, **İkinci El Araç Fiyat Tahmini** uygulamasının veri üretiminden Streamlit Cloud yayınına kadar olan sürecini göstermektedir.

```mermaid
flowchart TD
    A["Veri Üretimi: train_model.py<br/>800 satır sentetik veri"] --> B["Veri Kaydı<br/>outputs/sentetik_arac_verisi.csv"]
    A --> C["Model Eğitimi<br/>Random Forest Regressor"]
    C --> D["Model Kaydı<br/>outputs/model.pkl"]
    C --> E["Performans Çıktıları<br/>metrikler.csv, metrikler.md, gercek_vs_tahmin.png"]
    D --> F["Streamlit Web Arayüzü<br/>app.py"]
    E --> F
    F --> G["GitHub Deposu<br/>EyyupBugraozturk/arac-fiyat-tahmini"]
    G --> H["Streamlit Community Cloud<br/>Canlı Yayın"]
```
