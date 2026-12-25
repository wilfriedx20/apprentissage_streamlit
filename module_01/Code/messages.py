import streamlit as st

# st.code montre du code sans l'executer

st.title("Messages avec Streamlit")
st.success("Données chargées") # Reussite
st.info("150 fleurs disponibles") # Information
st.warning("Modele non chargé") # Attention
st.error("Fichier introuvable") # Erreur
st.code("total = 2 + 3", language="python")