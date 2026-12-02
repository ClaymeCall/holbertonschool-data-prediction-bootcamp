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
# ## 1.1 Tests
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
# ## 2.1 Tests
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
    "[OK] DataFrame disponible et non vide"
    if df_ok
    else "[ERREUR] DataFrame absent ou vide"
)

if fichier is None:
    print("[ERREUR] Fichier source introuvable")

elif df_ok:
    source_df = pd.read_csv(fichier)

    # 2. Vérifier l'absence de doublons exacts
    doublons_ok = not df.duplicated().any()

    print(
        "[OK] Aucun doublon exact restant"
        if doublons_ok
        else "[ERREUR] Des doublons subsistent"
    )

    # 3. Vérifier l'intégrité des enregistrements
    def lignes_normalisees(table):
        valeurs = table.astype(object).where(
            table.notna(), None
        )
        return set(
            valeurs.itertuples(index=False, name=None)
        )

    contenu_ok = (
        list(df.columns) == list(source_df.columns)
        and lignes_normalisees(df)
        == lignes_normalisees(source_df.drop_duplicates())
    )

    print(
        "[OK] Tous les enregistrements uniques sont conservés"
        if contenu_ok
        else "[ERREUR] Des enregistrements ont été "
             "modifiés, ajoutés ou supprimés"
    )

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
# ## 3.1 Tests
# %%
from pathlib import Path
from collections import Counter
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

# 1. Vérifier le DataFrame et les titres
df_ok = (
    isinstance(globals().get("df"), pd.DataFrame)
    and not df.empty
    and "Title" in df.columns
    and df["Title"].notna().all()
    and df["Title"].map(
        lambda valeur: isinstance(valeur, str)
    ).all()
)

print(
    "[OK] Colonne Title disponible et valide"
    if df_ok
    else "[ERREUR] DataFrame ou titres incorrects"
)

if fichier is None:
    print("[ERREUR] Fichier source introuvable")

elif df_ok:
    col = df["Title"]

    # 2. Vérifier les espaces parasites
    espaces_ok = (
        col.eq(col.str.strip()).all()
        and not col.str.contains(r"\s{2,}").any()
    )

    print(
        "[OK] Espaces harmonisés"
        if espaces_ok
        else "[ERREUR] Des espaces parasites subsistent"
    )

    # 3. Vérifier la cohérence des majuscules
    variantes_ok = (
        col.nunique() == col.str.casefold().nunique()
    )

    print(
        "[OK] Aucune variante de casse restante"
        if variantes_ok
        else "[ERREUR] Des titres diffèrent uniquement "
             "par les majuscules/minuscules"
    )

    # 4. Vérifier les noms particuliers
    titres_attendus = {
        "Final Fantasy VII",
        "Street Fighter II",
        "GoldenEye 007",
        "Pokémon Red",
        "Pac-Man",
        "Sonic the Hedgehog",
        "The Legend of Zelda",
    }

    titres_ok = titres_attendus.issubset(set(col))

    print(
        "[OK] Noms particuliers préservés"
        if titres_ok
        else "[ERREUR] Vérifiez les noms particuliers"
    )

    # 5. Vérifier la conservation des données
    source_df = pd.read_csv(fichier).drop_duplicates()

    def signatures(table):
        donnees = table.copy()

        # Comparer les titres indépendamment
        # des espaces et de la casse
        donnees["Title"] = donnees["Title"].map(
            lambda valeur: " ".join(
                valeur.split()
            ).casefold()
        )

        # Uniformiser les valeurs manquantes
        donnees = donnees.astype(object).where(
            donnees.notna(), None
        )

        return Counter(
            donnees.itertuples(index=False, name=None)
        )

    contenu_ok = (
        list(df.columns) == list(source_df.columns)
        and signatures(df) == signatures(source_df)
    )

    print(
        "[OK] Enregistrements d'origine conservés"
        if contenu_ok
        else "[ERREUR] Des enregistrements ont été "
             "modifiés, ajoutés ou supprimés"
    )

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
# ## 4.1 Tests
# %%
from pathlib import Path
from collections import Counter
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
    and {"Genre", "Price_Eur"}.issubset(df.columns)
)

