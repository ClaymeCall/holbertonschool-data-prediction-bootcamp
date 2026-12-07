# Jurassic Wait - Predictive Analytics & Fullstack Deployment

> Level: Master · Author: Mathieu MOREL · Weight: 1 · Manual review only
> Repo: `holbertonschool-data-prediction-bootcamp` · Directory: `04-jurassic-wait`
> Only the 8 mandatory tasks (0-7) are listed. 6 Advanced tasks unlock after the mandatory ones (dashboard, external weather, model experiments, CD, staging/prod deployment).

## Introduction

Jurassic Wait is a (fictional) theme park with three attractions:

- **T-Rex Escape**: thrill roller coaster among tyrannosaur enclosures.
- **Raptor River**: water ride through a velociraptor jungle.
- **Jurassic Safari**: family vehicle expedition among large herbivores.

Operations have two years of records per attraction (dates, hours, weather, school holidays, observed wait times). Each attraction has its own tracking terminal, so exports are inconsistent: different date formats, missing values, duplicates, invalid entries.

You are a **Fullstack & Data developer**. Mission: turn the archives into a web app letting visitors compare estimated wait times for the three attractions.

Questions to answer:

- How to make the three histories reliable and merge them in a common database?
- How to estimate a wait time from attraction, hour, weather and visit conditions?
- How to measure prediction quality and ensure the model can be used on new data?
- How to integrate the model in a tested, easily deployable web app?

Stack: **pandas**, **MongoDB**, **scikit-learn** (prepare data, train a regression model, evaluate), then **FastAPI** API and **React** UI (**Vite** + **Tailwind CSS**). Three Docker services: frontend, backend, database.

The visitor enters visit conditions and sees estimates for the three attractions. Operations get a prediction history. Work is organised with Git, Pull Requests and automatic tests. Delivery includes a **presentation and demo video** explaining how the app works and the technical choices.

Advanced missions: prediction-tracking dashboard, external weather data, model experiments, delivery automation, staging and production deployment.

### Data limits

The park and observations are **entirely fictional**. School holidays do not match an official calendar. Weather is entered by the user in the base app. Model estimates do not guarantee real wait times; good performance on history does not prove reliability in a real park.

## Resources

Official documentation: pandas (getting started, concatenation), PyMongo, MongoDB unique indexes, scikit-learn (supervised learning, pipelines and transformations, DummyRegressor, RandomForestRegressor, regression metrics, model persistence), FastAPI tutorial, Pydantic models, React, Vite, Tailwind CSS with Vite, Docker Compose, GitHub Actions, Portfolio Video Guidelines, Render free tier (Advanced), MongoDB Atlas free cluster (Advanced). (Links are on the intranet project page.)

## Learning objectives

You must be able to explain, **without Google**:

- How to inspect, clean, concatenate and load several sources into MongoDB without duplicates?
- Why distinguish raw fields, explanatory variables and the target?
- Why split a history chronologically into train / validation / test?
- How to compare a baseline and a regression model with MAE, globally and per attraction?
- How does a Random Forest produce a numeric estimate?
- Why save preprocessing and model together in a scikit-learn pipeline?
- How do FastAPI and Pydantic validate a data contract and trigger a prediction?
- How does a React UI talk to an API and handle loading, success and error states?
- How to log predictions without collecting personal data?
- Why do Docker Compose, networks, volumes and healthchecks ease delivery?
- How to organise branches, Pull Requests, automatic tests and versions?
- How to present a working product and explain technical choices?
- (Advanced) How to optimise, monitor and deploy a product in distinct environments?

## Requirements

### Languages and technologies

- **Python 3.11 or 3.12**: pandas, Matplotlib, Seaborn, scikit-learn, Jupyter, Joblib, PyMongo, FastAPI, Pydantic.
- **HTML5, CSS3, JavaScript (ES6+)**: React, Vite, Tailwind CSS.
- **MongoDB**.
- **Tools**: Git, GitHub, Node.js (Vite-compatible), npm, Docker, Docker Compose v2.

### Common requirements

- Respect the repo tree and file names from the statements.
- Use notebook `model_pipeline/notebook_pipeline.ipynb`, organised in Markdown sections and fully executable from a fresh kernel. Keep the three raw CSVs unchanged.
- Use Python virtual environments and declare dependencies. Keep the frontend `package-lock.json`.
- Readable, structured, maintainable code.
- Use Git throughout: explicit commits, work branches, Pull Requests.
- Publish no secret in Git. Use environment variables and a `.env.example` without sensitive values.
- Keep `README.md` up to date and check deliverables before each submission.

