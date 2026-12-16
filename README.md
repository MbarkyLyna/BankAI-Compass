# BankAI Compass

**An AI adoption framework for banks:** prioritize use cases, assess readiness, and plan the rollout.

An interactive Streamlit application and a Python decision engine, driven by simple configuration files (CSV / YAML).

## A three-part approach

| Part | Question addressed | Deliverable |
|---|---|---|
| **1. Prioritization** | Where do we start? | Use case scoring matrix based on **impact**, **feasibility** and **risk**, with categorization (Quick win, Strategic bet, Opportunity, Defer) |
| **2. Prerequisites** | Are we ready? | Checklist across four dimensions: **data**, **governance**, **talent** and **infrastructure**, with a maturity score per dimension |
| **3. Roadmap** | In what order do we deploy? | **Three-phase** plan (0-6 months, 6-18 months, 18-36 months) that combines each use case's priority with the institution's maturity |

## How it works

- **Score**: weighted average of impact, feasibility and risk control (risk is inverted, so lower risk scores higher), on a 1 to 5 scale. Weights are adjustable in real time.
- **Category**: impact >= 4 and feasibility >= 4 gives a *Quick win*; impact >= 4 alone gives a *Strategic bet*; feasibility >= 4 alone gives an *Opportunity*; otherwise *Defer*.
- **Phase**: set by category, then pushed back one phase when a prerequisite required by the use case falls below the 50% maturity threshold. Prerequisites to strengthen are flagged in the roadmap.

## Quick start

```bash
git clone https://github.com/MbarkyLyna/BankAI-Compass.git
cd BankAI-Compass
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Run the tests with `pytest`.

## Project structure

```
bankai-compass/
├── app.py                  # Streamlit interface (3 tabs)
├── compass/
│   ├── scoring.py          # Scoring matrix and categorization
│   ├── readiness.py        # Maturity per dimension
│   └── roadmap.py          # Phase assignment
├── data/
│   ├── use_cases.csv       # Use cases and ratings (1 to 5)
│   ├── prerequisites.yaml  # Prerequisites checklist
│   └── roadmap.yaml        # Phases, horizons, objectives
└── tests/
```

## Adapting the framework to an institution

1. Replace or extend `data/use_cases.csv` (one row per use case, ratings from 1 to 5, required dimensions).
2. Update `data/prerequisites.yaml` to reflect the institution's actual maturity.
3. Edit `data/roadmap.yaml` to change phases and horizons.

No code changes needed: the scoring, readiness assessment and roadmap recompute automatically. The reference dataset and interface labels are in French and can be localized by editing the data files and `app.py`.

## Stack

Python, pandas, Streamlit, Plotly, PyYAML, pytest

## License

MIT