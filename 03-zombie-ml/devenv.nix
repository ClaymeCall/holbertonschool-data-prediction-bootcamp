{ pkgs, ... }:

{
  # Python 3.10–3.13 required by the subject
  languages.python = {
    enable = true;
    package = pkgs.python313;
    venv = {
      enable = true; # creates and activates .venv automatically
      requirements = ./requirements.txt;
    };
  };

  packages = with pkgs;[
    python313Packages.jupytext
    watchexec
  ];

  # `devenv up`: on each save of the .py, refresh and execute the paired .ipynb
  scripts.nb-refresh.exec = ''
    set -e
    jupytext --to ipynb --update notebooks/03_machine_learning.py \
      --output notebooks/03_machine_learning.ipynb
    jupyter nbconvert --to notebook --execute --allow-errors \
      --inplace notebooks/03_machine_learning.ipynb
  '';

  processes.notebook-watch.exec = ''
    watchexec --watch notebooks --exts py --debounce 500ms --postpone -- nb-refresh
  '';

  # `devenv up`: start JupyterLab on the notebook (opens the browser)
  processes.jupyter-lab.exec = ''
    # the .ipynb is generated from the .py; create it if it doesn't exist yet
    [ -f notebooks/03_machine_learning.ipynb ] || \
      jupytext --to ipynb notebooks/03_machine_learning.py --output notebooks/03_machine_learning.ipynb
    jupyter-lab notebooks/03_machine_learning.ipynb
  '';

  # Register the .venv kernel so Jupyter / VS Code can select it
  enterShell = ''
    python -m ipykernel install --user --name zombie-ml \
      --display-name "Python (.venv zombie-ml)" >/dev/null 2>&1 || true
    echo "Zombie ML env ready: $(python --version)"
  '';
}