Local checks only verify some technical criteria; an `[OK]` does not validate a whole task.

## More information

### Provided datasets

- `t_rex_escape.csv`, `raptor_river.csv`, `jurassic_safari.csv`: raw histories (downloaded from the intranet).
- `dictionnaire_donnees.md`: field description and limits.

Each file has 8,796 raw rows covering 1 Jan 2023 to 30 Dec 2024. Valid observations are hourly slots from 9h to 20h. `attraction_id` identifies the attraction during consolidation.

| Field | Meaning |
| :--- | :--- |
| `date` | Date of the record |
| `day_of_week` | Weekday in English |
| `hour` | Integer hour 9 to 20 |
| `weather` | Sunny, Cloudy, Rainy or Storm |
| `is_school_holiday` | Simulated holidays, 0 or 1 |
| `wait_time_minutes` | Observed duration in minutes, non-negative integer target |
| `attraction_id` | Identifier added at consolidation |

Uniqueness key: (`attraction_id`, `date`, `hour`). Consolidate the three histories before the ML split. Do not fabricate target values. No GPU, cloud account or external API key is needed for the mandatory part.

### Architecture

The notebook reads `historical_waits` from database `jurassic_park`, trains and saves the pipeline. FastAPI reuses the artifact and writes to `prediction_logs`. The two collections are distinct. React never contacts MongoDB directly.

### Expected structure

```text
holbertonschool-data-prediction-bootcamp/
├── .github/workflows/
└── 04-jurassic-wait/
    ├── README.md
    ├── .gitignore
    ├── .env.example
    ├── docker-compose.yml
    ├── model_pipeline/
    │   ├── data/
    │   │   ├── raw/
    │   │   │   ├── t_rex_escape.csv
    │   │   │   ├── raptor_river.csv
    │   │   │   └── jurassic_safari.csv
    │   │   └── dictionnaire_donnees.md
    │   ├── notebook_pipeline.ipynb
    │   └── requirements.txt
    ├── backend/
    │   ├── main.py
    │   ├── requirements.txt
    │   ├── Dockerfile
    │   ├── .dockerignore
    │   ├── tests/
    │   └── assets/
    │       └── jurassic_model.joblib
    └── frontend/
        ├── Dockerfile
        ├── .dockerignore
        ├── package.json
        ├── package-lock.json
        ├── vite.config.*
        ├── index.html
        └── src/
            └── ...
```

The notebook produces `backend/assets/jurassic_model.joblib` (trained pipeline + input contract and version metadata). Staff evaluate correctness, reproducibility, contract compliance and a working product.

---

## Task 0 - Le chantier du parc - Architecture, Git et infrastructure (5 pts)

Files: `README.md, .gitignore, .env.example, docker-compose.yml, model_pipeline/requirements.txt, model_pipeline/notebook_pipeline.ipynb`

Before cleaning archives, training an AI or building the app, set up a clear repo, a Git organisation and an environment the team can reproduce on another machine.

### Work

1. **Prepare the project structure** `04-jurassic-wait/` following the tree. Create `model_pipeline/`, `backend/`, `frontend/` (empty folders are fine for backend/frontend now). Keep the three raw CSVs and the dictionary unmodified.
2. **Initialise the Python environment** with the dependencies for data processing, MongoDB and ML, declared in `model_pipeline/requirements.txt`. Create `model_pipeline/notebook_pipeline.ipynb`, select the env kernel and print Python and main library versions.
3. **Start MongoDB with Docker Compose.** `docker-compose.yml` contains only the `mongo` service: data kept in a volume, port 27017 exposed only locally (`127.0.0.1`). Verify a Python connection works.
4. **Set up the Git workflow**: durable branches `main` (production), `preprod` (staging), `develop` (integration), document their role, work on a `feature/*` branch, open a Pull Request from it to `develop`.
5. **Make installation reproducible.** Complete `README.md`, `.gitignore`, `.env.example`: another developer can identify prerequisites, prepare Python, start MongoDB and open the notebook without your local files or secrets. `.env.example` documents at least the MongoDB connection variable, without secret value.