print(
    "[OK] DataFrame disponible"
    if df_ok
    else "[ERREUR] DataFrame absent ou incorrect"
)

if fichier is None:
    print("[ERREUR] Fichier source introuvable")

elif df_ok:
    source_df = pd.read_csv(fichier).drop_duplicates()

    # 2. Vérifier la structure
    structure_ok = (
        list(df.columns) == list(source_df.columns)
        and len(df) == len(source_df)
    )

    print(
        "[OK] Structure et nombre de lignes conservés"
        if structure_ok
        else "[ERREUR] Structure ou nombre de lignes incorrect"
    )

    # 3. Vérifier le traitement des genres
    genres_attendus = Counter(
        source_df["Genre"].dropna()
    )

    genres_attendus["Unknown"] += int(
        source_df["Genre"].isna().sum()
    )

    genres_ok = (
        df["Genre"].notna().all()
        and Counter(df["Genre"]) == genres_attendus
    )

    print(
        "[OK] Genres manquants correctement traités"
        if genres_ok
        else "[ERREUR] Vérifiez le remplacement "
             "des genres manquants"
    )

    # 4. Vérifier les prix et la médiane
    mediane_reference = round(
        float(source_df["Price_Eur"].median()), 2
    )

    prix_attendus = Counter(
        source_df["Price_Eur"].dropna().round(2)
    )

    prix_attendus[mediane_reference] += int(
        source_df["Price_Eur"].isna().sum()
    )

    prix = pd.to_numeric(
        df["Price_Eur"], errors="coerce"
    )

    prix_ok = (
        prix.notna().all()
        and Counter(prix.astype(float).round(2))
        == prix_attendus
    )

    print(
        "[OK] Prix complétés avec la bonne médiane"
        if prix_ok
        else "[ERREUR] Vérifiez les prix et "
             "la médiane utilisée"
    )

    # 5. Vérifier les autres données
    colonnes_stables = [
        "Title", "Platform", "Release_Date"
    ]

    def signatures_stables(table):
        # Accepter la normalisation des titres
        # réalisée lors de la tâche 3
        titres = (
            table["Title"]
            .astype("string")
            .str.split()
            .str.join(" ")
            .str.casefold()
        )

        return Counter(
            zip(
                titres,
                table["Platform"],
                table["Release_Date"]
            )
        )

    autres_ok = (
        set(colonnes_stables).issubset(df.columns)
        and signatures_stables(df)
        == signatures_stables(source_df)
    )

    print(
        "[OK] Autres données conservées"
        if autres_ok
        else "[ERREUR] Des titres, plateformes ou "
             "dates ont été modifiés"
    )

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
# ## 5.1 Tests
# %%
import pandas as pd

# Valeurs d'origine, avant conversion
source = dates_brutes.astype("string").str.strip()

dates_connues = (
    source.notna()
    & source.ne("Unknown").fillna(False)
)

dates_inconnues = ~dates_connues

# 1. Type datetime
type_ok = pd.api.types.is_datetime64_any_dtype(
    df["Release_Date"]
)

print(
    "[OK] Type datetime pandas"
    if type_ok
    else "[ERREUR] Type datetime incorrect"
)

if type_ok:

    # 2. Aucune date connue perdue
    conversion_ok = (
        dates_connues.any()
        and df.loc[
            dates_connues, "Release_Date"
        ].notna().all()
    )

    print(
        "[OK] Dates connues conservées"
        if conversion_ok
        else "[ERREUR] Des dates connues ont été perdues"
    )

    # 3. Dates inconnues toujours absentes
    inconnues_ok = df.loc[
        dates_inconnues, "Release_Date"
    ].isna().all()

    print(
        "[OK] Dates inconnues conservées en NaT"
        if inconnues_ok
        else "[ERREUR] Dates inconnues incorrectes"
    )

    # 4. Vérification d'une date française ambiguë
    exemple = source.eq("05/01/1996").fillna(False)

    if not exemple.any():
        print(
            "[ERREUR] Exemple 05/01/1996 introuvable "
            "dans dates_brutes"
        )
    else:
        format_ok = df.loc[
            exemple, "Release_Date"
        ].eq(pd.Timestamp("1996-01-05")).all()

        print(
            "[OK] Format français respecté"
            if format_ok
            else "[ERREUR] Format français mal interprété"
        )

