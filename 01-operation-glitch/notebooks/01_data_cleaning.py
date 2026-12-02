# ---
# jupyter:
#   jupytext:
#     cell_metadata_filter: -all
#     formats: ipynb,py:percent
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.6
# ---

# %% [markdown]
# # Operation Glitch – Data Cleaning & ETL
# Retro-Glitch Corp – pipeline ETL : `retro_games_corrupted.csv` → pandas → MongoDB.

# %% [markdown]
# ## 1. Audit initial

# %%
import pandas as pd

df = pd.read_csv("../data/retro_games_corrupted.csv")

# repr() wraps each value in quotes so leading/trailing spaces are visible
df.head(5).map(repr)

# %% [markdown]
# ### Mes observations
#
# - Pas de convention dans les titres : Parfois en majuscules, parfois en minuscules, parfois capitalisé, parfois avec des leading/trailing spaces
# - Présence de valeurs vides/NaN
# - Format de dates disparates : 27/02/1994, Sep 30, 1986

# %% [markdown]
# ## 1.1 Test de l'audit initial
# %%
from pathlib import Path
import pandas as pd

# Localiser le fichier source
chemins = [
    Path("../data/retro_games_corrupted.csv"),
    Path("data/retro_games_corrupted.csv"),
]

fichier = next(
    (p for p in chemins if p.is_file()),
    None
)

# 1. Vérifier le DataFrame
df_ok = (
    isinstance(globals().get("df"), pd.DataFrame)
    and not df.empty
)

print(
    "[OK] DataFrame df accessible"
    if df_ok
    else "[ERREUR] df absent, vide ou incorrect"
)

# 2. Comparer avec le fichier d'origine
if fichier is None:
    print("[ERREUR] Fichier source introuvable")

elif df_ok:
    source_df = pd.read_csv(fichier)

    structure_ok = (
        df.shape == source_df.shape
        and list(df.columns) == list(source_df.columns)
    )

    print(
        "[OK] Structure du CSV respectée"
        if structure_ok
        else "[ERREUR] Dimensions ou colonnes incorrectes"
    )

    # 3. Vérifier que les données sont intactes
    donnees_ok = df.equals(source_df)

    print(
        "[OK] Données d'origine conservées"
        if donnees_ok
        else "[ERREUR] Le DataFrame a été modifié"
    )


# %% [markdown]
# ## 2. Doublons

# %%
# Doublons exacts : toutes les colonnes identiques (la 1re occurrence n'est pas comptée)
duplicate_count = df.duplicated().sum()
print(f"Count of duplicates : {duplicate_count}")

# Exemples : toutes les lignes concernées (originales + copies), regroupées
print(df[df.duplicated(keep=False)].sort_values(list(df.columns)).head(10).to_string())

# Suppression (on garde la 1re occurrence)
df = df.drop_duplicates().reset_index(drop=True)
print(f"Lignes restantes : {len(df)}")

# %% [markdown]
# Deux jeux avec le même titre ne sont pas forcément des doublons parfaits car ils peuvent différer dans une autre colonne.

# %% [markdown]
# ## 3. Titres harmonisés

# %%
exceptions_official_titles = [
    "Final Fantasy VII",
    "Street Fighter II",
    "GoldenEye 007",
    "Pokémon Red",
    "Pac-Man",
    "Sonic the Hedgehog",
    "The Legend of Zelda",
]

# TODO: espaces, casse, noms particuliers préservés, titres distincts
df["Title"] = df["Title"].str.strip() # Remove leading/trailing spaces
df["Title"] = df["Title"].str.replace(r"\s+", " ", regex=True) # Remove duplicate spaces

exceptions = {title.casefold(): title for title in exceptions_official_titles}

def normalize_title(title):
    if pd.isna(title):  # keep missing titles as-is (casefold would crash on NaN)
        return title
    return exceptions.get(title.casefold(), title.title())

df["Title"] = df["Title"].map(normalize_title)

# Titres distincts après transformation
titres_distincts = sorted(df["Title"].dropna().unique())
print(f"{len(titres_distincts)} titres distincts :")
for t in titres_distincts:
    print(repr(t))

