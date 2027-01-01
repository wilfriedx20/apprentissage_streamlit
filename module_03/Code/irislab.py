import pandas as pd
import streamlit as st

st.set_page_config(page_title="IrisLab", page_icon="🌸")
st.title("IrisLab")

if "historique" not in st.session_state:
    st.session_state.historique = []

def vider():
    st.session_state.historique = []

df = pd.DataFrame({"espèce": ["setosa", "versicolor", "virginica"],
                   "pétale (cm)": [1.4, 4.7, 6.0]})
noms = df["espèce"].tolist()
choix = st.multiselect("Espèces affichées", noms, default=noms)
vue = df[df["espèce"].isin(choix)]
st.dataframe(vue, hide_index=True)
st.metric("Espèces", vue["espèce"].nunique())

st.header("Analyser une fleur")
with st.form("analyse"):
    nom = st.text_input("Nom")
    longueur = st.number_input("Longueur du pétale (cm)",
        min_value=0.5, max_value=8.0, value=None, step=0.1)
    envoye = st.form_submit_button("Analyser")

if envoye:
    if not nom.strip() or longueur is None:
        st.error("Renseignez le nom et la longueur.")
    else:
        ecarts = (df["pétale (cm)"] - longueur).abs()
        i = ecarts.idxmin()
        espece = df.loc[i, "espèce"]
        st.session_state.historique.append(
            {"nom": nom.strip(), "pétale (cm)": longueur, "espèce": espece})
        st.success(f"{nom} : {espece} (écart {ecarts[i]:.2f} cm)")

st.header("Historique")
historique = st.session_state.historique
st.metric("Analyses", len(historique))
if historique:
    st.dataframe(pd.DataFrame(historique), hide_index=True)
    st.button("Vider l'historique", on_click=vider)
else:
    st.info("Aucune analyse pour le moment.")