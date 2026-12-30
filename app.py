import streamlit as st
import pandas as pd
from src.database import init_db, load_formations, search_formations
from src.recommendation import recommend_formations
from src.chatbot import answer_question

st.set_page_config(page_title="CAP ORIENTATION", page_icon="🎓", layout="wide")
init_db()

st.title("🎓 CAP ORIENTATION")
st.caption("Assistant intelligent d’orientation universitaire — prototype pédagogique")
st.info("Les recommandations sont indicatives. Vérifiez toujours les conditions auprès des établissements.")

formations = load_formations()
page = st.sidebar.radio("Navigation", ["Accueil", "Mon profil", "Chatbot", "Catalogue", "À propos"])

if page == "Accueil":
    st.header("Bienvenue")
    st.write("Explorez des filières à partir de votre profil scolaire, de vos intérêts et de votre objectif professionnel.")
    st.write("Utilisez **Mon profil** pour obtenir un classement indicatif, ou **Catalogue** pour parcourir les formations.")
elif page == "Mon profil":
    st.header("Votre profil étudiant")
    c1, c2 = st.columns(2)
    with c1:
        bac = st.selectbox("Baccalauréat", ["Sciences mathématiques", "Sciences physiques", "SVT", "Économie", "Lettres", "Autre"])
        moyenne = st.slider("Moyenne générale", 0.0, 20.0, 14.0, 0.25)
        maths = st.slider("Note de mathématiques", 0.0, 20.0, 12.0, 0.25)
        informatique = st.slider("Note d'informatique", 0.0, 20.0, 14.0, 0.25)
        physique = st.slider("Note de physique", 0.0, 20.0, 13.0, 0.25)
    with c2:
        francais = st.slider("Note de français", 0.0, 20.0, 13.0, 0.25)
        anglais = st.slider("Note d'anglais", 0.0, 20.0, 14.0, 0.25)
        economie = st.slider("Note d'économie", 0.0, 20.0, 12.0, 0.25)
        interet = st.selectbox("Centre d'intérêt", ["Sciences et technologies", "Santé", "Commerce et gestion", "Droit et société", "Lettres et langues"])
        competence = st.selectbox("Compétence principale", ["Analyse", "Communication", "Créativité", "Organisation", "Programmation"])
        objectif = st.selectbox("Objectif professionnel", ["Développer des logiciels", "Soigner et accompagner", "Gérer une entreprise", "Défendre et conseiller", "Enseigner et communiquer"])
    profile = dict(bac=bac, moyenne=moyenne, maths=maths, informatique=informatique,
                   physique=physique, francais=francais, anglais=anglais, economie=economie,
                   interet=interet, competence=competence, objectif=objectif)
    if st.button("Obtenir mes recommandations", type="primary"):
        results = recommend_formations(profile, formations)
        st.subheader("Filières recommandées")
        for i, item in enumerate(results, 1):
            st.markdown(f"**{i}. {item['nom']} — {item['score']} %**")
            st.write(item["explication"])
            st.progress(min(item["score"], 100) / 100)
elif page == "Chatbot":
    st.header("Assistant catalogue")
    question = st.text_input("Posez une question sur une filière", placeholder="Ex. Quelles filières en informatique ?")
    if st.button("Envoyer") and question.strip():
        st.write(answer_question(question, formations))
elif page == "Catalogue":
    st.header("Catalogue des filières")
    q = st.text_input("Rechercher une filière ou un domaine")
    result = search_formations(q) if q.strip() else formations
    st.dataframe(pd.DataFrame(result), use_container_width=True, hide_index=True)
elif page == "À propos":
    st.header("À propos du prototype")
    st.write("CAP ORIENTATION aide à explorer un catalogue local de filières à partir d'un profil étudiant.")
    st.write("Technologies : Python, Streamlit, Pandas, SQLite et scikit-learn.")
    st.write("Le chatbot utilise une recherche lexicale simple. Cette version ne contient ni grand modèle de langage ni index vectoriel.")