# %% [markdown]
# ## 6. Prix aberrants et contrôle final

# %%
# Copie indépendante avant toute suppression
df_avant_filtrage = df.copy()

# Compteurs AVANT filtrage
prix_non_positifs = (df["Price_Eur"] <= 0).sum()
prix_trop_eleves = (df["Price_Eur"] >= 1000).sum()
print(f"Prix non positifs : {prix_non_positifs}")
print(f"Prix à 1 000 € ou plus : {prix_trop_eleves}")
print(f"Lignes avant filtrage : {len(df)}")

# Filtre : 0 < prix < 1000
df = df[(df["Price_Eur"] > 0) & (df["Price_Eur"] < 1000)]
print(f"Lignes après filtrage : {len(df)}")

# 2e passe de doublons exacts (titres harmonisés, prix comblés)
doublons_apres = df.duplicated().sum()
print(f"Doublons après harmonisation : {doublons_apres}")
df = df.drop_duplicates().reset_index(drop=True)

# Contrôles finaux
print(f"Prix min : {df['Price_Eur'].min()} | Prix max : {df['Price_Eur'].max()}")
print(f"Doublons exacts restants : {df.duplicated().sum()}")
print(f"Dates inconnues (NaT) conservées : {df['Release_Date'].isna().sum()}")
print(f"Lignes finales : {len(df)}")
print(f"Lignes éliminées au total : {len(df_avant_filtrage) - len(df)}")

# %% [markdown]
# **Bilan** : 249 lignes avant filtrage, 231 conservées, 18 éliminées.
# - **Éliminées** : 17 lignes dont le prix est ≤ 0 (11) ou ≥ 1 000 € (6), puis 1 nouveau doublon exact apparu après l'harmonisation des titres et le comblement des prix.
# - **Conservées** : toutes les autres lignes, y compris les 28 dont la date est inconnue (`NaT`).
# - **Limites persistantes** : les dates inconnues restent inconnues ; les prix manquants comblés par la médiane sont des valeurs imputées, pas des prix réels ; la plage 0–1 000 € est une règle propre à cet exercice, pas une vérité sur le marché.

# %% [markdown]
# ## 6.1 Tests
# %%
import pandas as pd

# 1. Vérifier le DataFrame et sa copie
avant = globals().get("df_avant_filtrage")
final = globals().get("df")

structure_ok = (
    isinstance(avant, pd.DataFrame)
    and isinstance(final, pd.DataFrame)
    and not avant.empty
    and not final.empty
    and list(avant.columns) == list(final.columns)
    and "Price_Eur" in final.columns
)

print(
    "[OK] DataFrame et copie disponibles"
    if structure_ok
    else "[ERREUR] DataFrame ou copie incorrecte"
)

