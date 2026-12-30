"""Génère un jeu synthétique reproductible de 2 000 profils et 15 colonnes."""
from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
n = 2000
labels = ["Informatique", "Santé", "Commerce", "Ingénierie", "Droit", "Lettres"]
bac = ["Sciences mathématiques", "Sciences physiques", "SVT", "Économie", "Lettres"]
interets = ["Sciences et technologies", "Santé", "Commerce et gestion", "Droit et société", "Lettres et langues"]
competences = ["Analyse", "Communication", "Créativité", "Organisation", "Programmation"]
objectifs = ["Développer des logiciels", "Soigner et accompagner", "Gérer une entreprise", "Défendre et conseiller", "Enseigner et communiquer"]
rows = []
for i in range(n):
    b = rng.choice(bac)
    m = float(np.clip(rng.normal(12.5, 3), 5, 20))
    inf = float(np.clip(rng.normal(12, 3.5), 4, 20))
    phy = float(np.clip(rng.normal(12, 3.5), 4, 20))
    fr = float(np.clip(rng.normal(12, 3), 4, 20))
    en = float(np.clip(rng.normal(12, 3), 4, 20))
    eco = float(np.clip(rng.normal(11.5, 3), 4, 20))
    interest = rng.choice(interets)
    skill = rng.choice(competences)
    goal = rng.choice(objectifs)
    # Étiquette synthétique construite par règles pour permettre l'expérimentation.
    if interest == "Santé" or goal == "Soigner et accompagner":
        label = "Santé"
    elif interest == "Commerce et gestion" or goal == "Gérer une entreprise":
        label = "Commerce"
    elif interest == "Droit et société" or goal == "Défendre et conseiller":
        label = "Droit"
    elif interest == "Lettres et langues" or goal == "Enseigner et communiquer":
        label = "Lettres"
    elif inf >= 13 and m >= 12 and goal == "Développer des logiciels":
        label = "Informatique"
    elif phy >= 13 and m >= 12:
        label = "Ingénierie"
    else:
        label = rng.choice(labels)
    rows.append([i+1, b, round(m,2), round(inf,2), round(phy,2), round(fr,2), round(en,2), round(eco,2),
                 interest, skill, goal, round((m+inf+phy+fr+en+eco)/6,2),
                 rng.choice(["Pratique", "Théorique"]), rng.choice(["Locale", "Nationale"]), label])
cols = ["id_profil", "bac", "maths", "informatique", "physique", "francais", "anglais", "economie",
        "centre_interet", "competence", "objectif_professionnel", "moyenne_generale",
        "style_apprentissage", "mobilite", "filiere_cible"]
out = Path(__file__).resolve().parents[1] / "data" / "profils_etudiants.csv"
out.parent.mkdir(exist_ok=True)
pd.DataFrame(rows, columns=cols).to_csv(out, index=False)
print(f"Fichier créé : {out} ({n} profils, {len(cols)} colonnes)")
