# Holberton School Toulouse – Data Prediction Bootcamp

Solutions and working notes for the projects of the Data Prediction Bootcamp (Holberton
School Toulouse). Each numbered folder is one self-contained project with its own
`README.md`, `raw-tasks.md` (the original statements, in `raw_tasks.md` for project 04),
dependencies and [devenv](https://devenv.sh) environment. The datasets and scenarios are
fictional.

## Projects

| # | Project | Topic | Stack |
| :-- | :-- | :-- | :-- |
| 01 | [Operation Glitch](01-operation-glitch/) | Cleaning a corrupted retro-games catalogue and loading it into MongoDB (ETL) | pandas, MongoDB |
| 02 | [E-Sport Analytics](02-esport-analytics/) | Merging, filtering and visualising player and match data, with an executive report | pandas, Matplotlib, Seaborn |
| 03 | [Zombie ML](03-zombie-ml/) | Survival classification: baseline, logistic regression, decision tree, error analysis | pandas, scikit-learn |
| 04 | [Jurassic Wait](04-jurassic-wait/) | Wait-time regression, served by an API and a web UI, shipped with Docker Compose and CI | pandas, MongoDB, scikit-learn, FastAPI, React |

## Common Jupyter setup

Projects 01–03 (and the notebook part of 04) share the same workflow, defined in each
project's `devenv.nix`:

- **Python environment**: [`languages.python`](https://devenv.sh/languages/) creates a
  `.venv` and installs the project's requirements file automatically.
- **Paired notebook**: the notebook exists as a `.ipynb` and as a `.py` in the jupytext
  `py:percent` format ([jupytext docs](https://jupytext.readthedocs.io/)). The `.py` is the
  file edited by hand (clean diffs, any editor); the `.ipynb` is generated from it.
- **`nb-refresh` script** ([devenv scripts](https://devenv.sh/scripts/)): updates the
  `.ipynb` from the `.py`, then executes it with `jupyter nbconvert --execute`.
- **`devenv up`** ([devenv processes](https://devenv.sh/processes/)) starts
  `notebook-watch` (`watchexec` runs `nb-refresh` on every save of the `.py`) and
  `jupyter-lab` ([JupyterLab docs](https://jupyterlab.readthedocs.io/)) on the notebook.
- **Kernel**: the `enterShell` hook registers the `.venv` as a Jupyter kernel with
  `ipykernel` ([docs](https://ipython.readthedocs.io/en/stable/install/kernel_install.html)),
  named `Python (.venv <project>)`, so JupyterLab, VS Code or nvim plugins can select it.

### Usage

Requires [Nix](https://nixos.org/download/) and [devenv](https://devenv.sh/getting-started/).

```bash
cd 03-zombie-ml      # or any project folder
devenv up            # JupyterLab + auto-refresh on save of the .py
devenv shell         # alternative: just a shell with the environment
```

Without devenv, create a venv, `pip install -r requirements.txt` (project 04:
`model_pipeline/requirements.txt`), and edit the `.ipynb` directly.

### Per-project differences

| Project | Python | Notebook pair | Extras |
| :-- | :-- | :-- | :-- |
| 01 | 3.13 | `notebooks/01_data_cleaning` | MongoDB Compass, Docker Compose for MongoDB |
| 02 | 3.13 | `notebooks/02_esport_analysis` | `.venv` symlink to `.devenv/state/venv` |
| 03 | 3.13 | `notebooks/03_machine_learning` | – |
| 04 | 3.12 | `model_pipeline/notebook_pipeline` | Node.js 22, Docker Compose stack |