if structure_ok:

    # 2. Vérifier les anomalies présentes dans la copie
    prix_avant = pd.to_numeric(
        avant["Price_Eur"], errors="coerce"
    )

    capture_ok = (
        prix_avant.notna().all()
        and (
            prix_avant.le(0) | prix_avant.ge(1000)
        ).any()
    )

    print(
        "[OK] Copie contenant les prix aberrants"
        if capture_ok
        else "[ERREUR] Vérifiez df_avant_filtrage"
    )

    # 3. Vérifier les prix conservés
    prix = pd.to_numeric(
        final["Price_Eur"], errors="coerce"
    )

    prix_ok = (
        pd.api.types.is_numeric_dtype(final["Price_Eur"])
        and prix.notna().all()
        and prix.gt(0).all()
        and prix.lt(1000).all()
    )

    print(
        "[OK] Prix dans l'intervalle demandé"
        if prix_ok
        else "[ERREUR] Prix manquants ou hors limites"
    )

    # 4. Vérifier les doublons exacts
    doublons_ok = not final.duplicated().any()

    print(
        "[OK] Aucun doublon exact restant"
        if doublons_ok
        else "[ERREUR] Des doublons subsistent"
    )

    # 5. Vérifier les enregistrements conservés
    def signatures(table):
        valeurs = table.astype(object).where(
            table.notna(), None
        )
        return set(
            valeurs.itertuples(index=False, name=None)
        )

    lignes_valides = avant.loc[
        prix_avant.gt(0) & prix_avant.lt(1000)
    ]

    contenu_ok = (
        signatures(final) == signatures(lignes_valides)
    )

    print(
        "[OK] Enregistrements valides conservés"
        if contenu_ok
        else "[ERREUR] Des lignes valides ont été "
             "supprimées ou des données modifiées"
    )

# %% [markdown]
# ## 7. Export et bilan

# %%
chemin_export = Path("../data/clean_games.csv")

# Export sans colonne d'index
df.to_csv(chemin_export, index=False)

# Relecture dans une nouvelle variable
df_export = pd.read_csv(chemin_export)

print(f"Colonnes identiques : {list(df_export.columns) == list(df.columns)}")
print(f"Colonnes : {list(df_export.columns)}")
print(f"Lignes : df = {len(df)} | df_export = {len(df_export)}")
print(f"Dates manquantes : df = {df['Release_Date'].isna().sum()} | df_export = {df_export['Release_Date'].isna().sum()}")
print()
print(df_export.head(5).to_string())

# %% [markdown]
# ## Bilan du nettoyage
# - **Données initiales** : 275 lignes et 5 colonnes, avec 26 doublons exacts, des titres incohérents, des genres et prix manquants, trois formats de dates et des prix aberrants.
# - **Modifications** : suppression des doublons exacts, harmonisation des titres (espaces, casse, noms officiels préservés), `Unknown` pour les genres manquants, prix manquants comblés par la médiane (31.8 €), conversion des dates en `datetime`.
# - **Filtrage** : 17 prix hors de ]0 ; 1 000[ et 1 nouveau doublon éliminés.
# - **Résultat final** : 231 lignes exportées dans `data/clean_games.csv`, sans index.
# - **À améliorer** : 28 dates restent inconnues (`NaT`), les prix comblés sont des valeurs imputées, et les titres absents de la liste d'exceptions restent exposés aux erreurs de `.title()`.

# %% [markdown]
# ## 7.1 Tests
# %%
from pathlib import Path
from collections import Counter
import pandas as pd

# Localiser le CSV exporté
chemins = [
    Path("../data/clean_games.csv"),
    Path("data/clean_games.csv"),
]

fichier = next(
    (p for p in chemins if p.is_file()),
    None
)

if fichier is None:
    print("[ERREUR] Fichier CSV introuvable")

