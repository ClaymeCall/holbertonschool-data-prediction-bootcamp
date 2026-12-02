# Zombie Survival – Machine Learning & Classification

Holberton School Toulouse – Data Prediction Bootcamp, project 03.
Author of the subject: Mathieu MOREL · Level: Novice · Tags: Python, pandas, scikit-learn

## Context

Day 47 after the collapse. A bunker's scientific cell recovers an old lab hard drive: the
archives of 1,000 people (age, running speed, weapon, rations) and one last field,
`survived`. You prepare the data with pandas, train a **logistic regression** and a
**decision tree** with scikit-learn, compare them with a **baseline**, and analyse their
errors (accuracy, recall, confusion matrix). The conclusions go into the *Rapport du
Bunker*.

> The 1,000 observations and the scenario are **entirely fictional**. `survived` is `0`
> (dead) or `1` (survivor) in the simulated archives. A class prediction is not a real
> probability of survival, a good score here proves nothing about reality, and the
> observed associations do not show causation. This project is about discovering Machine
> Learning and its limits, **not** about making decisions on real people.

## Tasks

| # | Task | Points |
|---|------|--------|
| 0 | Bunker preparation – environment | 7 |
| 1 | The bunker archives – target and features (`df`, `X`, `y`) | 10 |
| 2 | The language of machines – missing values and One-Hot Encoding | 15 |
| 3 | The great split – train/test (`X_train`, `X_test`, `y_train`, `y_test`) | 12 |
| 4 | First AI – logistic regression (`log_model`) | 10 |
| 5 | Second AI – decision tree (`tree_model`) | 10 |
| 6 | The verdict – baseline, accuracy and recall (`scores`) | 15 |
| 7 | Autopsy of errors – confusion matrix (`best_model`, `cm`) | 14 |
| 8 | Bunker report – what your AI is really worth | 7 |

Advanced tasks (9 to 13: tree feature importances, new fictional profiles, saving the
model, complexity experiments, Streamlit simulator) are unlocked on the intranet after the
mandatory tasks and are not scaffolded here.

## Repository layout

```txt
holbertonschool-data-prediction-bootcamp/
└── 03-zombie-ml/
    ├── data/
    │   ├── zombie_survival.csv        # provided – keep intact
    │   └── dictionnaire_donnees.md    # provided
    ├── notebooks/
    │   ├── 03_machine_learning.ipynb
    │   └── 03_machine_learning.py     # jupytext pair
    ├── assets/                        # Advanced 11 and 13 only
    ├── devenv.nix                     # Nix dev environment
    ├── raw-tasks.md                   # original task statements
    ├── .gitignore
    ├── requirements.txt
    └── README.md
```

## Setup

All commands are run from the `03-zombie-ml/` directory.

### With devenv (Nix)

```bash
cd 03-zombie-ml
devenv up
```

`devenv up` builds the environment (Python 3.13, `.venv`, `requirements.txt`) and starts:

- **jupyter-lab** on `notebooks/03_machine_learning.ipynb`;
- **notebook-watch**, which re-syncs and re-executes the `.ipynb` whenever the paired
  `notebooks/03_machine_learning.py` is saved (jupytext).

Stop with `Ctrl+C`. For a shell without servers: `devenv shell`.
In the notebook, pick the **Python (.venv zombie-ml)** kernel.

### Without devenv (Linux / macOS)

Requires Python 3.10–3.13.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pip check
jupyter-lab notebooks/03_machine_learning.ipynb
```

### Without devenv (Windows)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
jupyter-lab notebooks\03_machine_learning.ipynb
```

If the kernel is not listed, register it once:
`python -m ipykernel install --user --name zombie-ml`.

## Editing the notebook

The notebook is paired with `notebooks/03_machine_learning.py` through jupytext.
Saving the `.py` under `devenv up` refreshes and executes the `.ipynb`. Without devenv,
edit the `.ipynb`, or run `pip install jupytext` then
`jupytext --to ipynb --update notebooks/03_machine_learning.py`.

Each task section is followed by a `N.1 Tests` cell (the local check from the subject).
An `[OK]` result alone does not validate a task. Tests must be run in order: the task 1
test must run before task 2 transforms `X`.

## Data files

- `zombie_survival.csv` – 1,000 observations: `age`, `speed_kmh`, `weapon` (some missing),
  `rations`, `survived` (0 = dead, 1 = survivor).
- `dictionnaire_donnees.md` – field meanings.

Download them from the intranet project page into `data/`. Never modify them.

## Model limits

- Fictional data: scores say nothing about real survival.
- The test set is used both to compare and to pick between the two models, so the
  selected model's score is not an independent measure.
- Accuracy can be misleading with imbalanced classes: always read recall and the
  confusion matrix next to it.

## Rules of the game

- Never modify the source CSV.
- Never mix the target with the features. Train models on the training data only.
- Charts need a title, labelled axes and units; colour must not be the only cue.
- **Restart & Run All** before the final commit.

The full original statements are in [`raw-tasks.md`](./raw-tasks.md).
