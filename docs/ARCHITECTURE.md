# NIRVAAN — Architecture

Design notes for the system we are about to build. Nothing here is implemented yet.

## Problem

After a disaster, relief supply and recovery effort are decided with partial information.
NIRVAAN predicts, per region and per resource, the **gap** between what a population needs and
what is available or committed, then produces an allocation plan that closes as much of that
gap as possible given real constraints (stock on hand, transport, time windows, priority).

## Layers

```
        ┌──────────────────────────────────────────────┐
        │  Streamlit UI  (app.py + nirvaan/ui/)        │
        │  situation dashboard · scenario input ·      │
        │  gap heatmap · allocation plan · history     │
        └───────────────────┬──────────────────────────┘
                            │ calls pure functions
        ┌───────────────────▼──────────────────────────┐
        │  Services                                    │
        │  nirvaan/models/      gap prediction         │
        │  nirvaan/allocation/  allocation engine      │
        │  nirvaan/features/    indicator construction │
        └───────────────────┬──────────────────────────┘
                            │ DataFrames / typed records
        ┌───────────────────▼──────────────────────────┐
        │  nirvaan/db/   SQLAlchemy + SQLite           │
        │  nirvaan/data/ ingestion & validation        │
        └──────────────────────────────────────────────┘
```

Rule: `models/`, `allocation/` and `features/` stay **pure** — they take DataFrames or
pydantic models and return results, with no Streamlit and no direct database access. That
keeps them unit-testable and reusable from notebooks and scripts.

## Data model (proposed, first cut)

| Table | Purpose | Key columns |
| --- | --- | --- |
| `disaster_event` | one row per incident | id, name, type, started_at, severity, status |
| `region` | affected administrative unit | id, event_id, name, code, population, lat, lon, accessibility_score |
| `resource_type` | catalogue of resources | id, code, name, unit, category (shelter/food/medical/water/power/personnel) |
| `supply_inventory` | what is available where | id, resource_type_id, location, quantity, as_of |
| `demand_estimate` | observed or assumed need | id, event_id, region_id, resource_type_id, quantity, source, confidence |
| `gap_prediction` | model output | id, event_id, region_id, resource_type_id, horizon_hours, predicted_demand, predicted_supply, gap, model_version, created_at |
| `allocation_plan` | a proposed distribution | id, event_id, strategy, created_at, total_gap_closed, notes |
| `allocation_item` | one line of a plan | id, plan_id, from_location, region_id, resource_type_id, quantity, priority_rank, eta_hours |

`gap = predicted_demand − (on_hand + committed_inbound)` — negative gaps are surplus and are
candidates for transfer to deficit regions.

## Prediction layer

Inputs per region/resource: population, severity, time since onset, damage proxy,
accessibility, historical per-capita consumption rates, season, and current supply.

Approach, in order of increasing sophistication:

1. **Baseline** — rule-based per-capita demand rates × population × severity multiplier.
   Transparent, gives an honest benchmark the models must beat.
2. **Regression** — gradient boosting / random forest over engineered features, trained on
   historical incidents, predicting demand per resource.
3. **Time-aware** — horizon forecasts (`horizon_hours` of 24/72/168) so the plan can be
   re-run as an event evolves.

Every prediction carries a `model_version` and a confidence band; the UI must never show a
point estimate without its uncertainty.

## Allocation layer

A constrained assignment problem:

- **Objective:** minimise unmet need, weighted by severity and by resource criticality
  (medical > water > food > shelter > power).
- **Constraints:** available stock per source, transport capacity per route, ETA deadlines,
  per-region minimum service level, fairness across regions.
- **Strategies:** greedy by priority (fast, explainable) → linear programming via
  `scipy.optimize.linprog` for the optimal plan → comparison view in the UI.
- **Output:** ranked `allocation_item` rows with the gap each one closes and the residual
  gap left behind.

## UI surface

- **Situation** — event selector, KPIs (regions affected, population, critical gaps).
- **Gap analysis** — region × resource heatmap, drill-down, uncertainty bands.
- **Allocate** — strategy picker, constraint sliders, plan table, residual gap.
- **History** — past events, saved plans, model version comparison.
- **Data** — upload/refresh inputs, validation report.

## Build order

1. Settings + SQLite schema + repositories (`nirvaan/db/`), seed a small synthetic event.
2. Ingestion and validation (`nirvaan/data/`) for CSV/Excel inputs.
3. Feature builder (`nirvaan/features/`) + baseline demand model (`nirvaan/models/`).
4. Allocation engine (`nirvaan/allocation/`) — greedy first, then LP.
5. Streamlit pages (`nirvaan/ui/`) wired to the services.
6. Tests per layer, then CI green, then the ML upgrade.

## Conventions

- Python 3.11+, type hints everywhere, `ruff` for lint/format, `mypy` on `nirvaan/`.
- One responsibility per module; no Streamlit imports outside `nirvaan/ui/` and `app.py`.
- Money/quantities as floats but never compared for equality; round only at presentation.
- Every table gets a repository class in `nirvaan/db/` — no ad-hoc SQL in the UI.
