import pandas as pd
import streamlit as st


# 2. Page
st.set_page_config(
    page_title="BiblioStat",
    page_icon="🚀",
    layout="centered"
)

st.title("BiblioStat")
st.header("Accueil")

st.markdown("**Bilan d'une bibliotheque de quartier**")
st.caption("Données fictivees")

# 3. Preparation données
df = pd.DataFrame({
    "titre" : ["Le Jardin secret", "Python facile", "Les Etoiles", "Contes du soir", "Atlas du monde", "Le Voyage"],
    "genre" : ["roman", "informatique", "sciences", "jeunesse", "sciences", "roman"],
    "mois_dernier" : [12, 9, 11, 15, 5,  10],
    "ce_mois" : [18, 14, 7, 21, 0, 11]
})

# tableau interactif
st.dataframe(df, hide_index=True)

# Total emprunt du mois par genre
total = df.groupby("genre", as_index=False)["ce_mois"].sum()
st.table(total) # tableau statique

# Toatl du mois avec variation
total_mois = df["ce_mois"].sum()
var_mois = df["mois_dernier"].sum() - total_mois

st.metric(f"Total du mois : {total_mois}", f"{var_mois}")

# livre le plus emprunte
total = df.groupby("titre", as_index=False)[["ce_mois", "mois_dernier"]].sum()
best = total.loc[total["ce_mois"].idxmax()]
st.metric(f"Livre le plus emprunté : {best["titre"]}", f"{best["ce_mois"]}", f"{best["ce_mois"] - best["mois_dernier"]}")

st.metric(label="Nombre de genres", value=df["genre"].nunique())

# 4. Informer l'utilisateur

st.info("Periode : mois dernier - ce mois")

if df["ce_mois"].sum() > df["mois_dernier"].sum() :
    st.success("Total en progression")
else :
    st.warning("Total en chute")

st.markdown("Ligne de code qui calcul le total :")
st.code("total = df['ce_mois'].sum()", language="python")

st.write("Fonction help sur **st.metric** :")
st.help(st.metric)