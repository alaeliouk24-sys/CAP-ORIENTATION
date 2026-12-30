"""Entraînement et comparaison de modèles sur le jeu synthétique."""
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
import joblib

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "profils_etudiants.csv"
OUT = ROOT / "models"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
target = "filiere_cible"
X = df.drop(columns=[target, "id_profil"])
y = df[target]
cat_cols = X.select_dtypes(include="object").columns.tolist()
num_cols = X.select_dtypes(exclude="object").columns.tolist()
prep = ColumnTransformer([
    ("num", SimpleImputer(strategy="median"), num_cols),
    ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                      ("onehot", OneHotEncoder(handle_unknown="ignore"))]), cat_cols)
])
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y
)
models = {
    "Random Forest": RandomForestClassifier(n_estimators=300, random_state=42, class_weight="balanced"),
    "Decision Tree": DecisionTreeClassifier(max_depth=8, random_state=42, class_weight="balanced"),
    "KNN": KNeighborsClassifier(n_neighbors=9),
    "Logistic Regression": LogisticRegression(max_iter=1500)
}
rows = []
for name, estimator in models.items():
    pipe = Pipeline([("prep", prep), ("model", estimator)])
    pipe.fit(X_train, y_train)
    pred = pipe.predict(X_test)
    rows.append({
        "modele": name,
        "accuracy": accuracy_score(y_test, pred),
        "precision_macro": precision_score(y_test, pred, average="macro", zero_division=0),
        "recall_macro": recall_score(y_test, pred, average="macro", zero_division=0),
        "f1_macro": f1_score(y_test, pred, average="macro", zero_division=0)
    })
    joblib.dump(pipe, OUT / (name.lower().replace(" ", "_") + ".joblib"))
    print(f"\n{name}\n", classification_report(y_test, pred, zero_division=0))
pd.DataFrame(rows).to_csv(OUT / "comparaison_modeles.csv", index=False)
print(pd.DataFrame(rows).to_string(index=False))
