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

### Initial data and model preparation (fresh install)

The Docker stack does **not** run ETL or training: the backend image embeds the trained pipeline `backend/assets/jurassic_model.joblib`, which is committed, so a fresh clone can start the stack right away (see below).

Redo the preparation only to regenerate the history in MongoDB or the model artifact:

1. Start MongoDB: `docker compose up -d mongo`.
2. Open `model_pipeline/notebook_pipeline.ipynb` with the **Python (.venv jurassic-wait)** kernel and run it top to bottom from a fresh kernel.
   - Section 1 audits and cleans the three CSVs and loads `jurassic_park.historical_waits` (re-running it does not create duplicates: unique index + upsert).
   - Sections 2 and 3 split the history chronologically, compare the baseline and the Random Forest, and export `backend/assets/jurassic_model.joblib`.
3. If the artifact changed, rebuild the backend image: `docker compose up --build -d`.

`backend/requirements.txt` pins scikit-learn, pandas and numpy to the versions that trained the artifact; keep them aligned with `model_pipeline/requirements.txt`, because a joblib file is only guaranteed to load with the version that wrote it.

### Backend (local)

```bash
cd 04-jurassic-wait
python3.12 -m venv .venv-backend && source .venv-backend/bin/activate
pip install -r backend/requirements.txt
python -m pytest                                          # 12 tests, no database needed
MONGO_URI=mongodb://127.0.0.1:27017 uvicorn backend.main:app --port 8000
```

`GET /health` and `POST /predict` are documented at <http://localhost:8000/docs>. `docker compose up -d mongo` is needed for `/predict` to log (otherwise it answers 503).

### Frontend (local)

```bash
cd 04-jurassic-wait/frontend
npm ci
npm run dev        # http://localhost:5173
npm run build      # production build in dist/
```

The app calls the API at the relative path `/api` (`VITE_API_URL`, default `/api`; see `frontend/.env.example`). In development, Vite proxies `/api` to `http://localhost:8000` (strip prefix), so start the backend as above. In Docker, Nginx does the same proxying to the `backend` service. Never put a secret in a `VITE_*` variable: it ships to the browser.

### Full stack (Docker Compose)

```bash
docker compose up --build -d --wait   # frontend (Nginx), backend (FastAPI), mongo
docker compose ps                     # three services "healthy"
```

- App: <http://localhost:8080>. API through the frontend: `http://localhost:8080/api/health`, `POST /api/predict`.
- The backend publishes no port; MongoDB is published on `127.0.0.1:27017` only. Data lives in the `mongo_data` volume.
- Stop with `docker compose stop` (or `docker compose down`). **Never use `docker compose down -v`**: it deletes the MongoDB volume.

### End-to-end acceptance

Run from `04-jurassic-wait/` with the stack up. Count the logs with:

```bash
docker compose exec mongo mongosh --quiet jurassic_park --eval 'db.prediction_logs.countDocuments({})'
```

| # | Scenario | How | Expected | Result |
| :-- | :-- | :-- | :-- | :-- |
| 1 | Launch | `docker compose up --build -d --wait`, then `docker compose ps` | frontend, backend, mongo all `healthy` | [x] |
| 2 | Three attractions | open <http://localhost:8080> | T-Rex Escape, Raptor River, Jurassic Safari shown, no estimate yet | [x] |
| 3 | Health via the public address | `curl -s localhost:8080/api/health` | `{"status":"ok","model_version":"v1"}` (same version as the artifact) | [x] |
| 4 | Valid profile | submit the form (browser devtools open on Network) | one `POST /api/predict` (200), three estimates in minutes matching the response, log count +1 | [x] |
| 5 | Invalid input | `curl -s -o /dev/null -w '%{http_code}' -X POST localhost:8080/api/predict -H 'Content-Type: application/json' -d '{"day_of_week":"Saturday","hour":99,"weather":"Sunny","is_school_holiday":1}'` | `422`, log count unchanged | [x] |
| 6 | MongoDB outage | `docker compose stop mongo`, submit the form | `503`, clear error message in the UI, no estimate shown | [x] |
| 7 | Recovery | `docker compose start mongo`, wait until healthy, submit again | estimates shown, log count +1 | [x] |
| 8 | Persistence | `docker compose stop && docker compose start`, count the logs | same count as before (volume kept, no `-v`) | [x] |
| 9 | CI | open a test Pull Request to `develop` (then `preprod`, `main`) | `backend` (pytest) and `frontend` (build) jobs run and pass | [x] |

