import streamlit as st
import pandas as pd

st.title("Visualizador de CSV")

file = st.file_uploader("Sube un csv", type="csv")

if file:
    df = pd.read_csv(file)
    page_size = st.selectbox("Filas por página", [10, 25, 50, 100], index=0)
    total_rows = len(df)
    total_pages = (total_rows - 1) // page_size + 1
    page = st.number_input("Página", min_value=1, max_value=total_pages, value=1, step=1)
    start_idx = (page - 1) * page_size
    end_idx = start_idx + page_size
    st.write(f"Mostrando filas {start_idx+1} a {min(end_idx, total_rows)} de {total_rows}")
    st.data_editor(df.iloc[start_idx:end_idx])