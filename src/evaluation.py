from sklearn.model_selection import StratifiedKFold, cross_validate

METRIQUES = ["accuracy", "precision", "recall", "f1", "roc_auc"]


def evaluer_cv(modele, X, y, nom: str) -> dict:
    """Évalue un modèle par validation croisée stratifiée sur le jeu d'entraînement."""
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    scores = cross_validate(modele, X, y, cv=cv, scoring=METRIQUES)
    resultat = {"modele": nom}
    for m in METRIQUES:
        resultat[m] = scores[f"test_{m}"].mean().round(3)
    return resultat