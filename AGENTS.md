# NIRVAAN — project instructions

Python workspace for **NIRVAAN**, an AI disaster recovery resource gap prediction system:
predict what an affected region needs, compare with what is available, and produce a ranked
allocation plan.

## Stack

- **Frontend:** Streamlit (`app.py` is the entry point, pages/components in `nirvaan/ui/`)
- **Prediction:** Python + pandas/scikit-learn/statsmodels (`nirvaan/models/`)
- **Backend logic:** Python modules for resource allocation (`nirvaan/allocation/`)
- **Database:** SQLite through SQLAlchemy (`db/nirvaan.db`, schema/repos in `nirvaan/db/`)
- **Config:** `.env` + pydantic-settings

There is no separate web API server. "Backend" here means importable Python service modules
that the Streamlit app, notebooks and scripts all call. Only add an HTTP layer if the user
asks for one.

## Commands

```bash
bash setup.sh          # install runtime deps
make install-dev       # install runtime + dev deps
make app               # streamlit run app.py (port 8501)
make test              # pytest
make lint              # ruff check
make fmt               # ruff format
make typecheck         # mypy nirvaan
```

Install extra packages with `python3 -m pip install <pkg>` and add them to `requirements.txt`.

## Layout rules

- `nirvaan/data/` — loading and validating incident, population and supply data.
- `nirvaan/features/` — feature/indicator construction. Pure functions over DataFrames.
- `nirvaan/models/` — prediction. Pure functions; no Streamlit, no DB access.
- `nirvaan/allocation/` — allocation engine. Pure functions; takes needs + supply, returns plans.
- `nirvaan/db/` — SQLAlchemy models, session factory, one repository class per table. All SQL
  lives here; never write ad-hoc SQL in the UI.
- `nirvaan/ui/` — Streamlit pages and components only.
- `tests/` — pytest, mirroring the package structure.
- `data/raw|processed|external/`, `db/`, `output/` are git-ignored working directories.

Never import Streamlit outside `app.py` and `nirvaan/ui/`. Never let `models/` or
`allocation/` touch the database directly — pass data in, return results.

## Conventions

- Python 3.11+, full type hints, `from __future__ import annotations`.
- `ruff` for lint and format (line length 100), `mypy` on `nirvaan/`.
- Quantities are floats; round only for display. Always report uncertainty alongside a
  prediction — never a bare point estimate.
- Every new table gets a schema entry, a repository method and a test.
- Keep `docs/ARCHITECTURE.md` in step with the code when the design changes.

## Git

The repo is `https://github.com/Thrylokya48/NIRVAAN`, branch `main`, wired with a
fine-grained personal access token (see `docs/GITHUB_SETUP.md`).

- The token lives in `.env` as `GITHUB_TOKEN` and is read by a credential helper in
  `.git/config`. Never write the token into the remote URL, a tracked file, or a commit.
- Do not switch this repo to an OAuth/managed GitHub integration — the user chose a
  repository-scoped fine-grained PAT deliberately.
- Do not commit `data/`, `db/*.db`, `output/` or `.env`; `.gitignore` already covers them.
