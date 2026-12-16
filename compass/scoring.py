"""Matrice de scoring des cas d'usage : impact, faisabilité, risque."""
from __future__ import annotations

import pandas as pd

DEFAULT_WEIGHTS = {"impact": 0.4, "faisabilite": 0.3, "risque": 0.3}
SEUIL = 4  # seuil "élevé" sur l'échelle 1-5


def load_use_cases(path: str = "data/use_cases.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["prerequis"] = df["prerequis"].str.split(";")
    return df


def score(df: pd.DataFrame, weights: dict | None = None) -> pd.DataFrame:
    """Score pondéré sur 5. Le risque est inversé : un risque faible rapporte plus."""
    w = weights or DEFAULT_WEIGHTS
    total = sum(w.values())
    out = df.copy()
    out["score"] = (
        w["impact"] * out["impact"]
        + w["faisabilite"] * out["faisabilite"]
        + w["risque"] * (6 - out["risque"])
    ) / total
    out["score"] = out["score"].round(2)
    out["categorie"] = out.apply(categorize, axis=1)
    return out.sort_values("score", ascending=False).reset_index(drop=True)


def categorize(row) -> str:
    if row["impact"] >= SEUIL and row["faisabilite"] >= SEUIL:
        return "Quick win"
    if row["impact"] >= SEUIL:
        return "Pari stratégique"
    if row["faisabilite"] >= SEUIL:
        return "Opportunité"
    return "À différer"