### Expected result

- Repo has the expected structure, raw archives intact.
- Notebook opens with the right Python env, runs a cell, shows installed versions; dependencies declared and compatible.
- MongoDB starts from Compose, reachable locally, persistent volume, port not published on all interfaces.
- Durable branches exist, role documented in README, first PR `feature/*` → `develop` shows an identifiable, verifiable change.
- README allows reproducing the setup. No virtualenv, cache or secret versioned.

Not yet asked: API, frontend, prediction model.

### Example output (fictional)

```text
$ python -m pip check
No broken requirements found.

$ docker compose ps
NAME                 SERVICE   STATUS
jurassic-mongo-1     mongo     Up

$ python check_connection.py
Connexion MongoDB : OK

Notebook : noyau Python du projet sélectionné
```

### Local checks

From `04-jurassic-wait/` with the venv active:

```bash
python --version
python -m pip check
python -m pip show pandas scikit-learn pymongo joblib ipykernel matplotlib seaborn

docker compose config --quiet
docker compose up -d mongo
docker compose ps

python -c "from pymongo import MongoClient; client = MongoClient('mongodb://127.0.0.1:27017', serverSelectionTimeoutMS=3000); print(client.admin.command('ping'))"
```

`ok: 1` means MongoDB responds. Staff check Compose config, files actually tracked by Git and reproducibility of instructions.

---

## Task 1 - Les archives chaotiques - ETL et ingestion MongoDB (10 pts)

File: `model_pipeline/notebook_pipeline.ipynb`

Make the three attraction histories reliable and merge them into MongoDB. Cleaning choices must be explainable and verifiable.

### Work

1. In the notebook create section `## 1. Les archives chaotiques - ETL et ingestion MongoDB`. **Audit the three CSVs**: shape, columns, types, missing values, duplicates, unusual values. Briefly summarise the problems.
2. **Clean** using the data dictionary: harmonise date formats and weather categories, rebuild `day_of_week` when empty but date valid, drop invalid observations and duplicates. Keep `wait_time_minutes` as recorded when valid: do not invent or impute it.
3. **Consolidate** the three histories in one dataset with `attraction_id` on each row. Check uniqueness of (`attraction_id`, `date`, `hour`) and field consistency after cleaning.
4. **Load validated observations into MongoDB** with PyMongo, collection `jurassic_park.historical_waits`. BSON-compatible types for dates and numbers, unique index on the logical key. Import must be re-runnable without new duplicates; write strategy is free as long as the final collection state is stable and no other collection is modified or emptied.
5. **Present an ETL report**: rows read, kept, dropped per attraction, total loaded, justification of main cleaning decisions. Re-run the import and verify the document count is unchanged.

The notebook must run in order from a fresh kernel after MongoDB starts. **Raw CSVs must not be modified.**

### Expected result

- Visible audit of the **three sources** and short explanation of anomalies; reproducible cleaning rules.
- Consolidated dataset: three attractions, homogeneous categories, usable dates, no invalid/incomplete/duplicated observation.
- `jurassic_park.historical_waits` holds the same valid observations, with BSON dates and suitable numeric types.
- **Idempotent** import; uniqueness protected in the database.
- Numeric report consistent with stored data. CSVs unchanged.

Train/validation/test split is not asked here. Category encoding will be part of the scikit-learn pipeline.

### Example output (fictional)

```text
Audit des archives
Attraction          Lues   Conservées   Doublons   Invalides
T-Rex Escape          15           12          2           1
Raptor River          15           13          1           1
Jurassic Safari       15           14          0           1

Collection : jurassic_park.historical_waits
Documents après import     : 39
Documents après réimport   : 39
Doublons de clé détectés   : 0
```

### Local check

A provided cell checks stored data state (fields present and non-null, `attraction_id` in the three values, BSON `date`, `day_of_week` consistent with date, weather in {Sunny, Cloudy, Rainy, Storm}, `hour`/`is_school_holiday`/`wait_time_minutes` are `int`, 9 ≤ hour ≤ 20, holiday in {0,1}, wait ≥ 0, no duplicate key, unique compound index on `attraction_id`/`date`/`hour`, all three attractions present). Re-run the import then the check: counts must stay identical. Staff review the notebook and report for justification of dropped rows and no arbitrary target changes.

