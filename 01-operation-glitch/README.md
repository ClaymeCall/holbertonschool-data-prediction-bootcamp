# Operation Glitch – Data Cleaning & ETL

Holberton School Toulouse – Data Prediction Bootcamp, project 01.
Author of the subject: Mathieu MOREL · Level: Amateur · Tags: Python, MongoDB

## Context

You join **Retro-Glitch Corp**, a retro video game distributor. Its legacy catalogue export,
`retro_games_corrupted.csv`, is full of missing values, inconsistent titles, mixed date
formats, duplicates and impossible prices. Your job is to build an **ETL pipeline**
(Extract, Transform, Load): load the CSV, clean it with pandas in a Jupyter notebook, then
load the result into a **MongoDB** collection. `clean_games.csv` is only a control export;
the database is the final deliverable.

> The dataset is synthetic: dates and prices are fictional.

## What this project helps you learn

- Python **virtual environments** and selecting the right Jupyter kernel
- What a Jupyter Notebook, a pandas `DataFrame` and a `Series` are
- Auditing a CSV *before* modifying it
- Missing value vs. duplicated row vs. outlier
- Why the **median** can beat the **mean** (extreme prices)
- Why you never invent a value for an unknown date (`NaT` is not an error)
- Validating that a cleaned dataset is reliable enough to reuse
- **ETL**: the role of Extract, Transform and Load
- SQL tables vs. NoSQL document collections
- Importing data from Python into MongoDB (PyMongo) and verifying the import
- Adapting types for BSON (dates, `None`/`null`)
- Making an import **idempotent** (re-running does not create duplicates)

## Tasks

| # | Task | Points |
|---|------|--------|
| 0 | Work environment setup (venv, requirements, .gitignore, README) | 5 |
| 1 | Import and initial audit | 10 |
| 2 | Exact duplicates | 10 |
| 3 | Text standardisation of `Title` | 9 |
| 4 | Missing values (`Genre` → `Unknown`, `Price_Eur` → median) | 10 |
| 5 | Date conversion (`NaT` for unknown) | 15 |
| 6 | Price outliers (0 < price < 1000) and second duplicate pass | 15 |
| 7 | Export `data/clean_games.csv` and report | 1 |
| 8 | Load the catalogue into MongoDB (idempotent) | 15 |

The full original statements are in [`raw-tasks.md`](./raw-tasks.md).

## Repository layout

```txt
holbertonschool-data-prediction-bootcamp/
└── 01-operation-glitch/
    ├── data/
    │   ├── retro_games_corrupted.csv  # provided – keep intact
    │   └── clean_games.csv            # to generate
    ├── notebooks/
    │   └── 01_data_cleaning.ipynb
    ├── assets/
    │   └── captures/                  # Compass screenshots (task 8)
    ├── docker-compose.yml             # provided – local MongoDB
    ├── devenv.nix                     # Nix dev environment
    ├── .gitignore
    ├── requirements.txt
    ├── README.md
    ├── raw-tasks.md
    ├── cleaner.py                     # bonus only
    └── app.py                         # bonus only
```

## Setup

All commands are run from the `01-operation-glitch/` directory.

### With devenv (Nix)

```bash
cd 01-operation-glitch
devenv up
```

`devenv up` builds the environment (Python 3.13, `.venv`, `requirements.txt`) and starts:

- **jupyter-lab** on `notebooks/01_data_cleaning.ipynb` (opens in your browser);
- **notebook-watch**, which re-syncs and re-executes the `.ipynb` whenever the paired
  `notebooks/01_data_cleaning.py` is saved (jupytext).

Stop everything with `Ctrl+C`. For a shell with the tools but no servers: `devenv shell`.
In the notebook, pick the **Python (.venv operation-glitch)** kernel.

### Without devenv (Linux / macOS)

Requires Python 3.10–3.13.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter-lab notebooks/01_data_cleaning.ipynb
```

### Without devenv (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter-lab notebooks\01_data_cleaning.ipynb
```

If the `.venv` kernel is not listed in the notebook, register it once:
`python -m ipykernel install --user --name operation-glitch`.

## Workflow

1. **Environment**: follow the Setup section above.
2. **Notebook (tasks 1–7)**: run `notebooks/01_data_cleaning.ipynb` top to bottom
   (*Kernel → Restart Kernel and Run All Cells*). It reads `data/retro_games_corrupted.csv`,
   audits and cleans it, and writes `data/clean_games.csv`.
3. **MongoDB (task 8)**: start the database, then run the load section of the notebook.
   The load is idempotent: re-running it does not create duplicates.
4. **Shutdown**: `docker compose down` (add `-v` to also delete the stored data).

### Editing the notebook

The notebook is paired with `notebooks/01_data_cleaning.py` through jupytext.

- **With devenv**: edit either file; saving the `.py` refreshes and executes the `.ipynb`
  automatically (`devenv up`).
- **Without devenv**: edit the `.ipynb` directly. To use the `.py` instead, run
  `pip install jupytext`, then
  `jupytext --to ipynb --update notebooks/01_data_cleaning.py`.

### MongoDB (task 8, with or without devenv)

Requires Docker.

```bash
docker compose up -d
docker compose ps
# Compass: mongodb://localhost:27017  →  retro_games  →  clean_games
```

## Files to supply yourself

- `data/retro_games_corrupted.csv` – download from the intranet project page (do not edit it).
- `docker-compose.yml` – provided on the intranet for task 8.

## Rules of the game

- Never modify the source CSV; every transformation must be reproducible in the notebook.
- Organise the notebook with Markdown headings and keep outputs visible.
- Respect the task order; bonuses do not count toward the core validation.
- An unknown date stays unknown (`NaT`).
