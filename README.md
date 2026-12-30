# CAP ORIENTATION — Assistant intelligent d’orientation universitaire

Prototype pédagogique permettant d'explorer un catalogue local de filières, de saisir un profil étudiant et d'obtenir un classement indicatif.

## Technologies
- Python, Streamlit, Pandas
- SQLite pour stocker le catalogue local
- scikit-learn : Random Forest, Decision Tree, KNN et Logistic Regression

## Installation
```bash
python -m venv .venv
# Windows :
.venv\Scripts\activate
# macOS / Linux :
source .venv/bin/activate
pip install -r requirements.txt
```

## Lancer l'application
```bash
streamlit run app.py
```

## Générer les données et entraîner les modèles
```bash
python src/generate_data.py
python src/train_models.py
```
Les métriques sont enregistrées dans `models/comparaison_modeles.csv`.

## Organisation
- `app.py` : interface Streamlit
- `src/recommendation.py` : score pondéré indicatif
- `src/chatbot.py` : recherche lexicale dans le catalogue
- `src/database.py` : initialisation et accès SQLite
- `src/generate_data.py` : génération de 2 000 profils synthétiques
- `src/train_models.py` : entraînement et comparaison des modèles
- `data/` : catalogue et données synthétiques

## Limites importantes
Les profils et les étiquettes sont synthétiques et générés par des règles : ils ne représentent pas une population réelle et ne prouvent pas la qualité d'une orientation réelle. Les scores de modèles obtenus sur ces données sont uniquement expérimentaux. Le moteur de recommandation de l'interface est un score pondéré indicatif distinct des modèles entraînés. Le chatbot effectue une recherche lexicale simple, sans LLM ni index vectoriel. Vérifier les conditions d'accès auprès des établissements et sources officielles.
