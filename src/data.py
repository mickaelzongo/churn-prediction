from pathlib import Path

import pandas as pd

RACINE = Path(__file__).resolve().parent.parent
CHEMIN_CSV = RACINE / "data" / "raw" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"


def charger_donnees_brutes() -> pd.DataFrame:
    """Charge le CSV tel quel, sans aucune transformation."""
    return pd.read_csv(CHEMIN_CSV)