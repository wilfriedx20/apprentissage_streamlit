import streamlit as st

compteur = 0 # recree a chaque iteration
if st.button("Ajouter 1"): # True apres chaque clic
    compteur += 1
st.write("Compteur :", compteur)