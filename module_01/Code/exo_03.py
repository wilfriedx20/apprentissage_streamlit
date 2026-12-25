import streamlit as st


st.header("Verification avec message")

nb = 80

st.write("Nombre donné :", nb)
if nb >= 100 :
    st.success("Nombre superieur ou egal a 100")
else :
    st.warning("Nombre inferieur a 100")

nb = 120

st.write("Nombre donné :", nb)
if nb >= 100 :
    st.success("Nombre superieur ou egal a 100")
else :
    st.warning("Nombre inferieur a 100")