else:
    try:
        controle = pd.read_csv(fichier)
    except (OSError, ValueError, UnicodeError) as erreur:
        print(
            "[ERREUR] CSV illisible :",
            type(erreur).__name__
        )
    else:
        # 1. Vérifier la lecture
        lecture_ok = not controle.empty

        print(
            "[OK] CSV exporté et relisible"
            if lecture_ok
            else "[ERREUR] CSV vide"
        )

        # 2. Vérifier les colonnes métier
        colonnes_attendues = [
            "Title",
            "Genre",
            "Platform",
            "Release_Date",
            "Price_Eur",
        ]

        df_ok = (
            isinstance(globals().get("df"), pd.DataFrame)
            and not df.empty
        )

        colonnes_ok = (
            list(controle.columns) == colonnes_attendues
            and df_ok
            and list(df.columns) == colonnes_attendues
        )

        print(
            "[OK] Cinq colonnes métier, sans index"
            if colonnes_ok
            else "[ERREUR] Colonnes ou DataFrame incorrects"
        )

        if lecture_ok and colonnes_ok:

            # 3. Vérifier le nombre de lignes
            lignes_ok = len(controle) == len(df)

            print(
                "[OK] Nombre de lignes conservé"
                if lignes_ok
                else "[ERREUR] Nombre de lignes incorrect"
            )

            # 4. Vérifier les dates
            dates_exportees = pd.to_datetime(
                controle["Release_Date"],
                errors="coerce",
                format="mixed"
            )

            dates_ok = (
                controle["Release_Date"].isna().sum()
                == df["Release_Date"].isna().sum()
                and (
                    controle["Release_Date"].notna()
                    == dates_exportees.notna()
                ).all()
            )

            print(
                "[OK] Dates inconnues préservées"
                if dates_ok
                else "[ERREUR] Dates manquantes "
                     "ou invalides"
            )

            # 5. Vérifier la fidélité du contenu
            def signatures(table):
                donnees = table[
                    colonnes_attendues
                ].copy()

                donnees["Release_Date"] = (
                    pd.to_datetime(
                        donnees["Release_Date"],
                        errors="coerce",
                        format="mixed"
                    ).dt.strftime("%Y-%m-%d %H:%M:%S")
                )

                donnees["Price_Eur"] = pd.to_numeric(
                    donnees["Price_Eur"],
                    errors="coerce"
                )

                donnees = donnees.astype(object).where(
                    donnees.notna(), None
                )

                return Counter(
                    donnees.itertuples(
                        index=False, name=None
                    )
                )

            contenu_ok = (
                signatures(controle) == signatures(df)
            )

            print(
                "[OK] Contenu fidèle au DataFrame"
                if contenu_ok
                else "[ERREUR] Des valeurs exportées "
                     "sont différentes"
            )

# %% [markdown]
# ## 8. Chargement MongoDB

# %%
from pymongo import MongoClient

# Connexion et vérification que le serveur répond
client = MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=3000)
client.admin.command("ping")
print("Connexion MongoDB : [OK]")

collection = client["retro_games"]["clean_games"]

# Documents : un dict par ligne, types compatibles BSON
documents = df.to_dict("records")
for doc in documents:
    # NaT -> None (null), Timestamp pandas -> datetime Python
    doc["Release_Date"] = (
        None if pd.isna(doc["Release_Date"]) else doc["Release_Date"].to_pydatetime()
    )
    doc["Price_Eur"] = float(doc["Price_Eur"])

print(f"Documents préparés : {len(documents)}")

# Idempotence : on vide UNIQUEMENT cette collection avant le chargement du lot
collection.delete_many({})
collection.insert_many(documents)

# Contrôle de quantité
documents_stockes = collection.count_documents({})
print(f"Documents stockés  : {documents_stockes}")
print(f"Chargement cohérent : {'[OK]' if documents_stockes == len(df) else '[ERREUR]'}")

# %% [markdown]
# ### Contrôle dans MongoDB Compass
# `localhost:27017` → `retro_games` → `clean_games`
#
# - Date inconnue enregistrée en `null`, prix numérique (`Pac-Man`) :
#
# ![Date null dans Compass](../assets/captures/compass_date_null.png)
#
# - Dates connues en `ISODate` (type date MongoDB), prix numériques (`Mortal Kombat`, `Final Fantasy VII`) :
#
# ![Dates ISODate et prix dans Compass](../assets/captures/compass_dates_prix.png)

# %% [markdown]
# ## 8.1 Tests
# Dans le terminal :
# ```bash
# docker compose ps
# python -m pip show pymongo
# ```
# %%
from collections import Counter
from datetime import datetime
from math import isfinite
import pandas as pd

colonnes = [
    "Title",
    "Genre",
    "Platform",
    "Release_Date",
    "Price_Eur",
]

# 1. Vérifier le DataFrame
df_source = globals().get("df")

df_ok = (
    isinstance(df_source, pd.DataFrame)
    and not df_source.empty
    and list(df_source.columns) == colonnes
)

