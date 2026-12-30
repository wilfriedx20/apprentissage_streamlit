import streamlit as st

def effacer():
    st.session_state.prenom = ""

st.text_input("Prénom", key="prenom")
st.button("Effacer", on_click=effacer)   # sans parenthèses !
st.write("Bonjour", st.session_state.prenom)