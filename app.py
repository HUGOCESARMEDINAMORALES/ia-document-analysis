import streamlit as st
import pandas as pd
from processor import process_folder

st.title("📊 Análisis de Documentos con IA")

if st.button("Procesar PDFs"):
    data = process_folder("data")
    df = pd.DataFrame(data)

    st.success("Procesado ✅")
    st.dataframe(df)

    if "nivel_riesgo" in df.columns:
        st.bar_chart(df["nivel_riesgo"].value_counts())