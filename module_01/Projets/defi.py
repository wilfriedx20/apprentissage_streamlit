import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "espece" : ["setosa", "setosa", "versicolor", "versicolor", "virginica", "virginica"],
    "petale (cm)" : [1.4, 1.5, 4.7, 4.5, 6.0, 5.8]
})

# Moyenne genrale
mean_gen = df["petale (cm)"].mean().round(2)

# une ligne par espece, avec sa moyenne
moyennes = df.groupby("espece", as_index=False)["petale (cm)"].mean().round(2)

# Ligne dont la moyenne est la plus grande
record = moyennes.loc[moyennes["petale (cm)"].idxmax()]
ecart = record["petale (cm)"] - mean_gen

# Page
st.set_page_config(
    page_title="IrisLab",
    page_icon="🌸",
    layout="centered"
)

st.title("IrisLab : analyse")

st.metric(label="Moyenne genrale", value=mean_gen)

st.metric(f"Record : {record["espece"]}", f"{record["petale (cm)"]} cm", f"{ecart.round(2)} cm")

st.dataframe(moyennes, hide_index=True)