---

## Task 2 - Les indices du passé - Feature Engineering et séparation chronologique (12 pts)

File: `model_pipeline/notebook_pipeline.ipynb`

Prepare MongoDB observations for an honest training: choose info available at visit time, identify the target, separate past from evaluation periods. The observed wait time is only known *after* visitors pass; giving it to the model would leak the answer. Shuffling dates would let the AI learn from periods it should still discover.

### Work

1. Create section `## 2. Les indices du passé - Feature Engineering et séparation chronologique`. **Read records from** `jurassic_park.historical_waits` with PyMongo into a DataFrame `historical_df`. Check its structure and sort by date and hour.
2. **Define target `y`** from `wait_time_minutes` and features `X` from `attraction_id`, `day_of_week`, `hour`, `weather`, `is_school_holiday`. Date orders the history but is not a model input; `_id` and the target must not be in `X`.
3. **Split dates chronologically**, without mixing days, about **70 % train / 15 % validation / 15 % test**. The three attractions share the same periods. No date in two sets.
4. Keep `X_train`, `X_val`, `X_test`, `y_train`, `y_val`, `y_test` with aligned rows and indices. Keep **raw** features: transformations/encoding go in the sklearn pipeline, learned on train only.
5. Present a **split report**: periods covered, number of days and observations, presence of the three attractions in each set. Briefly explain why validation and test must stay separate from training.

**Keep observation indices** to check provenance from `historical_df`. Do not modify MongoDB data or the CSVs.

### Expected result

- `historical_df` holds MongoDB records in verifiable chronological order.
- `X` has **exactly the five raw features**; `y` has observed waits in the same order.
- The six sets cover the whole history, no lost or duplicated observation. Dates disjoint and ordered past → future for all attractions.
- Indices of each `X_*` match its `y_*`. Validation/test data never used to learn an encoding or fit the model.
- Readable report justifying the split.

No model, no MAE, no One-Hot encoding in this task.

### Example output (fictional)

```text
                 Jours   Observations
Entraînement        70            210
Validation          15             45
Test                15             45

Colonnes de X : attraction_id, day_of_week, hour, weather, is_school_holiday
Cible : wait_time_minutes

Chevauchement des dates : aucun
Observations couvertes : 300 / 300
Attractions présentes dans chaque ensemble : 3
```

### Local check

A provided cell checks: `historical_df` non-empty with unique index and sorted normalised dates, three attractions; `X` columns exactly the five features in order, `X`/`y` index equal to `historical_df`; each set non-empty, aligned, unique indices drawn from the source, three attractions in each; total coverage with no loss/duplication; disjoint dates with max(train) < min(val) and max(val) < min(test); day counts within ±1 of 70/15/15 %. It does not prove data came from MongoDB or that no transformation was fitted before the split; staff review the code.

---

## Task 3 - Le cerveau du parc - Régression, baseline et modèle prédictif (16 pts)

Files: `model_pipeline/notebook_pipeline.ipynb, backend/assets/jurassic_model.joblib`

Train two approaches, compare errors fairly, save the one the future prediction service will use.

### Work

1. Create section `## 3. Le cerveau du parc - Régression, baseline et modèle prédictif`. Using the task 2 sets, train a **median baseline** `DummyRegressor(strategy="median")` and a **Random Forest regressor** `RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42)`. Keep them as scikit-learn pipelines `baseline_pipeline` and `forest_pipeline`.
2. For the forest, put **preprocessing in the pipeline**: encode `attraction_id`, `day_of_week`, `weather`; keep numeric `hour`, `is_school_holiday`. Unknown categories at prediction time must not raise errors. Learn all transformations and models on **`X_train`, `y_train` only**; do not modify the six task 2 sets.
3. Predict on **`X_val`**, compute **MAE in minutes** for both. Present results in `scores_validation` (columns `modele`, `mae_validation`) and `scores_attractions` (columns `attraction_id`, `mae_baseline`, `mae_forest`).
4. Keep the approach with the **lowest global validation MAE** (tie → baseline, explain). Store its name in `selected_name` (`Baseline` or `Random Forest`) and the trained pipeline in `best_pipeline`. **Without retraining**, evaluate only the selected pipeline on `X_test`: global MAE in `test_mae`, three per-attraction MAEs in `test_mae_par_attraction` (columns `attraction_id`, `mae_test`).
5. Export the selected pipeline with Joblib to **`backend/assets/jurassic_model.joblib`**: a dict with `pipeline`, `feature_columns` (the five `X_train` columns in order), `model_name`, `model_version` (non-empty id). Add a Markdown cell `### Choix du modèle et limites`: compare results, justify selection, explain what MAE measures, without presenting predictions as guaranteed waits.

