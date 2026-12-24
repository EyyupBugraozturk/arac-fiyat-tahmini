import os
import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def veri_uret(n_ornek: int = 800, rastgele_tohum: int = 42) -> pd.DataFrame:
    """
    Gerçek kişi/kurum verisi kullanmamak için kurallara uygun sentetik
    ikinci el araç veri seti üretir.
    """
    rng = np.random.default_rng(rastgele_tohum)

    yil = rng.integers(2008, 2026, size=n_ornek)
    km = rng.integers(10_000, 300_000, size=n_ornek)
    motor_gucu = rng.integers(75, 220, size=n_ornek)  # beygir (HP)
    yakit = rng.choice(["Benzin", "Dizel", "LPG", "Hibrit"], size=n_ornek, p=[0.35, 0.35, 0.15, 0.15])
    vites = rng.choice(["Manuel", "Otomatik"], size=n_ornek, p=[0.45, 0.55])

    # Temel fiyat formülü (gerçek piyasa mantığına yakın)
    fiyat = (
        350_000
        + (yil - 2008) * 55_000      # Her yeni model yılı fiyatı artırır
        - (km / 1000) * 1_600        # Her 1.000 km fiyatı düşürür
        + motor_gucu * 2_200         # Motor gücü arttıkça fiyat artar
    )

    # Kategorik etkiler
    yakit_etkisi = {"Benzin": 0, "Dizel": 35_000, "LPG": -25_000, "Hibrit": 110_000}
    vites_etkisi = {"Manuel": 0, "Otomatik": 85_000}
    fiyat += np.array([yakit_etkisi[y] for y in yakit])
    fiyat += np.array([vites_etkisi[v] for v in vites])

    # Piyasadaki rastgele dalgalanma (gürültü)
    gurultu = rng.normal(0, 45_000, size=n_ornek)
    fiyat = np.clip(fiyat + gurultu, 220_000, 2_500_000).round(-3)

    df = pd.DataFrame({
        "yil": yil,
        "km": km,
        "motor_gucu": motor_gucu,
        "yakit": yakit,
        "vites": vites,
        "fiyat_tl": fiyat,
    })
    return df


def model_egit_ve_degerlendir(df: pd.DataFrame, outputs_dir: str = "outputs") -> dict:
    """
    Veriyi eğitim/test olarak böler, RandomForestRegressor modelini eğitir,
    metrikleri ve eğitilmiş modeli outputs/ klasörüne kaydeder.
    """
    os.makedirs(outputs_dir, exist_ok=True)

    # Girdi (X) ve hedef (y) sütunlarını ayır
    X = df[["yil", "km", "motor_gucu", "yakit", "vites"]]
    y = df["fiyat_tl"]

    # %80 eğitim, %20 test
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Kategorik (yazı) sütunları sayıya çevirmek için OneHotEncoder
    kategorik = ["yakit", "vites"]
    sayisal = ["yil", "km", "motor_gucu"]

    on_isleme = ColumnTransformer(
        transformers=[
            ("kat", OneHotEncoder(handle_unknown="ignore"), kategorik),
            ("say", "passthrough", sayisal),
        ]
    )

    # Ön işleme + Model tek bir Pipeline içinde
    model = Pipeline(steps=[
        ("on_isleme", on_isleme),
        ("regresor", RandomForestRegressor(n_estimators=150, random_state=42)),
    ])

    model.fit(X_train, y_train)
    tahminler = model.predict(X_test)

    # Regresyon metrikleri (sadece tek skor değil, 3 temel metrik)
    mae = mean_absolute_error(y_test, tahminler)
    rmse = np.sqrt(mean_squared_error(y_test, tahminler))
    r2 = r2_score(y_test, tahminler)

    # Metrik tablosunu CSV ve MD olarak kaydet
    metrik_df = pd.DataFrame([
        {"Metrik": "MAE (Ortalama Mutlak Hata)", "Deger": f"{mae:,.0f} TL"},
        {"Metrik": "RMSE (Kök Ortalama Kare Hata)", "Deger": f"{rmse:,.0f} TL"},
        {"Metrik": "R² (Açıklayıcılık Oranı)", "Deger": f"{r2:.4f}"},
    ])
    metrik_df.to_csv(os.path.join(outputs_dir, "metrikler.csv"), index=False, encoding="utf-8-sig")

    with open(os.path.join(outputs_dir, "metrikler.md"), "w", encoding="utf-8") as f:
        f.write("# Model Değerlendirme Metrikleri\n\n")
        f.write("| Metrik | Değer |\n|---|---|\n")
        for _, row in metrik_df.iterrows():
            f.write(f"| {row['Metrik']} | {row['Deger']} |\n")

    # Modeli ve örnek veri setini kaydet
    joblib.dump(model, os.path.join(outputs_dir, "model.pkl"))
    df.to_csv(os.path.join(outputs_dir, "sentetik_arac_verisi.csv"), index=False, encoding="utf-8-sig")

    return {"y_test": y_test, "tahminler": tahminler, "mae": mae, "rmse": rmse, "r2": r2}


def grafik_kaydet(y_test, tahminler, outputs_dir: str = "outputs") -> None:
    """
    Gerçek fiyat ile modelin tahmin ettiği fiyatı karşılaştıran grafiği PNG kaydeder.
    """
    os.makedirs(outputs_dir, exist_ok=True)

    plt.figure(figsize=(7, 5))
    plt.scatter(y_test, tahminler, alpha=0.6, edgecolors="k", linewidths=0.3)
    min_d = min(y_test.min(), tahminler.min())
    max_d = max(y_test.max(), tahminler.max())
    plt.plot([min_d, max_d], [min_d, max_d], "r--", label="İdeal Tahmin (Gerçek = Tahmin)")

    plt.title("Gerçek Fiyat vs Tahmin Edilen Fiyat")
    plt.xlabel("Gerçek Fiyat (TL)")
    plt.ylabel("Tahmin Edilen Fiyat (TL)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(outputs_dir, "gercek_vs_tahmin.png"), dpi=150)
    plt.close()


if __name__ == "__main__":
    veri = veri_uret()
    sonuclar = model_egit_ve_degerlendir(veri)
    grafik_kaydet(sonuclar["y_test"], sonuclar["tahminler"])
    print(f"Tamamlandı! MAE: {sonuclar['mae']:,.0f} TL | RMSE: {sonuclar['rmse']:,.0f} TL | R2: {sonuclar['r2']:.4f}")