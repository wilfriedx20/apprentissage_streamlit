import pandas as pd
import streamlit as st

df = pd.DataFrame({
    "espece" : ["setosa", "versicolor", "virginica"],
    "petale (cm)" :[1.4, 4.7, 6.0]
})

noms = df["espece"].tolist()

st.set_page_config(
    page_title="IrisLab",
    page_icon="🌸",
    layout="centered"
)

st.title("IrisLab")

choix = st.multiselect("Especes presentes", noms, placeholder="Choisir...")

if choix :
    st.dataframe(df[df["espece"].isin(choix)], hide_index=True)
else :
    st.warning("Choisissez une espece.")

st.metric(label="Especes uniques", value=df["espece"].nunique())

st.header("Analyser une fleur")

with st.form("analyse") :
    nom = st.text_input("Nom", placeholder="Entrez un nom...")
    longueur = st.number_input("Longueur petale (cm)", 0.1, 10.0, None, 0.1)
    envoye = st.form_submit_button("Analyser", type="primary")

if envoye:
    if not nom.strip() or longueur is None :
        st.error("Renseignez le nom et|ou la longueur.")
    else :
        ecarts = (df["petale (cm)"] - longueur).abs()
        i = ecarts.idxmin()
        st.success(f"{nom} : espece la plus proche, " f"{df.loc[i, "espece"]} (ecart {ecarts[i]:.2f} cm)")