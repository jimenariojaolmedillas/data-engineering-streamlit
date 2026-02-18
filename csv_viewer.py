import streamlit as st
import pandas as pd

st.title("Visualizador de CSV")

file = st.file_uploader("Sube un csv", type="csv")

if file:
    df = pd.read_csv(file)
    st.data_editor(df)