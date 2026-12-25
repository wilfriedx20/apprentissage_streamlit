import streamlit as st

st.set_page_config(
    page_title="IrisLAb",
    page_icon="🌸",
    layout="centered"
)

st.title("IrisLab") # Titre Principal
st.header("Presentation") # Grande partie
st.subheader("Les especes") # Sous Partie
st.markdown("Trois especes **d'iris** :") # Ecriture Markdown
st.markdown("- setosa\n- versicolor\n- virginica") #\n = retour a la ligne (juste du md classique)
st.write("Nombre d'especes :", 3) # plusieurs valeurs acceptees
st.caption("Version 1") # petite note grise