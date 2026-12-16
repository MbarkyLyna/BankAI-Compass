"""Feuille de route de déploiement en 3 phases."""
from __future__ import annotations

import pandas as pd
import yaml

BASE_PHASE = {"Quick win": 1, "Opportunité": 2, "Pari stratégique": 2, "À différer": 3}
SEUIL_PREREQUIS = 0.5


def load_phases(path: str = "data/roadmap.yaml") -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)["phases"]


def assign_phases(scored: pd.DataFrame, readiness: dict[str, float]) -> pd.DataFrame:
    """Phase de base selon la catégorie ; décalée d'une phase si un prérequis
    requis est sous le seuil de maturité."""
    out = scored.copy()
    phases, blocages = [], []
    for _, row in out.iterrows():
        faibles = [d for d in row["prerequis"] if readiness.get(d, 0) < SEUIL_PREREQUIS]
        phase = BASE_PHASE[row["categorie"]]
        if faibles:
            phase = min(3, phase + 1)
        phases.append(phase)
        blocages.append(", ".join(faibles))
    out["phase"] = phases
    out["prerequis_a_renforcer"] = blocages
    return out.sort_values(["phase", "score"], ascending=[True, False]).reset_index(drop=True)