Validation chooses the model; test only evaluates the chosen model and must not influence training, preprocessing or selection. No hyperparameter tuning here (Advanced).

### Expected result

- Two pipelines trained on the same train observations; forest respects the given parameters.
- `forest_pipeline` contains preprocessing + model and accepts the **five raw features**.
- `scores_validation` / `scores_attractions` in minutes.
- `selected_name`, `best_pipeline` match best validation score; `test_mae` and `test_mae_par_attraction` describe only that pipeline.
- The joblib file reloads and works without retraining.
- Short interpretation: model choice, errors per attraction, estimates are not guaranteed waits.

No minimum MAE required. Keep unrounded metrics in Python objects; round only for display.

### Example output (fictional)

```text
MAE sur la validation (minutes)
         modele  mae_validation
       Baseline            22.4
  Random Forest            11.6

MAE par service (minutes)
  attraction_id  mae_baseline  mae_forest
      service_a          25.0        14.0
      service_b          23.0        12.0
      service_c          19.2         8.8

Modèle retenu : Random Forest
MAE sur le test : 13.2 minutes
Artefact exporté : backend/assets/jurassic_model.joblib
```

### Local check

A provided cell verifies: pipelines types and params (`DummyRegressor` median, forest 100/12/42), fitted state, a single `ColumnTransformer` with `OneHotEncoder(handle_unknown="ignore")`, recomputed validation and per-attraction MAEs, selection on validation (tie → Baseline), finite non-negative test predictions, recomputed `test_mae` and per-attraction test MAEs, and the artifact (dict with the four keys, ordered columns, model name equals `selected_name`, non-empty string version, fitted Pipeline, identical predictions after reload). It does not prove `.fit()` used only train data. Security: only `joblib.load()` files you trust.

---

## Task 4 - FastAPI ouvre les portes - Le cerveau sort du laboratoire (18 pts)

Files: `backend/main.py, backend/requirements.txt, backend/tests/, backend/assets/jurassic_model.joblib`

Turn the trained pipeline into an HTTP API: clear contract, validated data, model reused without retraining.

### Work

1. In `backend/`, build a **FastAPI** app exposing `GET /health` and `POST /predict`. Load `assets/jurassic_model.joblib` **at server startup**. Reuse its pipeline, five input columns and metadata; no training from the API.
2. Define with **Pydantic** the input contract for the **four common visit conditions**: `day_of_week` (`Monday` to `Sunday`), `hour` (int 9-20), `weather` (`Sunny`, `Cloudy`, `Rainy`, `Storm`), `is_school_holiday` (int `0` or `1`). No extra fields, no out-of-contract categories or values. Invalid request → **HTTP 422**, model not called.
3. For a valid request, estimate waits for the **three attractions** (`t_rex_escape`, `raptor_river`, `jurassic_safari`) with the saved pipeline. Build the five features in the exact training schema and order, without duplicating encoding in the API. Return finite numeric durations in minutes, each identified by attraction.
4. **Stable output contract**: `POST /predict` returns `predictions` (three objects with `attraction_id` and `predicted_wait_time`), `model_name`, `model_version`. `GET /health` returns `status` = `"ok"` when the pipeline is available, plus `model_version`. If the model is unavailable, never return a false `"ok"`; handle errors without exposing technical traces.
5. In `backend/tests/`, write **HTTP tests** with `pytest` and `TestClient`: at least one valid request, at least three invalid inputs and the `/health` check. Check statuses, response format and estimates from the real artifact. Document dependencies in `backend/requirements.txt` and show the API can run locally.

Scope: API predicts and responds. MongoDB logging comes in task 5 and must not condition the routes yet. Frontend and Docker come later.

### Expected result

