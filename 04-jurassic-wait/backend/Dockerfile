# DRAFT (task 7). Assumptions:
#  - Build context is ./backend (compose: `build: ./backend`), so backend/.dockerignore applies.
#  - Code is copied to /app/backend so the module path matches local use and tests:
#    `from backend.main import app` / `uvicorn backend.main:app` from the project root.
#  - backend/assets/jurassic_model.joblib exists BEFORE the build
#    (no ETL or training at startup or build time).
#  - backend/main.py exposes `app` and GET /health; MONGO_URI is read from the environment.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Dependencies first for layer caching.
COPY requirements.txt /app/backend/requirements.txt
RUN pip install -r /app/backend/requirements.txt

# Application code and model artifact (assets/ is part of the context).
COPY . /app/backend

RUN useradd --system --create-home --uid 1000 appuser \
    && chown -R appuser /app
USER appuser

EXPOSE 8000

# Python stdlib healthcheck: python:slim has no curl.
HEALTHCHECK --interval=15s --timeout=5s --start-period=20s --retries=5 \
  CMD python -c "import urllib.request,sys; sys.exit(0 if urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3).status == 200 else 1)"

CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
