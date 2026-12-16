import pandas as pd
import plotly.express as px
import streamlit as st

from compass.readiness import load_checklist, readiness_by_dimension
from compass.roadmap import assign_phases, load_phases
from compass.scoring import DEFAULT_WEIGHTS, load_use_cases, score

st.set_page_config(page_title="BankAI Compass", page_icon="🧭", layout="wide")
st.title("🧭 BankAI Compass")
st.caption("Framework d'adoption de l'IA pour une banque : prioriser, préparer, déployer.")

with st.sidebar:
    st.header("Pondération du scoring")
    w_imp = st.slider("Impact", 0.0, 1.0, DEFAULT_WEIGHTS["impact"], 0.05)
    w_fea = st.slider("Faisabilité", 0.0, 1.0, DEFAULT_WEIGHTS["faisabilite"], 0.05)
    w_ris = st.slider("Maîtrise du risque", 0.0, 1.0, DEFAULT_WEIGHTS["risque"], 0.05)

weights = {"impact": w_imp, "faisabilite": w_fea, "risque": w_ris}
if sum(weights.values()) == 0:
    st.warning("Au moins une pondération doit être supérieure à 0.")
    st.stop()

scored = score(load_use_cases(), weights)
checklist = load_checklist()

tab1, tab2, tab3 = st.tabs(["1. Priorisation", "2. Prérequis", "3. Feuille de route"])

with tab1:
    fig = px.scatter(
        scored, x="faisabilite", y="impact", size=7 - scored["risque"], color="categorie",
        hover_name="cas_usage", text="id",
        labels={"faisabilite": "Faisabilité", "impact": "Impact"},
    )
    fig.update_traces(textposition="top center")
    fig.update_xaxes(range=[0.5, 5.5]); fig.update_yaxes(range=[0.5, 5.5])
    st.plotly_chart(fig, use_container_width=True)
    st.caption("Taille des bulles : maîtrise du risque (grande bulle = risque faible).")
    st.dataframe(
        scored[["id", "cas_usage", "domaine", "impact", "faisabilite", "risque", "score", "categorie"]],
        use_container_width=True, hide_index=True,
    )

with tab2:
    st.write("Cochez les prérequis acquis par l'établissement.")
    cols = st.columns(len(checklist))
    for col, (dim, spec) in zip(cols, checklist.items()):
        with col:
            st.subheader(spec["libelle"])
            for item in spec["items"]:
                item["acquis"] = st.checkbox(item["libelle"], value=item["acquis"], key=item["id"])
    readiness = readiness_by_dimension(checklist)
    chart = pd.DataFrame({"Dimension": [checklist[d]["libelle"] for d in readiness],
                          "Maturité": [v * 100 for v in readiness.values()]})
    fig = px.bar(chart, x="Dimension", y="Maturité", range_y=[0, 100], text_auto=".0f")
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    plan = assign_phases(scored, readiness_by_dimension(checklist))
    cols = st.columns(3)
    for col, phase in zip(cols, load_phases()):
        with col:
            st.subheader(f"Phase {phase['numero']} · {phase['nom']}")
            st.caption(phase["horizon"])
            for obj in phase["objectifs"]:
                st.markdown(f"- {obj}")
            st.markdown("**Cas d'usage**")
            for _, r in plan[plan["phase"] == phase["numero"]].iterrows():
                note = f" ⚠️ à renforcer : {r['prerequis_a_renforcer']}" if r["prerequis_a_renforcer"] else ""
                st.markdown(f"- **{r['id']}** {r['cas_usage']}{note}")
