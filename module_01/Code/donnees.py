import streamlit as st
import pandas as pd

# st.dataframe : tableau interactif(tri, defilement), adapte a l'exploration
# st.table : tableau statique, adapte petit recap
# st.metric : met en avant un chiffre clé, variation facultative `delta`

# Dictionnaire : cle = colonne
df = pd.DataFrame({
    "espece": ["setosa", "versicolor", "virginica"],
    "petale (cm)": [1.4, 4.7, 6.0]
})

st.title("Données et métriques")
st.dataframe(df, hide_index=True) # masque les nums de ligne
st.metric(label="Fleurs observées", value=150, delta="+10")
st.table(df.head(2))
