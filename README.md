# NIRVAAN

A path towards restoration and stability. From disaster to sustainable recovery.

An AI disaster recovery resource gap prediction system: forecast what a disaster-affected
region needs, compare it against what is actually available, and turn the shortfall into a
ranked resource allocation plan.

> **Status:** workspace scaffold only. No application code yet — the layers below are empty
> packages waiting to be filled in. See `docs/ARCHITECTURE.md`.

## Stack

| Concern | Choice |
| --- | --- |
| Frontend | Streamlit (`app.py`, `nirvaan/ui/`) |
| Prediction | Python — scikit-learn / statsmodels (`nirvaan/models/`) |
| Backend logic | Python — resource allocation engine (`nirvaan/allocation/`) |
| Database | SQLite via SQLAlchemy (`nirvaan/db/`, `db/nirvaan.db`) |
| Config | `.env` + pydantic-settings |
| Quality | pytest, ruff, mypy, GitHub Actions CI |

## Layout

```
app.py                    Streamlit entry point
nirvaan/
  data/                   ingestion + validation of incident / population / supply data
  features/               demand indicators per region and resource
  models/                 gap prediction models
  allocation/             resource allocation engine
  db/                     SQLite schema, migrations, repositories
  ui/                     Streamlit pages and shared components
data/
  raw/                    input data (git-ignored)
  processed/              cleaned data (git-ignored)
  external/               reference datasets (git-ignored)
db/                       nirvaan.db lives here (git-ignored)
notebooks/                exploratory notebooks
scripts/                  one-off jobs, ETL entry points
tests/                    pytest suite
output/figures|reports/   generated artefacts (git-ignored)
docs/                     architecture and setup docs
```

## Setup

```bash
bash setup.sh          # or: make install-dev
cp .env.example .env
```

## Everyday commands

```bash
make app          # streamlit run app.py  → http://localhost:8501
make test         # pytest
make lint         # ruff check
make fmt          # ruff format
make typecheck    # mypy nirvaan
make db-shell     # sqlite3 db/nirvaan.db
```

## Git

The workspace is already wired to `https://github.com/Thrylokya48/NIRVAAN` on `main`,
using a **fine-grained personal access token** (no OAuth app, no third-party integration).
Setup instructions: [`docs/GITHUB_SETUP.md`](docs/GITHUB_SETUP.md).

The token lives in `.env` as `GITHUB_TOKEN` and is read at push time by a git credential
helper — it is never stored in `.git/config`, never embedded in the remote URL, and never
committed.
