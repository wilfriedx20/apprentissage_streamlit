import streamlit as st

espece = st.selectbox("Espece", ["setosa", "versicolor", "virginica"],
                      index=None, placeholder="Choisir...")

unite = st.radio("Unite", ["cm", "mm"], horizontal=True)

details = st.checkbox("Voir le detail", help="Affiche les valeurs brutes")

if espece is None :
    st.info("Choisissez une espece")
    st.stop() # arrete ici cette execution

longueurs = {"setosa":1.4, "versicolor": 4.7, "virginica": 6.0}

valeur = longueurs[espece] * (10 if unite == "mm" else 1)

st.metric("Petale", f"{valeur:.1f} {unite}")

if details :
    st.write(longueurs)