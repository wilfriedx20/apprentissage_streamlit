import pandas as pd
import streamlit as st

with st.form("fiche"):
    nom = st.text_input("Nom")
    nombre = st.number_input("Nombre de fleurs", 1, 100, 1)
    envoye = st.form_submit_button("Valider", type="primary") # Important pour un formulaire ( Vaut True  si execution)

if envoye :
    if not nom.strip():
        st.error("Le nom est obligatoire.")
    else:
        st.success(f"{nom} : {nombre} fleur(s)")

# Saisie au tableau

with st.form("mesures"):
    sl = st.number_input("Longueur du sépale (cm)", 0.0, 10.0, 0.0)
    sw = st.number_input("Largeur du sépale (cm)", 0.0, 10.0, 0.0)
    pl = st.number_input("Longueur du pétale (cm)", 0.0, 10.0, 0.0)
    pw = st.number_input("Largeur du pétale (cm)", 0.0, 10.0, 0.0)
    envoye = st.form_submit_button("Préparer", type="primary")

if envoye:
    ligne = {"sepal_length": sl, "sepal_width": sw,
             "petal_length": pl, "petal_width": pw}
    erreurs = [nom for nom, v in ligne.items() if v <= 0]
    if erreurs:                      # toutes les erreurs d'un coup
        st.error("Valeurs à corriger : " + ", ".join(erreurs))
    else:
        X = pd.DataFrame([ligne])    # une liste = une ligne
        st.dataframe(X, hide_index=True)