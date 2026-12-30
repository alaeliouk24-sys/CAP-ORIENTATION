def _contains(text, words):
    text = str(text).lower()
    return any(word.lower() in text for word in words)

def recommend_formations(profile, formations):
    """Score indicatif inspiré des pondérations présentées dans le support."""
    m = profile["maths"]
    info = profile["informatique"]
    phy = profile["physique"]
    fr = profile["francais"]
    en = profile["anglais"]
    eco = profile["economie"]
    moyenne = profile["moyenne"]

    scores = []
    for f in formations:
        domaines = f["matieres_cles"].lower()
        score = 0.0
        if "math" in domaines or "stat" in domaines:
            score += m * 0.24
        if "informatique" in domaines or "programmation" in domaines or "logique" in domaines:
            score += info * 0.22
        if "physique" in domaines or "technologie" in domaines:
            score += phy * 0.20
        if "français" in domaines or "argumentation" in domaines or "expression" in domaines:
            score += fr * 0.16
        if "économie" in domaines or "gestion" in domaines:
            score += eco * 0.16
        if "langue" in domaines or "communication" in domaines:
            score += ((fr + en) / 2) * 0.12
        if "biologie" in domaines or "chimie" in domaines:
            score += ((phy + moyenne) / 2) * 0.12

        if _contains(f["domaine"], [profile["interet"]]) or _contains(profile["interet"], [f["categorie"]]):
            score += 3
        if _contains(f["competences"], [profile["competence"]]):
            score += 2
        if _contains(f["debouches"], [profile["objectif"]]):
            score += 2
        if profile["bac"] in f["bacs_compatibles"] or "Tous" in f["bacs_compatibles"]:
            score += 2
        score += moyenne * 0.10
        scores.append((f, score))

    maximum = max((s for _, s in scores), default=1) or 1
    results = []
    for f, score in sorted(scores, key=lambda x: x[1], reverse=True)[:5]:
        pct = round(score / maximum * 100)
        results.append({
            "nom": f["nom"],
            "score": pct,
            "explication": f"Domaines clés : {f['matieres_cles']}. Score relatif calculé à partir des notes et des préférences saisies."
        })
    return results
