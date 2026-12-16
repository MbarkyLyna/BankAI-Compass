import pandas as pd

from compass.readiness import load_checklist, readiness_by_dimension
from compass.roadmap import assign_phases
from compass.scoring import categorize, load_use_cases, score


def test_score_range_and_order():
    s = score(load_use_cases())
    assert s["score"].between(1, 5).all()
    assert s["score"].is_monotonic_decreasing


def test_low_risk_scores_higher():
    base = pd.DataFrame([
        {"id": "A", "impact": 3, "faisabilite": 3, "risque": 1, "prerequis": ["data"]},
        {"id": "B", "impact": 3, "faisabilite": 3, "risque": 5, "prerequis": ["data"]},
    ])
    s = score(base).set_index("id")
    assert s.loc["A", "score"] > s.loc["B", "score"]


def test_categories():
    assert categorize({"impact": 5, "faisabilite": 4}) == "Quick win"
    assert categorize({"impact": 5, "faisabilite": 2}) == "Pari stratégique"
    assert categorize({"impact": 2, "faisabilite": 5}) == "Opportunité"
    assert categorize({"impact": 2, "faisabilite": 2}) == "À différer"


def test_readiness_between_0_and_1():
    r = readiness_by_dimension(load_checklist())
    assert set(r) == {"data", "gouvernance", "talents", "infrastructure"}
    assert all(0 <= v <= 1 for v in r.values())


def test_weak_prerequisite_delays_phase():
    s = score(load_use_cases())
    ok = assign_phases(s, {"data": 1, "gouvernance": 1, "talents": 1, "infrastructure": 1})
    ko = assign_phases(s, {"data": 0, "gouvernance": 0, "talents": 0, "infrastructure": 0})
    assert ok["phase"].mean() < ko["phase"].mean()
    assert set(ok["phase"]) <= {1, 2, 3}
