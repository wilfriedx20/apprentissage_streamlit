import streamlit as st
import pandas as pd

df = pd.DataFrame({
    "espece" : ["setosa", "versicolor", "virginica"],
    "petale (cm)" : [1.4, 4.7, 6.0]
})

noms = df["espece"].tolist()

choix = st.multiselect("Espece(s)",noms, default=noms)

if choix :
    st.dataframe(df[df["espece"].isin(choix)], hide_index=True)
else :  
    st.warning("Veuillez choisir au moins une espece")