- FastAPI app runnable locally, routes documented in `/docs`.
- `GET /health` → `"status": "ok"` and `model_version`; not "ready" if the model can't load.
- `POST /predict` accepts **only the four fields**, rejects wrong input with **422**.
- Valid request → **three estimates**, non-negative, no NaN/inf, computed from raw features by the task 3 pipeline.
- Consistent JSON with `attraction_id`, real model name and version.
- Model loaded at startup and reused; no `.fit()`, no MongoDB dependency at this stage.
- Executable tests (health, nominal, validation errors); dependencies in `backend/requirements.txt`.

### Example (fictional values)

Request `POST /predict`:

```json
{
  "day_of_week": "Saturday",
  "hour": 14,
  "weather": "Sunny",
  "is_school_holiday": 1
}
```

Response HTTP 200:

```json
{
  "predictions": [
    {"attraction_id": "t_rex_escape", "predicted_wait_time": 75.5},
    {"attraction_id": "raptor_river", "predicted_wait_time": 42.0},
    {"attraction_id": "jurassic_safari", "predicted_wait_time": 28.5}
  ],
  "model_name": "Random Forest",
  "model_version": "demo-v1"
}
```

The same request with `"hour": 99` must be rejected with **HTTP 422**. Attraction order in the response is free.

### Local check

From `04-jurassic-wait/` (no Docker/MongoDB needed), a provided script uses `TestClient(app)` with `from backend.main import app`: checks `/health` (200, status ok, version equals artifact), `/predict` output keys exactly `predictions`/`model_name`/`model_version`, three predictions with exactly `attraction_id`/`predicted_wait_time`, values equal to `artifact["pipeline"].predict(...)` on a DataFrame built with `feature_columns` (attraction first), and five invalid payloads → 422 (`hour` 99, weather `Snowy`, holiday 2, extra field, missing `day_of_week`). Does not replace your own tests or a manual `/docs` try. Security: `joblib.load()` can execute code.

---

## Task 5 - Le carnet du gardien - Télémétrie et journalisation MongoDB (10 pts)

Files: `backend/main.py, backend/requirements.txt, backend/tests/, .env.example`

Equip the API with a prediction log: what was predicted, when, with which model version. **No information identifying visitors may be collected.**

### Work

1. **Connect FastAPI to MongoDB** via env var `MONGO_URI`. Use collection `jurassic_park.prediction_logs`, distinct from `historical_waits`. Config must work with the API run locally and later on the Docker network.
2. **Log each successful `POST /predict`**: **one document per request** with the four conditions in `input`, the three estimates in `predictions`, `model_name`, `model_version` and `timestamp_utc` stored as a **BSON UTC date**. Same attraction ids and values as the HTTP response.
3. **Preserve existing contracts**: valid request still returns the task 4 JSON; a request rejected with **422** is not logged. Store no identity, IP, geolocation or sensitive headers. Don't train or reload the model per call.
4. **Define and document MongoDB failure behaviour.** If the log write fails, the API answers **HTTP 503** with an actionable message, never announcing success. Detailed technical error stays server-side and must not expose the connection string or secrets.
5. **Check real behaviour**: at least two valid predictions and one invalid request, then inspect documents in MongoDB Compass or PyMongo. Simulate DB unavailability and add an HTTP test for it in `backend/tests/`. Briefly explain what the logs allow tracking and what they cannot yet measure.

The monitoring dashboard is **not** part of this task (Advanced). `prediction_logs` records **model estimates**, not actual observed waits.

### Expected result

- `POST /predict` keeps input contract and response format; MongoDB config without hard-coded URI/credentials.
- Valid call (200) creates **exactly one document** with `input`, `predictions` (3 attractions), `model_name`, `model_version`, `timestamp_utc`.
- `timestamp_utc` is a real **MongoDB Date** in UTC, not a string; stored values match the request and returned predictions.
- Invalid request → 422, no document. Logging failure → **503**.
- No secret or unnecessary personal data stored; errors handled; tests cover nominal case, validation, MongoDB outage.
- Short explanation distinguishing **traceability** from **measuring real accuracy**: without observed wait times afterwards, logs can't give a production MAE.

### Example document (fictional)

```javascript
{
  _id: ObjectId("665f00000000000000000001"),
  input: { day_of_week: "Saturday", hour: 14, weather: "Sunny", is_school_holiday: 1 },
  predictions: [
    { attraction_id: "t_rex_escape", predicted_wait_time: 82.0 },
    { attraction_id: "raptor_river", predicted_wait_time: 46.5 },
    { attraction_id: "jurassic_safari", predicted_wait_time: 27.0 }
  ],
  model_name: "Random Forest",
  model_version: "demo-v1",
  timestamp_utc: ISODate("2026-05-14T11:20:00Z")
}
```

