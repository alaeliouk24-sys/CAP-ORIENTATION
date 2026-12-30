import re

STOPWORDS = {"les", "des", "une", "pour", "dans", "avec", "est", "que", "qui", "sur", "du", "de", "la", "le", "un", "et"}

def answer_question(question, formations):
    tokens = [t for t in re.findall(r"\w+", question.lower()) if t not in STOPWORDS and len(t) > 2]
    if not tokens:
        return "Veuillez préciser votre question (ex. informatique, santé, commerce)."
    ranked = []
    for f in formations:
        text = " ".join(str(v) for v in f.values()).lower()
        score = sum(1 for token in tokens if token in text)
        if score:
            ranked.append((score, f))
    if not ranked:
        return "Je n'ai pas trouvé de fiche correspondante dans le catalogue local. Essayez avec un autre mot-clé."
    f = sorted(ranked, key=lambda x: x[0], reverse=True)[0][1]
    return (f"{f['nom']} — Domaine : {f['domaine']}. Matières clés : {f['matieres_cles']}. "
            f"Compétences : {f['competences']}. Débouchés : {f['debouches']}. "
            "Consultez les sources officielles pour confirmer les conditions d'accès.")