print(
    "[OK] DataFrame final disponible"
    if df_ok
    else "[ERREUR] DataFrame absent ou incorrect"
)

# 2. Vérifier la collection ciblée
collection_mongo = globals().get("collection")

collection_ok = (
    getattr(collection_mongo, "full_name", None)
    == "retro_games.clean_games"
)

print(
    "[OK] Collection retro_games.clean_games"
    if collection_ok
    else "[ERREUR] Base ou collection incorrecte"
)

if df_ok and collection_ok:

    # 3. Lire les documents stockés
    try:
        documents = list(collection_mongo.find({}))
    except Exception as erreur:
        print(
            "[ERREUR] Lecture MongoDB impossible :",
            type(erreur).__name__
        )
    else:
        nombre_ok = len(documents) == len(df_source)

        print(
            "[OK] Nombre de documents cohérent"
            if nombre_ok
            else "[ERREUR] Nombre de documents incorrect"
        )

        # 4. Vérifier les champs des documents
        champs_ok = (
            bool(documents)
            and all(
                set(doc) == set(colonnes) | {"_id"}
                for doc in documents
            )
        )

        print(
            "[OK] Cinq champs métier et _id"
            if champs_ok
            else "[ERREUR] Champs manquants "
                 "ou supplémentaires"
        )

        if champs_ok:

            # 5. Vérifier les prix numériques
            prix_ok = all(
                isinstance(doc["Price_Eur"], (int, float))
                and not isinstance(doc["Price_Eur"], bool)
                and isfinite(doc["Price_Eur"])
                for doc in documents
            )

            print(
                "[OK] Prix numériques"
                if prix_ok
                else "[ERREUR] Types des prix incorrects"
            )

            # 6. Vérifier les dates et les null
            dates_ok = (
                all(
                    doc["Release_Date"] is None
                    or isinstance(
                        doc["Release_Date"], datetime
                    )
                    for doc in documents
                )
                and sum(
                    doc["Release_Date"] is None
                    for doc in documents
                ) == int(df_source["Release_Date"].isna().sum())
            )

            print(
                "[OK] Dates et valeurs null correctes"
                if dates_ok
                else "[ERREUR] Dates ou valeurs null "
                     "incorrectes"
            )

            # 7. Comparer les documents au DataFrame
            if prix_ok and dates_ok:

                def signature(ligne):
                    date = ligne["Release_Date"]

                    date = (
                        None
                        if pd.isna(date)
                        else pd.Timestamp(date).strftime(
                            "%Y-%m-%d %H:%M:%S"
                        )
                    )

                    return (
                        ligne["Title"],
                        ligne["Genre"],
                        ligne["Platform"],
                        date,
                        float(ligne["Price_Eur"]),
                    )

                contenu_ok = (
                    Counter(
                        signature(doc) for doc in documents
                    )
                    == Counter(
                        signature(ligne)
                        for ligne in df_source.to_dict("records")
                    )
                )

                print(
                    "[OK] Contenu fidèle au DataFrame"
                    if contenu_ok
                    else "[ERREUR] Documents différents "
                         "du DataFrame"
                )

# %% [markdown]
# ### Bilan ETL
# - **Extract** : lecture de `retro_games_corrupted.csv` dans un DataFrame pandas, sans modifier le fichier source.
# - **Transform** : suppression des doublons, harmonisation des titres, `Unknown` pour les genres, médiane pour les prix manquants, conversion des dates (`NaT` pour les inconnues) et filtrage des prix hors de ]0 ; 1 000[.
# - **Load** : conversion du DataFrame final en documents (prix `float`, dates `datetime` ou `None`) puis `insert_many` dans `retro_games.clean_games`.
# - **Contrôles** : le nombre de documents stockés égale le nombre de lignes du DataFrame, et le test local valide champs, types et contenu.
# - **Seconde exécution** : la collection est vidée avant chaque insertion, donc le nombre de documents reste identique et aucun doublon n'est créé.