All nine rows were run on 2026-12-11 against the stack built from `develop` (all passed, no deviation). After the frontend redesign, rows 1 to 8 were re-run on 2026-12-14 against the rebuilt stack (all passed) and the screenshots of rows 2, 4 (UI), 6 and 7 were retaken; row 9 (CI) is to be re-verified on the pull request.

#### Evidence

**Row 1 - Launch.** The three services are up and `healthy`.

![docker compose ps: frontend, backend and mongo healthy](docs/acceptance/row-01-launch.png)

**Row 2 - Three attractions.** The landing page before any submission: the controls and the three attraction cards, with no estimate (the page makes no `/api` request on load), the initial message and the fictional-data notice.

![landing page with the form and three empty attraction cards](docs/acceptance/row-02-landing.png)

**Row 3 - Health through the public address.** `GET /api/health` through Nginx on port 8080.

![curl localhost:8080/api/health returns status ok and model_version v1](docs/acceptance/row-03-health.png)

**Row 4 - Valid profile.** One valid submission adds exactly one log document (27 -> 28).

![prediction_logs count goes from 27 to 28 after a valid prediction](docs/acceptance/row-04-count-after-valid.png)

The same submission seen in the UI (Saturday, 14 h, Sunny, no school holiday): one `POST /api/predict` returned 200, and the three cards show 86, 78 and 59 minutes, the rounded values of the logged estimates (86.2, 78.0, 59.5).

![UI after one valid submission: three estimates of 86, 78 and 59 minutes](docs/acceptance/row-04-ui-result.png)

**Row 5 - Invalid input.** `hour: 99` is rejected with 422 and nothing is logged (the count stays at 28 until the recovery prediction of row 7).

![curl with hour 99 returns 422](docs/acceptance/row-05-invalid-422.png)

**Row 6 - MongoDB outage.** With `docker compose stop mongo`, the submission fails with a 503 in the Network panel and a clear message in the UI; no estimate is displayed.

![docker compose stop mongo](docs/acceptance/row-06-stop-mongo.png)

![UI error state: error banner, no estimate on the three cards](docs/acceptance/row-06-outage-503.png)

The request returned 503 (read from the browser network log); the cards keep their "–" placeholders.

**Row 7 - Recovery.** After `docker compose start mongo`, a new submission succeeds (200, three estimates) and the count goes to 29.

![docker compose start mongo, then the log count is 29](docs/acceptance/row-07-start-mongo-count.png)

![UI after recovery: error cleared and three estimates shown](docs/acceptance/row-07-recovery.png)

The retry (same button, same conditions) returned 200.

**Row 8 - Persistence.** After `docker compose stop` and `docker compose up -d --wait` (no `-v`), the three services are healthy again and the count is still 29.

![stop, up --wait, count still 29](docs/acceptance/row-08-persistence.png)

### Frontend with the local API

```bash
docker compose up -d mongo
uvicorn backend.main:app --port 8000          # from 04-jurassic-wait/, API on :8000
cd frontend && npm ci && npm run dev          # http://localhost:5173
```

Vite proxies `/api` to `localhost:8000`, so the browser only talks to its own origin (`VITE_API_URL=/api`, see `frontend/.env.example`). Pick the day, hour, weather and school holidays, then press **Estimer les temps d'attente**: each submission sends exactly one `POST /api/predict` (one log document) and shows the three estimates. The button is disabled while the request runs (a request gives up after 15 s), and after an error the same button retries.

To call the API directly from another origin, list it in `CORS_ORIGINS` (comma-separated, no `*`; defaults: Vite on 5173 and Nginx on 8080).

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

**Row 9 - CI.** One throwaway branch (`test/ci-check`, a single one-line file) was used to open three test Pull Requests, one per long-lived branch. On each, the `CI / backend` (pytest) and `CI / frontend` (build) jobs triggered and passed. The test PRs were then closed without merging and the branch deleted.

| Base branch | Pull Request | Backend | Frontend |
| :-- | :-- | :-- | :-- |
| `develop` | #13 | passed (26 s) | passed (8 s) |
| `preprod` | #14 | passed (26 s) | passed (8 s) |
| `main` | #15 | passed (26 s) | passed (8 s) |

![PR #13 into develop: all checks passed](docs/acceptance/row-09-ci-develop.png)

![PR #14 into preprod: all checks passed](docs/acceptance/row-09-ci-preprod.png)

![PR #15 into main: all checks passed](docs/acceptance/row-09-ci-main.png)
