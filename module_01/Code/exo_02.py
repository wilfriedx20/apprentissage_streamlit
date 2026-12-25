import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "produits" : ["tomates", "piments", "oignons"],
    "ventes" : [50, 30, 20]
})

st.title("Suivi des ventes")
st.dataframe(df, hide_index=True)
st.metric(label="Total", value=df['ventes'].sum())