from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
CHEMIN_CSV = RACINE / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"


def charger_donnees_brutes() -> pd.DataFrame:
    """Charge le CSV tel quel, sans aucune transformation."""
    return pd.read_csv(CHEMIN_CSV)


def nettoyer(df: pd.DataFrame) -> pd.DataFrame:
    """Corrections qui ne dépendent pas des données d'entraînement."""
    df = df.copy()
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    # Clients avec 0 mois d'ancienneté : ils n'ont encore rien payé
    df.loc[df["tenure"] == 0, "TotalCharges"] = 0.0
    df["Churn"] = (df["Churn"] == "Yes").astype(int)
    df = df.drop(columns=["customerID"])
    return df