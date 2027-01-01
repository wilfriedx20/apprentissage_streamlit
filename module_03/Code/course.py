import streamlit as st

if "courses" not in st.session_state :
    st.session_state.courses = []

def ajouter() :
    article = st.session_state.article.strip()
    if article :
        st.session_state.courses.append(article)
        st.session_state.article = ""

def vider() :
    st.session_state.courses = []

st.text_input("Article", key="article")
st.button("Ajouter", on_click=ajouter)
st.button("Vider la liste", on_click=vider)
for a in st.session_state.courses :
    st.write("-", a)
