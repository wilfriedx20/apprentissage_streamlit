import pandas as pd
import streamlit as st

fichier = st.file_uploader("Fichier (CSV)", type="csv")

if fichier is not None :
    df = pd.read_csv(fichier)
    st.caption(f"{len(df)} lignes, {len(df.columns)} colonnes")
    st.dataframe(df)