### Local check

A provided script (using `TEST_MONGO_URI`, default `mongodb://127.0.0.1:27017`) posts one invalid request (422, count unchanged) and two valid ones (200, one new document each) and compares the latest document to the response: `input`, model name/version, three predictions with same values (abs_tol 0.01), `timestamp_utc` a `datetime` within 5 minutes of now (UTC), no forbidden keys (`ip`, `client_ip`, `email`, `name`, `user_id`, `geolocation`, `authorization`, `cookie`, `headers`).

**Outage test, separate**: with the API running, make MongoDB temporarily unavailable, send a valid `POST /predict`, check **503**, no false confirmation and server-side error handling; restore MongoDB and verify logging works again. Do not delete the collection to simulate an outage.

---

## Task 6 - Le panneau d'embarquement - Frontend React, Vite et Tailwind CSS (16 pts)

Files: `frontend/package.json, frontend/package-lock.json, frontend/src/, frontend/vite.config.*, backend/main.py, README.md`

Turn the prediction API into a complete user experience, without exposing model details or database access. A pleasant, responsive "digital boarding panel"; if the system is busy or down, visitors must understand immediately.

### Work

1. **Build the frontend in `frontend/`** with **React, Vite, Tailwind CSS**. Responsive page presenting Jurassic Wait and its three attractions: **T-Rex Escape**, **Raptor River**, **Jurassic Safari**. A visitor must understand its use without knowing ML.
2. **Form** for the four common conditions: weekday, hour **9 to 20**, weather, school holidays. Labels may be French, but sent values must match the `POST /predict` contract (`day_of_week`, `hour`, `weather`, `is_school_holiday`).
3. **Connect the form to FastAPI** with `fetch` **POST JSON**. API URL configurable for local and future deployment. Add the necessary **CORS** origins on the backend, not all origins indiscriminately. The browser must not use a Docker service name as a public address.
4. **Display the three estimates actually received in `predictions`**, mapping each `predicted_wait_time` to its attraction by `attraction_id`. Show durations **in minutes**, readable, and clearly state they are estimates from fictional data. No predefined values simulating a success.
5. **UI states**: initial, loading, success, validation or connection error. Prevent repeated submissions during a request. After an error the visitor understands and can retry. Check mobile and desktop rendering, and document in README how to start the frontend and use it with the local API.

Scope: the frontend **consumes the existing API**; no direct MongoDB, no Joblib loading, no local predictions. Nginx dockerisation comes in task 7.

### Expected result

- React/Vite/Tailwind app that runs locally; production build succeeds.
- Readable, responsive page with **three attractions**, understandable form, visible mention that estimates are fictional.
- One **`POST /predict`** per submission with the four contract fields and English categories even with French labels.
- Three result cards showing estimates **in minutes**, tied to correct attraction ids.
- Distinct **initial, loading, success, error** states; no infinite wait after API failure; retry possible. Old estimates must not pass for freshly computed ones after an error.
- Reusable API URL config, local CORS, run instructions in README. **No secret** in public Vite variables.

### Example (fictional)

```text
JURASSIC WAIT                 Préparez votre aventure

Jour : Samedi        Heure : 14 h
Météo : Ensoleillé  Vacances scolaires : Oui

[ Estimer les temps d'attente ]

T-Rex Escape          Environ 76 min
Raptor River          Environ 42 min
Jurassic Safari       Environ 29 min

Estimations calculées à partir de données fictives.
Les durées réelles peuvent varier.
```

Loading: "Calcul des estimations…". Failure: "Le service est momentanément indisponible. Réessayez."

### Local check

```bash
cd frontend
npm ci
npm run dev
# other terminal
npm run build
```

Browser scenarios: before input (no fake prediction); valid submit (one POST, three estimates); during request (loading, no multi-submit); new submit (refreshed results); API down (clear message, retry); HTTP 422/503 (error state, not shown as success); small screen (usable, no annoying horizontal scroll). Check the Network tab; map by `attraction_id`, not array position. If CORS refuses an origin, fix the backend config, don't disable browser security.

---

