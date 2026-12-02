# E-Sport Analytics – Data Analysis & Visualization

Holberton School Toulouse – Data Prediction Bootcamp, project 02.
Author of the subject: Mathieu MOREL · Level: Amateur · Tags: Python, pandas, Matplotlib, Seaborn

## Context

You join the analytics unit of a professional E-sport organisation. Two files describe
the season: a player directory and a history of individual performances. You merge them,
isolate the **Pro** circuit, compute reliable indicators (win rate, mean damage, sample
size) and build visualisations with pandas, Matplotlib and Seaborn. The conclusions go
into an executive report for the management.

> The data is **fictional**. `esport_matches.csv` holds 800 *individual performances*
> (one player in one match), not 800 full team matches. `salary_usd` belongs to the
> player, its period (monthly/yearly) is not specified.

## Tasks

| # | Task | Points |
|---|------|--------|
| 0 | Work environment and dependencies | 5 |
| 1 | First look at the datasets | 10 |
| 2 | The big merge (inner join → `df_full`) | 15 |
| 3 | The elite filter (`df_pro`) | 10 |
| 4 | Reveal the meta (`groupby` → `meta_stats`) | 15 |
| 5 | Dataviz 1: popularity bar chart (`fig_popularity`) | 10 |
| 6 | Dataviz 2: win rate bar chart (`fig_winrate`) | 10 |
| 7 | Dataviz 3: damage vs salary scatter plot (`fig_scatter`) | 10 |
| 8 | Executive report | 15 |

## Repository layout

```txt
holbertonschool-data-prediction-bootcamp/
└── 02-esport-analytics/
    ├── data/
    │   ├── esport_players.csv         # provided – keep intact
    │   ├── esport_matches.csv         # provided – keep intact
    │   └── dictionnaire_donnees.md    # provided
    ├── notebooks/
    │   ├── 02_esport_analysis.ipynb
    │   └── 02_esport_analysis.py      # jupytext pair
    ├── assets/                        # bonus only
    ├── devenv.nix                     # Nix dev environment
    ├── raw-tasks.md                   # original task statements
    ├── .gitignore
    ├── requirements.txt
    ├── README.md
    ├── report_generator.py            # bonus only
    └── app.py                         # bonus only
```

## Setup

All commands are run from the `02-esport-analytics/` directory.

### With devenv (Nix)

```bash
cd 02-esport-analytics
devenv up
```

`devenv up` builds the environment (Python 3.13, `.venv`, `requirements.txt`) and starts:

- **jupyter-lab** on `notebooks/02_esport_analysis.ipynb`;
- **notebook-watch**, which re-syncs and re-executes the `.ipynb` whenever the paired
  `notebooks/02_esport_analysis.py` is saved (jupytext).

Stop with `Ctrl+C`. For a shell without servers: `devenv shell`.
In the notebook, pick the **Python (.venv esport-analytics)** kernel.

### Without devenv (Linux / macOS)

Requires Python 3.10–3.13.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pip check
jupyter-lab notebooks/02_esport_analysis.ipynb
```

### Without devenv (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter-lab notebooks\02_esport_analysis.ipynb
```

If the kernel is not listed, register it once:
`python -m ipykernel install --user --name esport-analytics`.

## Editing the notebook

The notebook is paired with `notebooks/02_esport_analysis.py` through jupytext.
Saving the `.py` under `devenv up` refreshes and executes the `.ipynb`. Without devenv,
edit the `.ipynb`, or run `pip install jupytext` then
`jupytext --to ipynb --update notebooks/02_esport_analysis.py`.

Each task section is followed by a `N.1 Tests` cell (the local check from the subject).
An `[OK]` result alone does not validate a task.

## Data files

- `esport_players.csv` – 50 players (`player_id`, `pseudo`, `team`, `salary_usd`).
- `esport_matches.csv` – 800 individual performances (`match_id`, `player_id`, `champion`,
  `division`, `kills`, `deaths`, `damage`, `win`).
- `dictionnaire_donnees.md` – field meanings and limits of the observations.

Download them from the intranet project page into `data/`. Never modify them.

## Rules of the game

- Never modify the source CSVs.
- Structure the notebook with Markdown headings and written observations.
- Charts need a title, labelled axes and units; colour must not be the only cue.
- **Restart & Run All** before the final commit.

The full original statements are in [`raw-tasks.md`](./raw-tasks.md).
