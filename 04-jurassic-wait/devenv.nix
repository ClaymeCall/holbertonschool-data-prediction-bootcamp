{ pkgs, ... }:

{
  # Subject requires Python 3.11 or 3.12
  languages.python = {
    enable = true;
    package = pkgs.python312;
    venv = {
      enable = true; # creates and activates .venv automatically
      requirements = ./model_pipeline/requirements.txt;
    };
  };

  # Frontend: Node.js (compatible with Vite) + npm
  languages.javascript = {
    enable = true;
    package = pkgs.nodejs_22;
    npm.enable = true;
  };

  packages = with pkgs; [
    python312Packages.jupytext
    watchexec
  ];

  # `devenv up`: on each save of the .py, refresh and execute the paired .ipynb
  scripts.nb-refresh.exec = ''
    set -e
    jupytext --to ipynb --update model_pipeline/notebook_pipeline.py \
      --output model_pipeline/notebook_pipeline.ipynb
    jupyter nbconvert --to notebook --execute --allow-errors \
      --inplace model_pipeline/notebook_pipeline.ipynb
  '';

  processes.notebook-watch.exec = ''
    watchexec --watch model_pipeline --exts py --debounce 500ms --postpone -- nb-refresh
  '';

  # `devenv up`: start JupyterLab on the notebook (opens the browser)
  processes.jupyter-lab.exec = ''
    # the .ipynb is generated from the .py; create it if it doesn't exist yet
    [ -s model_pipeline/notebook_pipeline.ipynb ] || \
      jupytext --to ipynb model_pipeline/notebook_pipeline.py --output model_pipeline/notebook_pipeline.ipynb
    jupyter-lab model_pipeline/notebook_pipeline.ipynb
  '';

  # Register the .venv kernel so Jupyter / VS Code / nvim can select it
  enterShell = ''
    python -m ipykernel install --user --name jurassic-wait \
      --display-name "Python (.venv jurassic-wait)" >/dev/null 2>&1 || true
    echo "Jurassic Wait env ready: $(python --version), node $(node --version)"
  '';
}
