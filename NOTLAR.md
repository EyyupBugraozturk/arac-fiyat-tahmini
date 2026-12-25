# Proje Geliştirme Notları

Bu projede BGP 215 (1) Bulut Bilişim ve Yapay Zeka dersi kapsamında ikinci el araç fiyatı tahmini yapan bir Random Forest Regresyon modeli geliştirip Streamlit arayüzüne dönüştürdüm.

1. İlk aşamada `pip install -r requirements.txt` komutunu çalıştırdığımda bilgisayarımda Python ve pip ortam değişkenlerinde (PATH) tanımlı olmadığı için hata aldım.
2. Python 3.15.3 kurulum yöneticisini indirip kurulum sırasında komut klasörünü PATH'e ekleyerek ve VS Code'u yeniden başlatarak bu sorunu çözdüm.
3. Kütüphane kurulumu sonrasında `streamlit` komutu doğrudan tanınmadığı için uygulamayı `python -m streamlit run app.py` komutuyla çalıştırdım.
4. Arayüzü test ederken model yılına 2005 ve motor gücüne 320 HP girdiğimde kırmızı ünlem uyarısı aldım; bunun `app.py` içinde belirlediğim `min_value` ve `max_value` sınırlarından kaynaklandığını gördüm.
5. Geçerli aralıkta (2008-2025 model, 60-300 HP) deneme yaptığımda modelin 0.9538 R² skoruyla tutarlı tahminler ürettiğini ve çıktı dosyalarının (`outputs/`) eksiksiz oluştuğunu doğruladım.