"""Streamlit entry point for NIRVAAN.

Placeholder shell only — the prediction, allocation and persistence layers are
not implemented yet. Replace this page once the modules under ``nirvaan/`` exist.
"""

from __future__ import annotations

import os

import streamlit as st

st.set_page_config(page_title="NIRVAAN", page_icon="🛟", layout="wide")

st.title("NIRVAAN")
st.caption("AI disaster recovery resource gap prediction system")

st.info(
    "Coding workspace is configured. The application modules have not been built yet — "
    "see `docs/ARCHITECTURE.md` for the planned layout."
)

left, middle, right = st.columns(3)
left.metric("Environment", os.getenv("NIRVAAN_ENV", "development"))
middle.metric("Database", os.getenv("NIRVAAN_DB_PATH", "db/nirvaan.db"))
right.metric("Repository", "Thrylokya48/NIRVAAN")

st.subheader("Planned modules")
st.markdown(
    """
| Layer | Path | Responsibility |
| --- | --- | --- |
| Ingestion | `nirvaan/data/` | Load and validate incident, population and supply data |
| Features | `nirvaan/features/` | Build demand indicators per region and resource |
| Prediction | `nirvaan/models/` | Forecast requirements and quantify gaps |
| Allocation | `nirvaan/allocation/` | Rank and schedule resource movements against gaps |
| Persistence | `nirvaan/db/` | SQLite schema, repositories, seed data |
| UI | `nirvaan/ui/` | Streamlit pages and shared components |
"""
)
