# Proje Akış Şeması

Aşağıdaki şema, **İkinci El Araç Fiyat Tahmini** uygulamasının veri üretiminden Streamlit Cloud yayınına kadar olan sürecini göstermektedir.

```mermaid
flowchart TD
    A[Veri Üretimi: train_model.py\n800 satır sentetik veri] --> B[Veri Kaydı\noutputs/sentetik_arac_verisi.csv]
    A --> C[Model Eğitimi\nRandom Forest Regressor]
    C --> D[Model Kaydı\noutputs/model.pkl]
    C --> E[Performans Çıktıları\nmetrikler.csv, metrikler.md, gercek_vs_tahmin.png]
    D --> F[Streamlit Web Arayüzü\napp.py]
    E --> F
    F --> G[GitHub Deposu\nEyyupBugraozturk/arac-fiyat-tahmini]
    G --> H[Streamlit Community Cloud\nCanlı Yayın]
```