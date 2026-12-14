# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
# ---

# # Jurassic Wait - pipeline
# ## 0. Environment check

# %%
import os
import platform

import joblib
import matplotlib
import pandas as pd
import pymongo
import seaborn as sns
import sklearn

print("Python      :", platform.python_version())
print("pandas      :", pd.__version__)
print("scikit-learn:", sklearn.__version__)
print("pymongo     :", pymongo.__version__)
print("joblib      :", joblib.__version__)
print("matplotlib  :", matplotlib.__version__)
print("seaborn     :", sns.__version__)


# %% [markdown]
# ## 1. Les archives chaotiques - ETL et ingestion MongoDB
#
# Objectif : fiabiliser les trois historiques bruts, les consolider avec `attraction_id`
# puis les charger dans `jurassic_park.historical_waits`. Les CSV bruts ne sont jamais modifiés.

# %%
import os
from pathlib import Path

import pandas as pd

DATA_DIR = Path("data")
RAW_DIR = DATA_DIR / "raw"
ATTRACTIONS = ["t_rex_escape", "raptor_river", "jurassic_safari"]
LABELS = {"t_rex_escape": "T-Rex Escape", "raptor_river": "Raptor River", "jurassic_safari": "Jurassic Safari"}
WEATHERS = ["Sunny", "Cloudy", "Rainy", "Storm"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://127.0.0.1:27017")
DB_NAME, COLLECTION_NAME = "jurassic_park", "historical_waits"

# %% [markdown]
# ### 1.1 Audit des trois sources
#
# Lecture en `dtype=str` et sans conversion automatique des vides en NaN, pour voir les
# valeurs exactement telles qu'elles sont écrites dans les fichiers.

# %%
raw = {
    name: pd.read_csv(RAW_DIR / f"{name}.csv", dtype=str, keep_default_na=False)
    for name in ATTRACTIONS
}

DATE_ISO = r"^\d{4}-\d{2}-\d{2}$"
DATE_FR = r"^\d{2}/\d{2}/\d{4}$"

audit_rows = []
for name, df in raw.items():
    wait = pd.to_numeric(df["wait_time_minutes"], errors="coerce")
    hour = pd.to_numeric(df["hour"], errors="coerce")
    audit_rows.append({
        "attraction": name,
        "lignes": len(df),
        "colonnes": df.shape[1],
        "doublons exacts": int(df.duplicated().sum()),
        "day_of_week vide": int((df["day_of_week"].str.strip() == "").sum()),
        "date JJ/MM/AAAA": int(df["date"].str.match(DATE_FR).sum()),
        "date illisible": int((~df["date"].str.match(DATE_ISO) & ~df["date"].str.match(DATE_FR)).sum()),
        "météo non normalisée": int((~df["weather"].isin(WEATHERS)).sum()),
        "heure hors 9-20": int(((hour < 9) | (hour > 20) | hour.isna()).sum()),
        "attente < 0": int((wait < 0).sum()),
        "attente manquante/non num.": int(wait.isna().sum()),
    })
pd.DataFrame(audit_rows).set_index("attraction").T

# %%
for name, df in raw.items():
    print(f"=== {name} : {df.shape}")
    print("Valeurs vides par colonne :", df.apply(lambda c: c.str.strip() == "").sum().to_dict())
    print("Météo        :", df["weather"].value_counts().to_dict())
    print("Heures       :", sorted(df["hour"].unique(), key=int))
    print("Vacances     :", df["is_school_holiday"].value_counts().to_dict())
    print("Attente (min):", pd.to_numeric(df["wait_time_minutes"]).describe()[["min", "max", "mean"]].round(1).to_dict())

# %% [markdown]
# **Problèmes constatés (identiques sur les trois fichiers, 8 796 lignes brutes chacun)** :
#
# - **24 doublons exacts** par fichier ;
# - **météo mal normalisée** : casse et espaces parasites (` sunny `, ` storm `...) ;
# - **dates mixtes** : AAAA-MM-JJ et JJ/MM/AAAA (30 lignes par fichier au format français) ;
# - **`day_of_week` vide** sur 30 lignes par fichier (reconstructible depuis la date) ;
# - **heure hors plage** : la valeur 25 apparaît alors que les créneaux valides vont de 9 à 20 ;
# - **temps d'attente négatif** (4 lignes par fichier), donc invalide ;
# - types : tout est lu en texte, il faudra convertir en entiers et en `datetime`.
#
# Arithmétique de contrôle : 8 760 observations attendues par fichier après nettoyage
# (730 jours x 12 créneaux), soit 8 796 - 24 doublons - 8 heures 25 - 4 attentes négatives.

# %% [markdown]
# ### 1.2 Nettoyage
#
# Règles (chaque motif d'exclusion est compté pour le rapport) :
#
# 1. `weather` : `strip()` puis `capitalize()`, doit appartenir à {Sunny, Cloudy, Rainy, Storm}, sinon ligne invalide.
# 2. `date` : analyse stricte AAAA-MM-JJ, sinon JJ/MM/AAAA ; une date illisible rend la ligne invalide.
# 3. `day_of_week` : toujours recalculé depuis la date (comble les vides et corrige d'éventuelles incohérences).
# 4. `hour` entier dans 9..20, `is_school_holiday` dans {0, 1}, sinon invalide.
# 5. `wait_time_minutes` entier >= 0 conservé **tel quel** ; une valeur négative ou non numérique rend la ligne invalide. Aucune imputation, aucun clipping.
# 6. Doublons : supprimés **après** normalisation (deux lignes identiques à un format de date ou une casse près sont aussi des doublons). On garde la première occurrence.

# %%
def parse_dates(series: pd.Series) -> pd.Series:
    """Parse AAAA-MM-JJ puis JJ/MM/AAAA ; NaT si illisible. Strict, pas de devinette."""
    s = series.str.strip()
    iso = pd.to_datetime(s, format="%Y-%m-%d", errors="coerce")
    fr = pd.to_datetime(s, format="%d/%m/%Y", errors="coerce")
    return iso.fillna(fr)


def clean_attraction(name: str, df: pd.DataFrame):
    """Retourne (dataframe propre, dict de compteurs de lignes écartées par motif)."""
    out = df.copy()
    stats = {"lues": len(out)}

    out["weather"] = out["weather"].str.strip().str.capitalize()
    out["date"] = parse_dates(out["date"])
    out["hour"] = pd.to_numeric(out["hour"].str.strip(), errors="coerce")
    out["is_school_holiday"] = pd.to_numeric(out["is_school_holiday"].str.strip(), errors="coerce")
    out["wait_time_minutes"] = pd.to_numeric(out["wait_time_minutes"].str.strip(), errors="coerce")

    valid = (
        out["weather"].isin(WEATHERS)
        & out["date"].notna()
        & out["hour"].between(9, 20)
        & out["is_school_holiday"].isin([0, 1])
        & (out["wait_time_minutes"] >= 0)
        & (out["wait_time_minutes"] % 1 == 0)
    )
    stats["invalides"] = int((~valid).sum())
    out = out[valid].copy()

    # day_of_week est reconstruit depuis la date (valide à ce stade)
    out["day_of_week"] = out["date"].dt.day_name()

    for col in ["hour", "is_school_holiday", "wait_time_minutes"]:
        out[col] = out[col].astype("int64")
    out.insert(0, "attraction_id", name)

    before = len(out)
    out = out.drop_duplicates()
    stats["doublons exacts"] = before - len(out)
    # Doublons de clé avec valeurs différentes : on garde la première occurrence, et on les compte
    before = len(out)
    out = out.drop_duplicates(subset=["attraction_id", "date", "hour"], keep="first")
    stats["doublons de clé"] = before - len(out)
    stats["conservées"] = len(out)
    return out.reset_index(drop=True), stats


cleaned, stats_by_attraction = {}, {}
for name, df in raw.items():
    cleaned[name], stats_by_attraction[name] = clean_attraction(name, df)

pd.DataFrame(stats_by_attraction).T.rename(index=LABELS)

# %% [markdown]
# ### 1.3 Consolidation et contrôles

# %%
COLUMNS = ["attraction_id", "date", "day_of_week", "hour", "weather", "is_school_holiday", "wait_time_minutes"]
consolidated = pd.concat(cleaned.values(), ignore_index=True)[COLUMNS]

key = ["attraction_id", "date", "hour"]
assert not consolidated.duplicated(subset=key).any(), "clé (attraction_id, date, hour) non unique"
assert consolidated[COLUMNS].notna().all().all(), "valeurs manquantes"
assert set(consolidated["attraction_id"]) == set(ATTRACTIONS)
assert set(consolidated["weather"]) <= set(WEATHERS)
assert set(consolidated["day_of_week"]) <= set(DAYS)
assert consolidated["hour"].between(9, 20).all()
assert consolidated["is_school_holiday"].isin([0, 1]).all()
assert (consolidated["wait_time_minutes"] >= 0).all()
assert (consolidated["day_of_week"] == consolidated["date"].dt.day_name()).all()

print("Dataset consolidé :", consolidated.shape)
print(consolidated.dtypes)
print(consolidated.groupby("attraction_id").size())
print("Période :", consolidated["date"].min().date(), "->", consolidated["date"].max().date())
consolidated.head()

# %% [markdown]
# ### 1.4 Chargement MongoDB
#
# Conversion en documents BSON : `date` en `datetime` (PyMongo l'enregistre en UTC ; ici minuit),
# entiers Python natifs (`int`) pour `hour`, `is_school_holiday` et `wait_time_minutes`.
# Seule la collection `historical_waits` est touchée. URI lue dans `MONGO_URI`.


# %%
from pymongo import MongoClient

client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
client.admin.command("ping")
collection = client[DB_NAME][COLLECTION_NAME]


def to_documents(df: pd.DataFrame) -> list:
    """DataFrame -> liste de dicts avec types Python natifs compatibles BSON."""
    return [
        {
            "attraction_id": str(r.attraction_id),
            "date": r.date.to_pydatetime(),
            "day_of_week": str(r.day_of_week),
            "hour": int(r.hour),
            "weather": str(r.weather),
            "is_school_holiday": int(r.is_school_holiday),
            "wait_time_minutes": int(r.wait_time_minutes),
        }
        for r in df.itertuples(index=False)
    ]


documents = to_documents(consolidated)
print(len(documents), "documents prêts ; exemple :", documents[0])

# %% [markdown]
# #### TODO (apprenant) - Index unique composé
#
# Créer l'index **unique** sur la clé logique (`attraction_id`, `date`, `hour`) pour que
# l'unicité soit garantie par la base elle-même.

# %%
# TODO 1 : créer l'index unique composé sur (attraction_id, date, hour).
# Indice : collection.create_index([...], unique=True, name=...) ; l'opération est
# elle-même idempotente si l'index existe déjà avec les mêmes paramètres.
collection.create_index(
    [("attraction_id", 1), ("date", 1), ("hour", 1)],
    unique=True,
    name="uniq_attraction_date_hour",
)
print(collection.index_information())


# %% [markdown]
# #### TODO (apprenant) - Stratégie d'écriture idempotente
#
# Écrire les `documents` dans `historical_waits` de façon à pouvoir relancer la cellule
# sans créer de doublon et sans vider d'autre collection.

# %%
from pymongo import ReplaceOne


def write_documents(docs: list):
    """Upsert idempotent : chaque document remplace la ligne de même clé, ou l'insère."""
    ops = [
        ReplaceOne(
            {"attraction_id": d["attraction_id"], "date": d["date"], "hour": d["hour"]},
            d,
            upsert=True,
        )
        for d in docs
    ]
    return collection.bulk_write(ops, ordered=False)


result = write_documents(documents)
print(
    f"insérés : {result.upserted_count} | trouvés : {result.matched_count} "
    f"| modifiés : {result.modified_count}"
)


# %% [markdown]
# ### 1.5 Rapport ETL et vérification de ré-import

# %%
report = pd.DataFrame(stats_by_attraction).T
report["doublons"] = report["doublons exacts"] + report["doublons de clé"]
report = report[["lues", "conservées", "doublons", "invalides"]].astype(int)
report.loc["TOTAL"] = report.sum()
report.index = [LABELS.get(i, i) for i in report.index]
assert (report["lues"] == report["conservées"] + report["doublons"] + report["invalides"]).all()
print("Audit des archives")
print(report.rename(columns=str.capitalize))

count_after_import = collection.count_documents({})
print(f"\nCollection : {DB_NAME}.{COLLECTION_NAME}")
print("Documents après import     :", count_after_import)
assert count_after_import == len(consolidated), (
    "la collection ne correspond pas au jeu nettoyé (TODO 1 et 2 faits ?)"
)

# %% [markdown]
# Ré-import : relancer les cellules TODO 1 et TODO 2, puis exécuter la cellule suivante.
# Pour la tester d'un seul coup, factoriser l'écriture dans une fonction et l'appeler une
# seconde fois avant de recompter.

# %%
count_after_reimport = collection.count_documents({})
dup_keys = list(collection.aggregate([
    {"$group": {"_id": {"a": "$attraction_id", "d": "$date", "h": "$hour"}, "n": {"$sum": 1}}},
    {"$match": {"n": {"$gt": 1}}},
]))
print("Documents après réimport   :", count_after_reimport)
print("Doublons de clé détectés   :", len(dup_keys))
assert count_after_reimport == count_after_import and not dup_keys

# %% [markdown]
# ## 2. Les indices du passé - Feature Engineering et séparation chronologique
#
# La durée observée n'est connue qu'*après* le passage des visiteurs : elle est la cible, jamais une
# entrée. Un mélange aléatoire des dates ferait apprendre le modèle sur des périodes qu'il devrait
# encore découvrir : on sépare donc le passé (entraînement) de l'évaluation (validation, test).

# %% [markdown]
# ### 2.1 Lecture de `historical_waits` et tri chronologique

# %%
historical_df = (
    pd.DataFrame(list(collection.find({}, {"_id": 0})))
    .sort_values(["date", "hour", "attraction_id"])
    .reset_index(drop=True)
)
print(historical_df.shape, historical_df["date"].min().date(), "->", historical_df["date"].max().date())
historical_df.head()

# %% [markdown]
# ### 2.2 Cible `y` et variables explicatives `X`
#
# `X` : exactement les cinq variables brutes (l'encodage viendra dans le pipeline scikit-learn).
# La date ordonne l'historique mais n'est pas une entrée ; `_id` et la cible sont exclus de `X`.

# %%
FEATURES = ["attraction_id", "day_of_week", "hour", "weather", "is_school_holiday"]
X = historical_df[FEATURES]
y = historical_df["wait_time_minutes"]
print("Colonnes de X :", ", ".join(X.columns))
print("Cible         :", y.name)

# %% [markdown]
# ### 2.3 Séparation chronologique par jours (~70 % / 15 % / 15 %)
#
# On découpe la liste triée des jours distincts : un jour entier appartient à un seul ensemble,
# et les trois attractions partagent les mêmes périodes. Passé -> entraînement, puis validation,
# puis test.

# %%
days = sorted(historical_df["date"].unique())
n_days = len(days)
i_train, i_val = round(n_days * 0.70), round(n_days * 0.85)
train_days, val_days, test_days = days[:i_train], days[i_train:i_val], days[i_val:]

# %% [markdown]
# ### 2.4 Les six ensembles (indices conservés)
#
# Sélection par masque sur la date : les indices restent ceux de `historical_df`
# (traçabilité), `X` et `y` restent alignés, les variables restent brutes.

# %%
m_train = historical_df["date"].isin(train_days)
m_val = historical_df["date"].isin(val_days)
m_test = historical_df["date"].isin(test_days)

X_train, y_train = X[m_train], y[m_train]
X_val, y_val = X[m_val], y[m_val]
X_test, y_test = X[m_test], y[m_test]

# %% [markdown]
# ### 2.5 Rapport de séparation

# %%
splits = {
    "Entraînement": (train_days, X_train),
    "Validation": (val_days, X_val),
    "Test": (test_days, X_test),
}
split_report = pd.DataFrame(
    {
        name: {
            "Début": d[0].date(),
            "Fin": d[-1].date(),
            "Jours": len(d),
            "Observations": len(Xs),
            "Attractions": Xs["attraction_id"].nunique(),
        }
        for name, (d, Xs) in splits.items()
    }
).T
print(split_report)
print("\nChevauchement des dates :", "aucun" if not (
    set(train_days) & set(val_days) or set(val_days) & set(test_days) or set(train_days) & set(test_days)
) else "OUI")
print("Observations couvertes  :", len(X_train) + len(X_val) + len(X_test), "/", len(historical_df))

# %% [markdown]
# **Pourquoi séparer validation et test de l'entraînement ?** Le modèle ne doit jamais être évalué sur
# des données qui ont servi à l'ajuster (encodage ou apprentissage) : le score serait trop optimiste.
# La validation sert à comparer et choisir un modèle ; le test, touché une seule fois sur le modèle
# retenu, donne une estimation honnête de sa performance sur des jours encore inconnus.

# %% [markdown]
# ## 3. Le cerveau du parc - Régression, baseline et modèle prédictif
#
# Deux approches entraînées sur les mêmes observations d'entraînement : une baseline médiane
# et une forêt aléatoire. Tout l'apprentissage (encodage compris) se fait sur `X_train`, `y_train`.

# %% [markdown]
# ### 3.1 Les deux pipelines

# %%
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder

CATEGORICAL = ["attraction_id", "day_of_week", "weather"]

baseline_pipeline = Pipeline([("model", DummyRegressor(strategy="median"))])
baseline_pipeline.fit(X_train, y_train)

preprocessing = ColumnTransformer(
    [("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL)],
    remainder="passthrough",  # hour et is_school_holiday restent numériques
)
forest_pipeline = Pipeline(
    [
        ("prep", preprocessing),
        ("model", RandomForestRegressor(n_estimators=100, max_depth=12, random_state=42)),
    ]
)
forest_pipeline.fit(X_train, y_train)

# %% [markdown]
# ### 3.2 MAE sur la validation (minutes)

# %%
mae_baseline = mean_absolute_error(y_val, baseline_pipeline.predict(X_val))
mae_forest = mean_absolute_error(y_val, forest_pipeline.predict(X_val))

scores_validation = pd.DataFrame(
    {"modele": ["Baseline", "Random Forest"], "mae_validation": [mae_baseline, mae_forest]}
)


def mae_by_attraction(pipeline, X_set, y_set, column):
    pred = pd.Series(pipeline.predict(X_set), index=X_set.index)
    return pd.Series(
        {
            att: mean_absolute_error(y_set[X_set["attraction_id"] == att], pred[X_set["attraction_id"] == att])
            for att in ATTRACTIONS
        },
        name=column,
    )


scores_attractions = (
    pd.concat(
        [
            mae_by_attraction(baseline_pipeline, X_val, y_val, "mae_baseline"),
            mae_by_attraction(forest_pipeline, X_val, y_val, "mae_forest"),
        ],
        axis=1,
    )
    .rename_axis("attraction_id")
    .reset_index()
)
print("MAE sur la validation (minutes)")
print(scores_validation.round(2).to_string(index=False))
print("\nMAE par attraction (minutes)")
print(scores_attractions.round(2).to_string(index=False))

# %% [markdown]
# ### 3.3 Sélection sur la validation, évaluation unique sur le test
#
# Le modèle retenu est celui de plus faible MAE de validation (égalité -> baseline, le plus simple).
# Le test n'évalue que ce modèle, sans réentraînement.

# %%
selected_name = "Random Forest" if mae_forest < mae_baseline else "Baseline"
best_pipeline = forest_pipeline if selected_name == "Random Forest" else baseline_pipeline

test_mae = mean_absolute_error(y_test, best_pipeline.predict(X_test))
test_mae_par_attraction = (
    mae_by_attraction(best_pipeline, X_test, y_test, "mae_test").rename_axis("attraction_id").reset_index()
)
print("Modèle retenu :", selected_name)
print(f"MAE sur le test : {test_mae:.1f} minutes")
print(test_mae_par_attraction.round(2).to_string(index=False))

# %% [markdown]
# ### 3.4 Export de l'artefact

# %%
import joblib

MODEL_VERSION = "v1"
ARTIFACT_PATH = Path("..") / "backend" / "assets" / "jurassic_model.joblib"
ARTIFACT_PATH.parent.mkdir(parents=True, exist_ok=True)

artifact = {
    "pipeline": best_pipeline,
    "feature_columns": list(X_train.columns),
    "model_name": selected_name,
    "model_version": MODEL_VERSION,
}
joblib.dump(artifact, ARTIFACT_PATH)

# Rechargement : mêmes prédictions, sans réentraînement.
reloaded = joblib.load(ARTIFACT_PATH)  # ne charger que des fichiers de confiance
assert (reloaded["pipeline"].predict(X_test) == best_pipeline.predict(X_test)).all()
print("Artefact exporté :", ARTIFACT_PATH, "|", reloaded["model_name"], reloaded["model_version"])

# %% [markdown]
# ### Choix du modèle et limites
#
# **Comparaison.** Sur la validation, la forêt aléatoire obtient une MAE d'environ 8,3 minutes contre
# environ 19,6 pour la baseline médiane ; elle fait mieux pour les trois attractions (T-Rex Escape reste
# la plus difficile à prédire, Jurassic Safari la plus facile). Le modèle retenu est donc la forêt,
# choisie **uniquement sur la validation** ; sur le test, évalué une seule fois sans réentraînement,
# sa MAE est d'environ 7,7 minutes, du même ordre qu'en validation.
#
# **Ce que mesure la MAE.** L'erreur absolue moyenne, en minutes, entre l'attente prédite et l'attente
# observée : « en moyenne, l'estimation s'écarte d'environ 8 minutes ». Elle ne dit rien d'une journée
# précise et ne pénalise pas davantage les grosses erreurs.
#
# **Limites.** Les données sont fictives et la météo est saisie par l'utilisateur ; une bonne performance
# sur l'historique ne prouve pas la fiabilité dans un vrai parc. Les prédictions sont des estimations, pas
# des durées garanties.
