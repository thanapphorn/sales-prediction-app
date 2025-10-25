import streamlit as st
import pandas as pd
import pickle

st.set_page_config(page_title="Sales Prediction App", page_icon="📈")
st.title("📈 Sales Prediction App")
st.write("Predict sales from advertising budgets on YouTube, TikTok, and Instagram.")

# โหลดโมเดล
with open("model-reg-advertising.pkl", "rb") as f:
    model = pickle.load(f)

youtube = st.number_input("YouTube Budget", 0.0, 1000.0, 50.0)
tiktok = st.number_input("TikTok Budget", 0.0, 1000.0, 50.0)
instagram = st.number_input("Instagram Budget", 0.0, 1000.0, 50.0)

if st.button("Predict"):
    X_new = pd.DataFrame({"youtube": [youtube], "tiktok": [tiktok], "instagram": [instagram]})
    prediction = model.predict(X_new)[0]
    st.success(f"Estimated Sales: {prediction:.2f}")
