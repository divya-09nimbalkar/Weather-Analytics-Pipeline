import streamlit as st
import pandas as pd
from src.predict import predict

st.title("Weather Analytics Dashboard")

uploaded_file = st.file_uploader("Upload Weather CSV", type="csv")
if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write("Input Data", df)
    preds = predict(df)
    df["predicted_rainfall"] = preds
    st.write("Predictions", df)
