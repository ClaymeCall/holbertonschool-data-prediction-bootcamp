# 04 - Jurassic Wait: Predictive Analytics & Fullstack Deployment

## What the project does

Jurassic Wait is a fictional theme park with three attractions (T-Rex Escape, Raptor River, Jurassic Safari). The project turns two years of messy wait-time archives into a full web application that estimates the wait time of each attraction for given visit conditions.

Pipeline:

1. **ETL**: audit, clean and consolidate the three raw CSVs with pandas, load them into MongoDB (`jurassic_park.historical_waits`) with a unique index.
2. **Feature engineering**: read the history back, define features/target, split chronologically 70/15/15.
3. **Modeling**: median baseline vs Random Forest (scikit-learn pipeline), compared by MAE, best model exported with Joblib.
4. **API**: FastAPI (`GET /health`, `POST /predict`) validated with Pydantic, predictions logged in `jurassic_park.prediction_logs`.
5. **Frontend**: React + Vite + Tailwind CSS panel to enter conditions and compare the three estimates.
6. **Delivery**: Docker Compose (frontend/Nginx, backend, mongo), GitHub Actions CI, end-to-end acceptance.

Data and estimates are entirely fictional and not a guarantee of real wait times.

### Tasks and files

| # | Task | Main files |
| :-- | :-- | :-- |
| 0 | Architecture, Git and infrastructure | `README.md`, `.gitignore`, `.env.example`, `docker-compose.yml`, `model_pipeline/requirements.txt`, `model_pipeline/notebook_pipeline.ipynb` |
| 1 | ETL and MongoDB ingestion | `model_pipeline/notebook_pipeline.ipynb` |
| 2 | Feature engineering and chronological split | `model_pipeline/notebook_pipeline.ipynb` |
| 3 | Regression, baseline, predictive model | `model_pipeline/notebook_pipeline.ipynb`, `backend/assets/jurassic_model.joblib` |
| 4 | FastAPI prediction service | `backend/main.py`, `backend/requirements.txt`, `backend/tests/` |
| 5 | Telemetry and MongoDB logging | `backend/main.py`, `backend/tests/`, `.env.example` |
| 6 | React / Vite / Tailwind frontend | `frontend/` |
| 7 | Docker Compose, CI, acceptance | `docker-compose.yml`, Dockerfiles, `.github/workflows/` (at the repo root) |

The full task statements are in [`raw_tasks.md`](raw_tasks.md).

### Layout

```text
04-jurassic-wait/
├── docker-compose.yml
├── .env.example
├── devenv.nix          # Nix dev environment (Python, Node, Jupyter tooling)
├── model_pipeline/     # data, notebook (+ jupytext .py pair), ML dependencies
├── backend/            # FastAPI app, tests, model artifact
└── frontend/           # React app
```

The three raw CSVs and `dictionnaire_donnees.md` are provided on the intranet project page; place them in `model_pipeline/data/raw/` and `model_pipeline/data/` without modifying them.

## How to run it

### Prerequisites

- Git, Docker with Compose v2
- Python 3.12 and Node.js 22 (both provided by the devenv, see below)
- [Nix](https://nixos.org) + [devenv](https://devenv.sh) (recommended), or install Python 3.11/3.12 and Node.js yourself

### Environment

```bash
cd 04-jurassic-wait
devenv shell          # shell only; creates .venv from model_pipeline/requirements.txt
devenv up             # JupyterLab + auto-refresh of the notebook (see below)
```

`devenv up` starts two processes ([devenv processes](https://devenv.sh/processes/)):

- **jupyter-lab** on `model_pipeline/notebook_pipeline.ipynb`;
- **notebook-watch**, which re-syncs and re-executes the `.ipynb` whenever the paired
  `model_pipeline/notebook_pipeline.py` is saved ([jupytext](https://jupytext.readthedocs.io/)).

Stop with `Ctrl+C`. The shell hook registers a **Python (.venv jurassic-wait)** kernel.

Without devenv:

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r model_pipeline/requirements.txt
```

Copy the environment template (never commit `.env`):

```bash
cp .env.example .env
```

### Checks

```bash
python --version
python -m pip check
docker compose config --quiet
docker compose up -d mongo
docker compose ps
python -c "from pymongo import MongoClient; print(MongoClient('mongodb://127.0.0.1:27017', serverSelectionTimeoutMS=3000).admin.command('ping'))"
```

### Notebook

The notebook is paired with `model_pipeline/notebook_pipeline.py` (jupytext `py:percent` format). Edit the `.py` in any editor (nvim, VS Code...); under `devenv up`, saving it refreshes and executes the `.ipynb`. Without devenv, edit the `.ipynb` in [JupyterLab](https://jupyterlab.readthedocs.io/), or run `pip install jupytext` then `jupytext --to ipynb --update model_pipeline/notebook_pipeline.py`.

Select the **Python (.venv jurassic-wait)** kernel and run the notebook top to bottom from a fresh kernel, with MongoDB started.

### Backend, frontend, full stack

```bash
pytest backend/tests                          # backend tests (once the API exists)
cd frontend && npm ci && npm run dev          # frontend dev server
docker compose up --build -d                  # full stack (task 7)
```

### Prediction logs

Each successful `POST /predict` writes one document to `jurassic_park.prediction_logs` (the four conditions, the three estimates, model name/version, `timestamp_utc` as a BSON UTC date). Nothing identifying the visitor is stored (no IP, headers or user id), and invalid requests (422) are not logged. The connection comes from `MONGO_URI`.

If the log write fails (MongoDB down), the API answers **HTTP 503** with a generic message and never reports success; the technical error stays in the server log, not in the response.

What the logs allow: traceability (which model version produced which estimate, for which conditions, when). What they cannot measure: real accuracy. They hold model *estimates*, not the waits actually observed afterwards, so no production MAE can be computed from them alone.

### Git workflow

| Branch | Role |
| :-- | :-- |
| `main` | Production |
| `preprod` | Staging / acceptance |
| `develop` | Integration of finished features |
| `feature/*` | One branch per piece of work, merged into `develop` through a Pull Request |

Flow:

```text
feature/* ──PR──▶ develop ──PR──▶ preprod ──PR──▶ main
 (work)        (integration)    (staging)     (production)
```

Rules:

1. Never commit directly on `main`, `preprod` or `develop`. Branch from `develop`: `git switch develop && git pull && git switch -c feature/<short-topic>`.
2. Make small commits with explicit messages, then push the feature branch and open a Pull Request **into `develop`**.
3. CI (tests and frontend build, task 7) must pass before merging. Merge, then delete the feature branch.
4. When `develop` is stable, open a PR `develop` → `preprod` to run the acceptance checks in staging conditions.
5. When `preprod` is validated, open a PR `preprod` → `main` to release to production.
6. The three durable branches all exist on `origin`; only `feature/*` branches are short-lived.

The first Pull Request of the project (`feature/document-git-workflow` → `develop`) is this documentation.

## What it teaches

- Inspecting, cleaning, consolidating several sources and loading them into MongoDB idempotently (unique index, no duplicates).
- Separating raw fields, explanatory variables and the target, and why a chronological split avoids leakage.
- Comparing a baseline and a Random Forest with MAE, globally and per attraction; keeping preprocessing and model together in one scikit-learn pipeline.
- Exposing a model through FastAPI with a Pydantic contract, and logging predictions without personal data.
- Building a React client that handles loading, success and error states.
- Shipping with Docker Compose (networks, volumes, healthchecks), Git branches, Pull Requests and CI.
- Presenting a working product and justifying technical choices.
