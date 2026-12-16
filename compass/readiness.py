"""Checklist de prérequis : données, gouvernance, talents, infrastructure."""
from __future__ import annotations

import yaml


def load_checklist(path: str = "data/prerequisites.yaml") -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f)


def readiness_by_dimension(checklist: dict) -> dict[str, float]:
    """Part des prérequis acquis, par dimension (0 à 1)."""
    return {
        dim: sum(i["acquis"] for i in spec["items"]) / len(spec["items"])
        for dim, spec in checklist.items()
    }
