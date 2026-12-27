import pandas as pd
import streamlit as st

with st.form("mesures"):
    sl = st.number_input("Longeur sepal (cm)", 0.0, 10.0, 0.0)
    sw = st.number_input("Largeur sepal (cm)", 0.0, 10.0, 0.0)
    pl = st.number_input("Longeur petal (cm)", 0.0, 10.0, 0.0)
    pw = st.number_input("Largeur petal (cm)", 0.0, 10.0, 0.0)
    envoye = st.form_submit_button("Preparer", type="primary")

if envoye :
    ligne = {"sepal_length":sl, "sepal_width":sw,
             "petal_length":pl, "petal_width":pw}
    erreurs = [nom for nom, v in ligne.items() if v <=0]
    if erreurs:
        st.error("Valeurs à corriger : "+", ".join(erreurs))
    else :
        if pw > pl :
            st.error("Largeur de petale superieur a la longueur")
        else :
            X = pd.DataFrame([ligne])
            st.dataframe(X, hide_index=True)