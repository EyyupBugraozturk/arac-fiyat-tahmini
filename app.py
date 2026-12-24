import os
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="İkinci El Araç Fiyat Tahmini",
    page_icon="🚗",
    layout="centered",
)

MODEL_YOLU = os.path.join("outputs", "model.pkl")
METRIK_YOLU = os.path.join("outputs", "metrikler.csv")
GRAFIK_YOLU = os.path.join("outputs", "gercek_vs_tahmin.png")


@st.cache_resource
def model_yukle():
    """Eğitilmiş modeli bir kez belleğe yükler."""
    return joblib.load(MODEL_YOLU)
# @st.cache_resource: Model dosyasını (outputs/model.pkl) her buton tıklamasında tekrar okumak yerine bir kez belleğe alır; uygulama hızlı çalışır.


def fiyat_tahmin_et(model, yil, km, motor_gucu, yakit, vites) -> float:
    """Kullanıcı girdilerini DataFrame'e çevirip modelden tahmin alır."""
    girdi = pd.DataFrame([{
        "yil": yil,
        "km": km,
        "motor_gucu": motor_gucu,
        "yakit": yakit,
        "vites": vites,
    }])
    return float(model.predict(girdi)[0])


def main():
    st.title("🚗 İkinci El Araç Fiyat Tahmini")
    st.write(
        "Bu uygulama, sentetik veriyle eğitilmiş bir **Random Forest Regresyon** modeli "
        "kullanarak araç özelliklerine göre tahmini piyasa fiyatını hesaplar."
    )

    if not os.path.exists(MODEL_YOLU):
        st.error("Model dosyası bulunamadı. Önce `python train_model.py` komutunu çalıştırın.")
        st.stop()

    model = model_yukle()

    st.subheader("Araç Bilgilerini Girin")
    with st.form("tahmin_formu"):
        col1, col2 = st.columns(2)
        with col1:
            yil = st.number_input("Model Yılı", min_value=2008, max_value=2025, value=2018, step=1)
            km = st.number_input("Kilometre", min_value=0, max_value=400_000, value=95_000, step=5_000)
            motor_gucu = st.number_input("Motor Gücü (HP)", min_value=60, max_value=300, value=120, step=5)
        with col2:
            yakit = st.selectbox("Yakıt Tipi", ["Benzin", "Dizel", "LPG", "Hibrit"])
            vites = st.selectbox("Vites Tipi", ["Manuel", "Otomatik"])

        gonder = st.form_submit_button("Fiyat Tahmin Et")
        # st.form: Kullanıcı tüm alanları doldurup "Fiyat Tahmin Et" butonuna bastığında tek seferde tahmin yapar.

    if gonder:
        tahmin = fiyat_tahmin_et(model, yil, km, motor_gucu, yakit, vites)
        st.success(f"### Tahmini Fiyat: **{tahmin:,.0f} TL**")
        st.caption(
            f"Girdi özeti: {yil} model • {km:,} km • {motor_gucu} HP • {yakit} • {vites}"
        )
        st.info(
            "Not: Tahmin yalnızca sentetik veri setiyle eğitilmiş eğitim amaçlı bir model çıktısıdır; "
            "boya/değişen/tramer ve bölgesel piyasa farkları dahil değildir."
        )

    st.divider()
    st.subheader("Model Performansı")
    if os.path.exists(METRIK_YOLU):
        st.table(pd.read_csv(METRIK_YOLU))
    if os.path.exists(GRAFIK_YOLU):
        st.image(GRAFIK_YOLU, caption="Gerçek Fiyat vs Tahmin Edilen Fiyat")


if __name__ == "__main__":
    main()