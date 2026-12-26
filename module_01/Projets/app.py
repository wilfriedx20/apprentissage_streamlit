import streamlit as st
import pandas as pd

# Page
st.set_page_config(
    page_title="IrisLab",
    page_icon="🌸",
    layout="centered"
)

# Contenu

st.title("IrisLab")
st.markdown("Explorer les mesures de fleurs d'iris.")
st.info("Version 1 : données d'exemple")
st.header("Apercu")

df = pd.DataFrame({
    "espece" : ["setosa", "versicolor", "virgininca"],
    "petale (cm)" : [1.4, 4.7, 6]
})

st.dataframe(df, hide_index=True)

st.metric(label="Especes", value=df["espece"].nunique())