## Task 7 - Répétition générale - Docker Compose, intégration et recette technique (8 pts)

Files: `docker-compose.yml, backend/Dockerfile, backend/.dockerignore, frontend/Dockerfile, frontend/.dockerignore, frontend/ (Nginx config), README.md, .env.example, .github/workflows/`

Bring frontend, API and MongoDB together in a reproducible local platform, then run the technical acceptance.

### Work

1. **Finalise the Docker Compose stack** from task 0: three services `frontend` (React served by Nginx), `backend` (FastAPI + ML pipeline), `mongo`. Dockerfiles, `.dockerignore` files, config consistent with project dependencies. Frontend built for production, no Vite dev server in the final container.
2. **Service communication and availability.** The browser reaches the API through the frontend (e.g. Nginx proxy under `/api`), not Docker internal names. FastAPI reaches MongoDB over the Compose network, DB not publicly exposed. Keep the MongoDB volume, env vars without secrets in Git, add suitable healthchecks.
3. **Integrate the trained model.** Backend image has `backend/assets/jurassic_model.joblib` and loads it at startup (as in task 4). Stack startup must not rerun ETL or training. Document the initial data/artifact preparation on a fresh install.
4. **Basic CI** in `.github/workflows/`: on a Pull Request to `develop`, `preprod` or `main`, run backend Python tests and the frontend build. No production secrets or paid cloud services; if tests need MongoDB use an isolated test service or suitable simulation.
5. **End-to-end acceptance, documented in `README.md`**: stack launch, three attractions displayed, valid profile submitted, three estimates matching the API response, document created in `prediction_logs`, invalid input rejected, MongoDB outage handled. Verify data persists after stop/restart without deleting the volume.

Scope: local operation of the whole app. No cloud account, Advanced dashboard or automatic Docker image publishing needed.

### Expected result

- From `04-jurassic-wait/`, **`docker compose up --build -d`** starts the three services after the documented initial data/model preparation.
- **Frontend served by Nginx** from a React/Vite build; browser calls reach FastAPI routes through a browser-reachable address, never `backend:8000` directly.
- Backend uses the task 3 Joblib pipeline, no training at startup. `GET /health` reflects model availability; `POST /predict` keeps the task 4/5 contract.
- **MongoDB keeps** `historical_waits` and `prediction_logs` via a persistent volume; internal connection over the Compose network; port published locally only.
- Healthchecks distinguish "container started" from "service ready"; dependencies account for it; error messages leak no secret.
- A **Pull Request triggers CI** showing backend tests and frontend build results, without cloud credentials.
- Written, reproducible **acceptance**: valid request → three estimates and one log document; invalid → 422, no log; MongoDB outage → 503, then recovery; data survives an ordinary restart.

### Example (fictional)

```text
$ docker compose ps
NAME                 SERVICE    STATUS
jurassic-frontend   frontend   Up (healthy)
jurassic-backend    backend    Up (healthy)
jurassic-mongo      mongo      Up (healthy)

Navigateur : http://localhost:8080
Requête : POST /api/predict
Réponse : HTTP 200 - 3 estimations affichées
MongoDB : 1 document ajouté à prediction_logs

Requête invalide : HTTP 422 - 0 document ajouté
MongoDB indisponible : HTTP 503 - message d'erreur affiché
Après rétablissement : nouvelle prédiction et journalisation réussies

Pull Request vers develop : tests backend OK / build frontend OK
```

### Local check

```bash
docker compose config --quiet
docker compose up --build -d
docker compose ps
docker compose logs --tail=50 backend
```

Manual acceptance table: app opens with three attractions; `GET /health` via the public local address → 200 with consistent model version; valid form → one HTTP call, three estimates; exactly one new document in `jurassic_park.prediction_logs`; invalid hour or missing field → 422, no new document; MongoDB stopped → 503 with understandable UI message; MongoDB restarted → predictions and logging resume; stack stop/restart → history and logs still in the volume.

Simulate the outage with `docker compose stop mongo` then `docker compose start mongo`. Never use `docker compose down -v` (deletes named volumes). Check the real request URL and JSON in browser devtools; map cards by `attraction_id`. On GitHub, open a test PR to `develop` and verify backend and frontend jobs trigger, then check `preprod` and `main`. If a test depends on MongoDB it must be isolated so it doesn't pollute `prediction_logs`.
