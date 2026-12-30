import streamlit as st

if "compteur" not in st.session_state :
   st.session_state.compteur = 0 

if st.button("Ajouter 1") :
   st.session_state.compteur += 1 

if st.button("Retirer 1") :
   st.session_state.compteur += -1

if st.button("Remettre à 0") :
   st.session_state.compteur -= st.session_state.compteur

if st.session_state.compteur >= 0 :
    st.metric(label="Compteur", value=st.session_state.compteur)
else :
   st.warning("Compteur negatif")
   st.session_state.compteur = 0