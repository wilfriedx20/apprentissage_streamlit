import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Carnet",
    page_icon="📒",
    layout="centered"
)
st.title("Carnet de dépenses")
st.header("Le besoin")
st.markdown("Un étudiant veut explorer ses dépenses à partir d’un " \
"fichier CSV et vérifier si une nouvelle dépense tient dans son budget")

#df = pd.read_csv("depenses.csv")
fichier = st.file_uploader("Depenses (CSV)", type="csv")
cols = ["libelle", "categorie", "montant"]

if fichier is not None :
    df = pd.read_csv(fichier)
    manquants = [c for c in cols  if c not in df.columns]
    if manquants :
        st.error(f"{cols} manquants dans les colonnes.")
    else :
        df = df[cols]
        st.caption(f"{len(df)} lignes, {len(df.columns)} colonnes")
        st.dataframe(df, hide_index=True)

        cats = df["categorie"].unique()
        libelles = df["libelle"].unique()

        choix = st.multiselect("Categorie", cats, 
                            default=None, placeholder="Choisir une categorie...")

        if choix :
            st.dataframe(df[df["categorie"].isin(choix)], hide_index=True)

        total = df["montant"].sum()
        st.metric(label="Total depenses", value=total)

        budget = st.number_input("Budget du mois", total, 30000, None, 100)

        with st.form("simulation"):
            libelle = st.selectbox("Libelle", libelles, placeholder="Choisir un libelle...")
            montant = st.slider("Montant", 100, 15000, None, 50)
            categorie = st.selectbox("Categorie", cats, placeholder="Choisir une categorie...")
            envoye = st.form_submit_button("Simuler", type="primary")
        if envoye :
            if not libelle.strip() or montant is None or not categorie.strip():
                st.error("Données faussées.")
            else :
                if montant > budget or montant < 100:
                    st.error("Montant superieur au budget | Montant incorrect.")
                else :
                    st.write(f"Reste : {budget - (total + montant)}")


else :
    st.warning("Fichier en attente.")





