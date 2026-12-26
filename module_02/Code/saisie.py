import streamlit as st

nom = st.text_input("Nom de la fleur", placeholder="Ex. : Fleur A")

longueur = st.number_input("Longueur du petale (cm)", 
                           min_value=0.5, max_value=8.0, value=4.0, step=0.1)

largeur = st.slider("Largeur du petale (cm)", 0.1, 2.5, 1.0, 0.1)

if nom.strip() : # ignore un texte vide ou d'espaces
    st.success(f"{nom} : {longueur:.1f} x {largeur:.1f} cm")
else :
    st.info("Saisissez un nom")