"""Interface Streamlit (TP5) : elle appelle l'API, jamais le modèle.

Lancer, API déjà démarrée dans un autre terminal : streamlit run ui/app.py
"""
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # pour importer ui.client

import httpx
import pandas as pd
import streamlit as st

from ui import client

st.set_page_config(page_title="Analyse de sentiment")
st.title("Analyse de sentiment des avis")
st.text("Analysez un avis ou posez une question sur les cours TP6 et TP7.")

session = client.creer_session()
etat = client.sante(session)
if etat.ok:
    st.caption(f"API prête : {etat.message}")
else:
    st.error(etat.message)

onglet_avis, onglet_lot, onglet_rag = st.tabs(["Un avis", "Un fichier d'avis", "Assistant du cours"])

with onglet_avis:
    texte = st.text_area("Avis client")
    if st.button("Analyser"):
        reponse = client.predire(session, texte)
        if reponse.ok and reponse.label is not None and reponse.score is not None:
            st.metric(client.VERDICTS[reponse.label], f"{reponse.score:.0%}")
            if reponse.label == "INDETERMINE":
                st.info("La confiance est sous le seuil d'abstention : un humain doit trancher.")
        elif reponse.message == client.REFUS:
            st.warning(reponse.message)
        else:
            st.error(reponse.message)

with onglet_lot:
    fichier = st.file_uploader("Fichier CSV avec une colonne text", type="csv")
    if fichier is not None:
        avis = pd.read_csv(fichier)
        if "text" not in avis.columns:
            st.error("Colonne text absente du fichier.")
        else:
            reponses = client.predire_lot(session, avis["text"].astype(str).tolist())
            avis["verdict"] = [client.VERDICTS[r.label] if r.ok and r.label else r.message for r in reponses]
            avis["confiance"] = [r.score for r in reponses]
            st.dataframe(avis, use_container_width=True)
            st.write(client.resumer(reponses))
            st.download_button("Télécharger les résultats", avis.to_csv(index=False),
                               file_name="resultats.csv", mime="text/csv")

with onglet_rag:
    st.subheader("Question sur le cours")
    question = st.text_input("Posez une question TP6 ou TP7")
    if st.button("Demander", key="rag_question") and question.strip():
        try:
            reponse = httpx.post(
                "http://api:8000/v1/rag/ask" if os.getenv("API_URL") == "http://api:8000"
                else f"{client.API_URL}/v1/rag/ask",
                json={"question": question, "k": 4},
                timeout=180,
            )
            reponse.raise_for_status()
            corps = reponse.json()
            reponse_rag = corps["answer"]
            st.write(reponse_rag["reponse"])
            st.caption(
                f"Confiance : {reponse_rag['confiance']:.0%} | "
                f"Hors corpus : {'oui' if reponse_rag['hors_corpus'] else 'non'}"
            )
            if corps["sources"]:
                st.write("Sources")
                for source in corps["sources"]:
                    st.write(f"{source['source']} - {source['section']} ({source['score']:.2f})")
        except httpx.HTTPError as exc:
            st.error(f"Assistant RAG indisponible : {exc}")
