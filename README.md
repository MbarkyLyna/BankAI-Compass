# 🧭 BankAI Compass

**Framework d'adoption de l'IA pour une banque** : prioriser les cas d'usage, vérifier les prérequis, planifier le déploiement.

Application interactive (Streamlit) et moteur de décision en Python, pilotés par des fichiers de configuration simples (CSV / YAML).

## Une démarche en 3 volets

| Volet | Question traitée | Livrable |
|---|---|---|
| **1. Priorisation** | Par où commencer ? | Matrice de scoring des cas d'usage selon **impact**, **faisabilité** et **risque**, avec catégorisation (Quick win, Pari stratégique, Opportunité, À différer) |
| **2. Prérequis** | Sommes-nous prêts ? | Checklist en 4 dimensions : **données**, **gouvernance**, **talents**, **infrastructure**, avec score de maturité par dimension |
| **3. Feuille de route** | Dans quel ordre déployer ? | Plan en **3 phases** (0-6 mois, 6-18 mois, 18-36 mois) qui croise la priorité de chaque cas d'usage avec la maturité de l'établissement |

## Comment ça fonctionne

- **Score** = moyenne pondérée de l'impact, de la faisabilité et de la maîtrise du risque (risque inversé), sur une échelle de 1 à 5. Les pondérations sont réglables en direct.
- **Catégorie** : impact ≥ 4 et faisabilité ≥ 4 → *Quick win* ; impact ≥ 4 seul → *Pari stratégique* ; faisabilité ≥ 4 seule → *Opportunité* ; sinon → *À différer*.
- **Phase** : définie par la catégorie, puis décalée d'une phase lorsqu'un prérequis requis par le cas d'usage est sous le seuil de maturité de 50 %. Les prérequis à renforcer sont signalés dans la feuille de route.

## Démarrage rapide

```bash
git clone <url-du-depot>
cd bankai-compass
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Tests : `pytest`

## Structure

```
bankai-compass/
├── app.py                  # Interface Streamlit (3 onglets)
├── compass/
│   ├── scoring.py          # Matrice de scoring et catégorisation
│   ├── readiness.py        # Maturité par dimension
│   └── roadmap.py          # Affectation aux 3 phases
├── data/
│   ├── use_cases.csv       # Cas d'usage et notes (1 à 5)
│   ├── prerequisites.yaml  # Checklist de prérequis
│   └── roadmap.yaml        # Phases, horizons, objectifs
└── tests/
```

## Adapter le framework à un établissement

1. Remplacer ou compléter `data/use_cases.csv` (une ligne par cas d'usage, notes de 1 à 5, dimensions requises).
2. Ajuster `data/prerequisites.yaml` pour refléter le niveau de maturité réel.
3. Modifier `data/roadmap.yaml` pour changer les phases et les horizons.

Aucun code à modifier : l'application et la feuille de route se recalculent automatiquement.

## Stack

Python · pandas · Streamlit · Plotly · PyYAML · pytest

## Licence

MIT
