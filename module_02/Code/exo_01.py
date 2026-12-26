import streamlit as st

largeur = st.slider("Largeur (cm) :", 0, 10, 3, 0.1)
longueur = st.slider("Longueur (cm) :", 0, 10, 3, 0.1)

surface = round(longueur * largeur, 2)
st.metric("Surface approchée :", f"{surface} cm^2")

if surface > 6 :
    st.warning("Grand petale")
else :
    st.warning("Petit petale")