# %% [markdown]
# ### Limite d'une normalisation automatique naïve
#
# `str.title()` met une majuscule à chaque mot sans comprendre le sens du titre :
# - **Chiffres romains** : `"final fantasy vii".title()` donne `Final Fantasy Vii` et non `Final Fantasy VII` ; `Street Fighter Ii` pareil. Seule la liste d'exceptions corrige ces cas, donc tout titre absent de la liste (ex. `Final Fantasy Xiv`) serait mal écrit.
# - **Noms de marque** : `GoldenEye` deviendrait `Goldeneye`, et les apostrophes donnent `Assassin'S`.
# - **Petits mots** : `The Legend Of Zelda` au lieu de `The Legend of Zelda`.
#
# Une règle automatique ne peut pas deviner l'écriture officielle : il faut une liste de référence validée à la main.

# %% [markdown]
# ## 4. Valeurs manquantes

# %%
# Valeurs manquantes par colonne AVANT modification
print("Manquants avant :")
print(df.isna().sum())

# Genre -> "Unknown"
df["Genre"] = df["Genre"].fillna("Unknown")

# Médiane des prix existants (après doublons, avant filtrage des aberrants)
median_price = round(df["Price_Eur"].median(), 2)
df["Price_Eur"] = df["Price_Eur"].fillna(median_price)

# Contrôle APRÈS
print("\nManquants après :")
print(df[["Genre", "Price_Eur"]].isna().sum())
print(f"Médiane utilisée : {median_price}")

# %% [markdown]
# La médiane n'est pas beaucoup modifiée par quelques outliers (ex. 9999 €), contrairement à la moyenne.
# Elle donne donc un prix de remplacement plus représentatif.

# %% [markdown]
# ## 5. Dates

# %%
# Copie avant toute conversion
dates_brutes = df["Release_Date"].copy()

# Valeurs "Unknown" = date inconnue (pas une vraie date)
unknown_count = (dates_brutes == "Unknown").sum()

# Un format explicite par motif ; errors="coerce" -> NaT si la valeur ne correspond pas.
# Format explicite obligatoire : sinon, 05/01/1996 pourrait être lu comme le 1er mai.
formats = ["%d/%m/%Y", "%Y-%m-%d", "%b %d, %Y"]
parsed = [pd.to_datetime(dates_brutes, format=f, errors="coerce") for f in formats]

df["Release_Date"] = parsed[0].combine_first(parsed[1]).combine_first(parsed[2])

print(f"Type de la colonne : {df['Release_Date'].dtype}")
print(f"Dates inconnues (Unknown) : {unknown_count}")
print(f"NaT après conversion : {df['Release_Date'].isna().sum()}")
print("\nExemples (brut -> converti) :")
print(
    pd.DataFrame({"brut": dates_brutes, "converti": df["Release_Date"]})
    .dropna(subset=["converti"])
    .sample(6, random_state=0)
    .to_string()
)

# %% [markdown]
# Un `NaT` n'est pas forcément une erreur de nettoyage : `Unknown` signifie que la date est réellement inconnue, et `NaT` le représente honnêtement. Inventer une date (ex. le 1er janvier) fausserait les analyses, alors qu'un `NaT` est ignoré par les calculs et reste détectable.

# %% [markdown]
# ## 6. Prix aberrants et contrôle final

# %%
# TODO: df_avant_filtrage = df.copy(), compteurs, filtre 0 < prix < 1000, 2e passe doublons

# %% [markdown]
# TODO: bilan (lignes conservées / éliminées / limites persistantes).

# %% [markdown]
# ## 7. Export et bilan

# %%
# TODO: export data/clean_games.csv (sans index), relecture dans df_export

# %% [markdown]
# ## Bilan du nettoyage
# TODO: 5 à 8 lignes (données initiales, modifications, résultat final, améliorations).

# %% [markdown]
# ## 8. Chargement MongoDB

# %%
# TODO: connexion, `collection` = retro_games.clean_games, documents, insertion idempotente, contrôle

# %% [markdown]
# ### Bilan ETL
# TODO: Extract, Transform, Load, contrôles réalisés, comportement à ln.
