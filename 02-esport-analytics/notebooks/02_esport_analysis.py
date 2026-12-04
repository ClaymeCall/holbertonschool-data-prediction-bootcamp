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
# # E-Sport Analytics

# %% [markdown]
# ## 0. Base d'opérations

# %%
import sys

import pandas
import matplotlib
import seaborn

print(f"Python : {sys.version.split()[0]}")
print(f"pandas : {pandas.__version__}")
print(f"Matplotlib : {matplotlib.__version__}")
print(f"Seaborn : {seaborn.__version__}")

# %% [markdown]
# ## 0.1 Tests
# %%
import sys
from pathlib import Path

import pandas
import matplotlib
import seaborn
import ipykernel

racine = Path.cwd().resolve()
if racine.name in ("notebook", "notebooks"):
    racine = racine.parent

assert (3, 10) <= sys.version_info[:2] <= (3, 13), "Version Python incompatible"
assert Path(sys.prefix).resolve() == (racine / ".venv").resolve(), "Mauvais noyau Python"

fichiers = [
    "data/esport_players.csv",
    "data/esport_matches.csv",
    "data/dictionnaire_donnees.md",
    "requirements.txt",
    ".gitignore",
    "README.md",
    "notebooks/02_esport_analysis.ipynb",
]

for fichier in fichiers:
    assert (racine / fichier).is_file(), f"Fichier absent : {fichier}"

print("[OK] Environnement, dépendances et fichiers vérifiés")

# %% [markdown]
# ## 1. Prise en main des données

# %%
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df_players = pd.read_csv("../data/esport_players.csv")
df_matches = pd.read_csv("../data/esport_matches.csv")

for nom, df in [("Répertoire des joueurs", df_players),
                ("Historique des performances", df_matches)]:
    print(f"{nom} :")
    display(df.head(3))
    print("Dimensions :", df.shape)
    print("Colonnes :", df.columns.tolist())

    print("Types :")
    print(df.dtypes)

    print("Valeurs manquantes par colonne :")
    print(df.isna().sum())

    print()

print("Identifiants manquants :")
print("player_id (df_players) :", df_players["player_id"].isna().sum())
print("match_id (df_matches) :", df_matches["match_id"].isna().sum())
print("player_id (df_matches) :", df_matches["player_id"].isna().sum())

print()
print("Observations par joueur dans df_matches :")
print(df_matches["player_id"].value_counts().describe())

# %% [markdown]
# ### Observation initiale
#
# La clé commune entre les deux fichiers est `player_id`.
#
# - `df_players` : une ligne = un joueur (pseudo, équipe, salaire). `player_id` y est la clé primaire (50 joueurs, identifiants uniques).
# - `df_matches` : une ligne = une **observation de performance individuelle** (un joueur, avec ses kills, deaths, damage et son résultat), et non un match collectif complet. La clé primaire est `match_id` seul, unique sur les 800 lignes ; `player_id` y est une clé étrangère vers `df_players`.
#
# Les deux granularités diffèrent : un joueur n'apparaît qu'une fois dans le répertoire, mais plusieurs fois dans l'historique (de 9 à 26 observations selon le joueur).
#
# Aucun identifiant (`player_id`, `match_id`) n'est manquant, et aucune autre valeur manquante n'est détectée dans les deux fichiers.

# %% [markdown]
# ## 1.1 Tests
# %%
from pathlib import Path
import pandas as pd

racine = Path.cwd().resolve()
if racine.name in ("notebook", "notebooks"):
    racine = racine.parent

sources = {
    "df_players": "esport_players.csv",
    "df_matches": "esport_matches.csv",
}

for nom, fichier in sources.items():
    try:
        tableau = globals().get(nom)
        assert isinstance(tableau, pd.DataFrame), f"{nom} absent ou invalide"

        reference = pd.read_csv(racine / "data" / fichier)
        pd.testing.assert_frame_equal(
            tableau.reset_index(drop=True),
            reference,
            check_dtype=False,
        )

        print(f"[OK] {nom} : colonnes, dimensions et données conformes")
    except (AssertionError, OSError, ValueError) as erreur:
        print(f"[ERREUR] {nom} : {erreur}")

# %% [markdown]
# ## 2. La grande réunion (Merge)

# %%
df_full = pd.merge(df_matches, df_players, on="player_id", how="inner", validate="many_to_one")

print("Dimensions :", df_full.shape)
display(df_full.head(10))

print("Valeurs manquantes dans les champs ajoutés :")
print(df_full[["pseudo", "team", "salary_usd"]].isna().sum())

# Contrôles d'intégrité de la jointure
assert df_players["player_id"].is_unique, "player_id dupliqué dans df_players"
assert df_matches["match_id"].is_unique, "match_id dupliqué dans df_matches"
assert df_matches["player_id"].isin(df_players["player_id"]).all(), "player_id absent de df_players"
assert len(df_full) == len(df_matches), "Nombre d'observations modifié"
assert df_full["match_id"].is_unique, "match_id dupliqué dans df_full"
assert set(df_full["match_id"]) == set(df_matches["match_id"]), "Identifiants de performance modifiés"
assert df_full[["pseudo", "team", "salary_usd"]].notna().all().all(), "Informations joueurs manquantes"
assert df_full.shape[1] == 11, "11 colonnes attendues"
print("[OK] Contrôles d'intégrité de la jointure passés")

# %% [markdown]
# ### Contrôle de la jointure
#
# La cardinalité est `df_matches` many-to-one `df_players` : chaque ligne de `df_matches` est une observation de performance individuelle liée à un seul joueur, alors qu'un joueur apparaît dans plusieurs observations. Cela permet de conserver le même nombre de lignes, car chaque observation concerne un seul joueur. L'option `validate="many_to_one"` vérifie que player_id est unique dans df_players.
#
# On contrôle l'unicité de match_id et la conservation des identifiants. On contrôle que le nombre de lignes est constant pour mettre en évidence une duplication ou une perte. On vérifie aussi que la jointure n'a pas généré de cases vides, ce qui indiquerait la présence d'observations dont le `player_id` n'est pas répertorié dans df_players.
#
# pd.concat empile les tableaux par position ou par index, mais pas par le contenu d'une colonne comme player_id. Les tableaux n'ont pas le même nombre de lignes ni de colonnes, donc aucun des empilements verticaux ou horizontaux ne produirait un résultat cohérent. La jointure quant à elle recopie bien les informations d'un joueur dans une ligne qui contient son player_id.
#
# Après la jointure, le salaire d'un même joueur est répété sur toutes ses observations de performance, donc ce ne sont pas des salaires indépendants.


# %% [markdown]
# ## 2.1 Tests
# %%
import pandas as pd

try:
    tableau = globals().get("df_full")
    joueurs = globals().get("df_players")
    performances = globals().get("df_matches")

    assert all(isinstance(t, pd.DataFrame) for t in (tableau, joueurs, performances)), "DataFrame manquant ou invalide"

    champs = ["pseudo", "team", "salary_usd"]
    colonnes = set(performances.columns) | set(champs)
    assert colonnes.issubset(tableau.columns), "Colonnes attendues absentes"
    assert tableau.columns.is_unique, "Noms de colonnes dupliqués"
    assert joueurs["player_id"].notna().all() and joueurs["player_id"].is_unique, "Clés joueurs invalides"
    assert performances["match_id"].notna().all() and performances["match_id"].is_unique, "Identifiants de performance invalides"
    assert tableau["match_id"].notna().all() and tableau["match_id"].is_unique, "Performances dupliquées ou sans identifiant"
    assert len(tableau) == len(performances), "Nombre de performances modifié"
    assert set(tableau["match_id"]) == set(performances["match_id"]), "Identifiants de performance modifiés"
    assert tableau[champs].notna().all().all(), "Informations joueurs manquantes"

    source = performances.set_index("match_id").sort_index()
    obtenu = tableau.set_index("match_id").sort_index()
    pd.testing.assert_frame_equal(obtenu[source.columns], source, check_dtype=False)

    referentiel = joueurs.set_index("player_id")
    for champ in champs:
        attendu = obtenu["player_id"].map(referentiel[champ])
        pd.testing.assert_series_equal(obtenu[champ], attendu, check_dtype=False, check_names=False)

    print("[OK] Performances conservées et informations joueurs conformes")
except (AssertionError, KeyError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Jointure : {erreur}")

# %% [markdown]
# ## 3. Le filtre d'élite

# %%
pro_mask = df_full["division"] == "Pro"
df_pro = df_full[pro_mask].copy()

print("Observations conservées :", len(df_pro))
display(df_pro.head())

print("Présence d'observations Amateur :", (df_pro["division"] == "Amateur").any())

# Contrôles d'intégrité du filtre
assert df_pro["division"].eq("Pro").all(), "Division inattendue dans df_pro"
assert len(df_pro) == pro_mask.sum(), "Nombre d'observations Pro incorrect"
assert 0 < len(df_pro) < len(df_full), "Filtre sans effet ou df_pro vide"
assert df_pro["match_id"].is_unique, "Performances Pro dupliquées"
assert list(df_pro.columns) == list(df_full.columns), "Colonnes modifiées"
assert len(df_full) == len(df_matches), "df_full a perdu des observations"
assert df_full["division"].eq("Amateur").any(), "Les observations Amateur ont disparu de df_full"
assert df_pro is not df_full and not df_pro.equals(df_full), "df_pro doit être une copie distincte"
print("[OK] Contrôles du filtre passés")

# %% [markdown]
# ### Périmètre d'analyse
#
# Pour déceler des tendances dans de la donnée, il convient de restreindre l'analyse à des populations similaires. Pour être plus confiant dans nos trouvailles, il faut donc qu'elles concernent des matches d'un niveau comparable. En comparant uniquement les matches Pro entre eux, on évite d'ajouter du bruit lié aux trop grandes disparités de niveau.
#
# df_pro sera donc le périmètre de toutes les indicateurs et graphiques suivants pour qu'ils soient comparables entre eux.
# df_full reste intact, donc les archives Amateur sont conservées, simplement exclues de la suite de l'analyse.

# %% [markdown]
# ## 3.1 Tests
# %%
import pandas as pd

try:
    complet = globals().get("df_full")
    pro = globals().get("df_pro")
    source = globals().get("df_matches")

    assert all(isinstance(t, pd.DataFrame) for t in (complet, pro, source)), "DataFrame manquant ou invalide"
    assert complet["match_id"].is_unique, "Identifiants dupliqués dans df_full"
    assert len(complet) == len(source), "df_full ne contient plus toutes les observations"

    original = source.set_index("match_id").sort_index()
    total = complet.set_index("match_id").sort_index()
    pd.testing.assert_frame_equal(total[original.columns], original, check_dtype=False)

    ids_pro = {
        identifiant for identifiant, division in zip(source["match_id"], source["division"])
        if division == "Pro"
    }

    assert not pro.empty, "df_pro est vide"
    assert pro["division"].eq("Pro").all(), "Division inattendue dans df_pro"
    assert pro["match_id"].is_unique, "Performances Pro dupliquées"
    assert set(pro["match_id"]) == ids_pro, "Performances Pro manquantes ou inattendues"
    assert set(pro.columns) == set(complet.columns), "Colonnes modifiées"

    obtenu = pro.set_index("match_id").sort_index()
    attendu = total.loc[sorted(ids_pro)]
    pd.testing.assert_frame_equal(obtenu[attendu.columns], attendu, check_dtype=False)

    print("[OK] Toutes les performances Pro sont conservées et les observations initiales restent intactes")
except (AssertionError, KeyError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Filtrage : {erreur}")

# %% [markdown]
# ## 4. Révéler la méta (Le GroupBy)

# %%
meta_stats = df_pro.groupby("champion").agg(
    win=("win", "mean"),
    damage=("damage", "mean"),
    n_obs=("match_id", "count"),
).sort_values("win", ascending=False)

display(meta_stats)

# %% [markdown]
# ### Interprétation des indicateurs
#
# Un taux de victoire de 0.75 signifie que les joueurs ayant choisi cette classe ont gagné 3 fois sur 4. Rien ne permet de prouver que les classes sont seules responsables, car des joueurs plus forts pourraient être ceux qui les choisissent en majorité.
# De plus, le nombre d'observations est important, car un taux de victoire très élevé sur très peu d'observations pourrait être de la chance. Ici, le nombre est comparable pour toutes les classes (entre 90 et 99 parties) ce qui écarte la piste d'observations insuffisantes et non représentatives. On a autant de données pour toutes les classes, et c'est bien l'Archer et l'Assassin qui gagnent beaucoup plus que toutes les autres sur des parties de niveau Pro.

# %% [markdown]
# ## 4.1 Tests
# %%
import pandas as pd
import numpy as np

try:
    synthese = globals().get("meta_stats")
    pro = globals().get("df_pro")
    assert isinstance(synthese, pd.DataFrame), "meta_stats absent ou invalide"
    assert isinstance(pro, pd.DataFrame), "df_pro absent ou invalide"
    assert not pro.empty and pro["division"].eq("Pro").all(), "Périmètre Pro invalide"

    if "champion" in synthese.columns:
        tableau = synthese.set_index("champion")
    else:
        assert synthese.index.name == "champion", "Index champion attendu"
        tableau = synthese.copy()

    indicateurs = ["win", "damage", "n_obs"]
    assert tableau.columns.is_unique and set(tableau.columns) == set(indicateurs), "Colonnes attendues : win, damage, n_obs"
    assert len(tableau) == 6 and tableau.index.is_unique, "Six classes uniques attendues"
    assert set(tableau.index) == set(pro["champion"]), "Classes incorrectes"
    assert all(pd.api.types.is_numeric_dtype(tableau[c]) for c in indicateurs), "Indicateurs numériques attendus"
    assert np.isfinite(tableau[indicateurs].to_numpy(dtype=float)).all(), "Indicateurs manquants ou non finis"
    assert tableau["win"].between(0, 1).all(), "Taux hors de [0, 1]"
    assert tableau["win"].is_monotonic_decreasing, "Classement incorrect"
    assert (tableau["n_obs"] > 0).all() and (tableau["n_obs"] % 1 == 0).all(), "Effectifs invalides"
    assert tableau["n_obs"].sum() == len(pro), "Effectif total incorrect"

    for classe, ligne in tableau.iterrows():
        observations = pro.loc[pro["champion"].eq(classe)]
        assert ligne["n_obs"] == len(observations), f"Effectif incorrect : {classe}"
        assert np.isclose(ligne["win"], observations["win"].sum() / len(observations), rtol=1e-9, atol=1e-12), f"Taux incorrect : {classe}"
        assert np.isclose(ligne["damage"], observations["damage"].mean(), rtol=1e-9, atol=1e-12), f"Dégâts moyens incorrects : {classe}"

    print("[OK] Six classes, indicateurs, effectifs et classement vérifiés")
except (AssertionError, KeyError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Tableau de synthèse : {erreur}")

# %% [markdown]
# ## 5. Dataviz 1 : L'art du Bar Chart

# %%
fig_popularity, ax = plt.subplots(figsize=(8, 5))
sns.countplot(
    data=df_pro,
    order=df_pro["champion"].value_counts().index,
    x="champion",
    ax=ax)

ax.set_title("Popularité des classes sur le circuit Pro")
ax.set_xlabel("Classe")
ax.set_ylabel("Nombre d'observations Pro")

plt.show()

# %% [markdown]
# ### Observation du graphique
#
# Les fréquences d'observations sont similaires pour toutes les classes. Le Tank est le moins observé, le Warrior est le plus représenté.

# %% [markdown]
# ## 5.1 Tests
# %%
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.container import BarContainer

try:
    figure = globals().get("fig_popularity")
    pro = globals().get("df_pro")
    assert isinstance(figure, Figure), "Figure fig_popularity manquante ou invalide"
    assert isinstance(pro, pd.DataFrame), "df_pro absent ou invalide"
    assert not pro.empty and pro["division"].eq("Pro").all(), "Périmètre Pro invalide"

    attendu = pro["champion"].value_counts().to_dict()
    assert len(attendu) == 6, "Six classes attendues dans df_pro"
    axes_barres = [ax for ax in figure.axes
                   if any(isinstance(c, BarContainer) for c in ax.containers)]
    assert len(axes_barres) == 1, "Un diagramme en barres attendu"
    ax = axes_barres[0]
    conteneurs = [c for c in ax.containers if isinstance(c, BarContainer)]
    orientations = {c.orientation for c in conteneurs}
    assert orientations in ({"vertical"}, {"horizontal"}), "Orientation des barres invalide"
    horizontal = orientations == {"horizontal"}
    ticks = ax.get_yticks() if horizontal else ax.get_xticks()
    labels = ax.get_yticklabels() if horizontal else ax.get_xticklabels()
    noms = [label.get_text() for label in labels]
    assert len(noms) == 6 and set(noms) == set(attendu), "Classes absentes ou incorrectes"

    obtenu = {}
    for conteneur in conteneurs:
        for barre in conteneur.patches:
            valeur = barre.get_width() if horizontal else barre.get_height()
            if not np.isfinite(valeur) or valeur == 0:
                continue
            centre = (barre.get_y() + barre.get_height() / 2 if horizontal
                      else barre.get_x() + barre.get_width() / 2)
            position = int(np.argmin(np.abs(ticks - centre)))
            classe = noms[position]
            assert classe not in obtenu, f"Plusieurs barres pour {classe}"
            obtenu[classe] = valeur

    assert set(obtenu) == set(attendu), "Barres manquantes ou inattendues"
    for classe, effectif in attendu.items():
        assert np.isclose(obtenu[classe], effectif), f"Effectif incorrect : {classe}"
    assert np.isclose(sum(obtenu.values()), len(pro)), "Effectif total incorrect"

    print("[OK] Les six classes et leurs effectifs Pro sont corrects")
except (AssertionError, KeyError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Graphique de popularité : {erreur}")

# %% [markdown]
# ## 6. Dataviz 2 : Le taux de victoire en un coup d'œil


# %%
from matplotlib.ticker import PercentFormatter

# meta_stats est déjà trié par taux de victoire décroissant (tâche 4) ;
# les valeurs de meta_stats["win"] restent des proportions (0 à 1).
fig_winrate, ax = plt.subplots(figsize=(8, 5))
sns.barplot(data=meta_stats.reset_index(), x="champion", y="win", color="#0173b2", ax=ax)

# Effectif de chaque barre, issu de meta_stats (même ordre que les barres)
ax.bar_label(ax.containers[0], labels=[f"n = {n}" for n in meta_stats["n_obs"]], padding=3)

ax.set_ylim(0, 1.1)
ax.yaxis.set_major_formatter(PercentFormatter(1.0, decimals=0))
ax.set_title("Taux de victoire par classe sur le circuit Pro")
ax.set_xlabel("Classe")
ax.set_ylabel("Taux de victoire (%)")

plt.show()

# Le backend inline remplace le canvas de la figure après l'affichage ; on rétablit un
# canvas Agg pour que le test 6.1 puisse calculer la position des annotations.
from matplotlib.backends.backend_agg import FigureCanvasAgg
FigureCanvasAgg(fig_winrate)

# %% [markdown]
# ### Interprétation des résultats
#
# L'Archer présente le taux de victoire observé le plus élevé (85,4 %), sur 96 observations Pro. Cet effectif, comparable à celui des autres classes (90 à 99), rend ce taux plus fiable qu'un pourcentage calculé sur quelques observations, sans pour autant démontrer que la classe en est la cause.

# %% [markdown]
# ## 6.1 Tests
# %%
import re
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.container import BarContainer

try:
    figure = globals().get("fig_winrate")
    stats = globals().get("meta_stats")
    assert isinstance(figure, Figure), "Figure fig_winrate manquante ou invalide"
    assert isinstance(stats, pd.DataFrame), "meta_stats absent ou invalide"
    table = stats.set_index("champion") if "champion" in stats.columns else stats
    assert len(table) == 6 and table.index.is_unique, "Six classes uniques attendues"
    assert table["win"].between(0, 1).all(), "Les taux sources doivent rester entre 0 et 1"

    axes_barres = [a for a in figure.axes
                   if any(isinstance(c, BarContainer) for c in a.containers)]
    assert len(axes_barres) == 1, "Un diagramme en barres attendu"
    ax = axes_barres[0]
    conteneurs = [c for c in ax.containers if isinstance(c, BarContainer)]
    orientations = {c.orientation for c in conteneurs}
    assert orientations in ({"vertical"}, {"horizontal"}), "Orientation invalide"
    horizontal = orientations == {"horizontal"}
    axe_cat = ax.yaxis if horizontal else ax.xaxis
    axe_val = ax.xaxis if horizontal else ax.yaxis
    ticks = np.asarray(axe_cat.get_ticklocs())
    noms = [t.get_text() for t in axe_cat.get_ticklabels()]
    assert len(noms) == 6 and set(noms) == set(table.index), "Classes incorrectes"

    figure.canvas.draw()
    renderer = figure.canvas.get_renderer()
    obtenu = {}
    positions = {}
    for conteneur in conteneurs:
        for barre in conteneur.patches:
            valeur = barre.get_width() if horizontal else barre.get_height()
            if not np.isfinite(valeur) or valeur == 0:
                continue
            centre = (barre.get_y() + barre.get_height() / 2 if horizontal
                      else barre.get_x() + barre.get_width() / 2)
            classe = noms[int(np.argmin(np.abs(ticks - centre)))]
            assert classe not in obtenu, f"Plusieurs barres pour {classe}"
            obtenu[classe] = valeur
            point = (0, centre) if horizontal else (centre, 0)
            positions[classe] = ax.transData.transform(point)[1 if horizontal else 0]

    assert set(obtenu) == set(table.index), "Barres manquantes ou inattendues"
    ordre = sorted(positions, key=positions.get, reverse=horizontal)
    assert table.loc[ordre, "win"].is_monotonic_decreasing, "Classement visuel incorrect"

    valeurs = np.array([obtenu[c] for c in ordre])
    taux = table.loc[ordre, "win"].to_numpy()
    facteur = 1 if np.allclose(valeurs, taux) else 100
    assert np.allclose(valeurs, taux * facteur), "Taux de victoire incorrects"
    bas, haut = sorted(ax.get_xlim() if horizontal else ax.get_ylim())
    assert np.isclose(bas, 0) and facteur <= haut <= facteur * 1.25, "Échelle incohérente"

    # Vérifier la conversion des graduations en pourcentage.
    graduations = axe_val.get_ticklocs()
    textes = axe_val.get_ticklabels()
    for graduation, texte in zip(graduations, textes):
        if 0 <= graduation <= facteur:
            libelle = texte.get_text().strip().replace("%", "").replace(",", ".").strip()
            assert np.isclose(float(libelle), graduation * 100 / facteur), "Graduations non exprimées en %"
    assert axe_val.get_label().get_text() == "Taux de victoire (%)", "Libellé d'axe incorrect"

    # Contrôler les effectifs affichés près de chaque catégorie.
    effectifs = {}
    for texte in ax.texts:
        contenu = texte.get_text().strip()
        trouve = re.search(r"\bn\s*[:=]\s*(\d+)\b|\b(\d+)\s+observations?\b", contenu, re.I)
        if trouve:
            nombre = int(trouve.group(1) or trouve.group(2))
        elif contenu.isdigit():
            nombre = int(contenu)
        else:
            continue
        boite = texte.get_window_extent(renderer)
        centre = (boite.y0 + boite.y1) / 2 if horizontal else (boite.x0 + boite.x1) / 2
        classe = min(positions, key=lambda c: abs(positions[c] - centre))
        effectifs.setdefault(classe, []).append(nombre)

    for classe in ordre:
        assert int(table.loc[classe, "n_obs"]) in effectifs.get(classe, []), f"Effectif absent ou incorrect : {classe}"

    print("[OK] Six taux, classement, échelle et effectifs vérifiés")
except (AssertionError, KeyError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Graphique des taux : {erreur}")

# %% [markdown]
# ## 7. Dataviz 3 : Chercher la corrélation (Scatter Plot)

# %%
fig_scatter, ax = plt.subplots(figsize=(9, 5.5), layout="constrained")
sns.scatterplot(
    data=df_pro,
    x="damage",
    y="salary_usd",
    hue="champion",
    style="champion",
    palette="colorblind",
    s=45,
    alpha=0.8,
    ax=ax,
)

ax.set_title("Dégâts infligés et salaire des joueurs (observations Pro)")
ax.set_xlabel("Dégâts infligés")
ax.set_ylabel("Salaire (USD)")
ax.legend(title="Classe", loc="center left", bbox_to_anchor=(1.02, 0.5))

plt.show()

# %% [markdown]
# ### Analyse du nuage de points
#
# Sur les 573 observations Pro, les dégâts et le salaire ne montrent aucune relation visible (corrélation de Pearson d'environ -0,04) : à dégâts égaux, les salaires couvrent toute l'échelle. Le nuage se sépare surtout par classe, l'Archer et l'Assassin se concentrant sur des dégâts élevés (environ 27 000 en moyenne) et les autres sur des dégâts plus faibles, avec des salaires comparables. Cette absence d'association ne dit rien sur une cause, et elle doit être lue avec prudence : les 573 points ne viennent que de 50 joueurs, dont le salaire est répété sur chacune de leurs observations (d'où les lignes horizontales du nuage). Ce ne sont donc pas 573 salaires indépendants.

# %% [markdown]
# ## 7.1 Tests
# %%
from collections import Counter
import numpy as np
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.collections import PathCollection

try:
    figure = globals().get("fig_scatter")
    pro = globals().get("df_pro")
    assert isinstance(figure, Figure), "Figure fig_scatter manquante ou invalide"
    assert isinstance(pro, pd.DataFrame), "df_pro absent ou invalide"
    assert not pro.empty and pro["division"].eq("Pro").all(), "Périmètre Pro invalide"

    def points_visibles(ax):
        points = []
        for collection in ax.collections:
            if not isinstance(collection, PathCollection) or not collection.get_visible():
                continue
            coords = np.ma.asarray(collection.get_offsets(), dtype=float)
            if coords.size == 0:
                continue
            assert not np.ma.getmaskarray(coords).any(), "Coordonnées masquées"
            assert np.isfinite(coords).all(), "Coordonnées invalides"
            points.extend(map(tuple, np.asarray(coords)))
        return points

    nuages = [(ax, points_visibles(ax)) for ax in figure.axes]
    nuages = [(ax, points) for ax, points in nuages if points]
    assert len(nuages) == 1, "Un nuage de points non vide attendu"
    ax, points = nuages[0]

    attendu = Counter(map(tuple, pro[["damage", "salary_usd"]].to_numpy(dtype=float)))
    assert Counter(points) == attendu, "Coordonnées incorrectes ou observations manquantes/dupliquées"

    classes = set(pro["champion"])
    assert len(classes) == 6, "Six classes attendues dans df_pro"
    legendes = ([ax.get_legend()] if ax.get_legend() is not None else []) + list(figure.legends)
    noms = {texte.get_text() for legende in legendes for texte in legende.get_texts()}
    assert classes.issubset(noms), "Classes manquantes dans la légende"

    print("[OK] Coordonnées, observations Pro et six classes dans la légende vérifiées")
except (AssertionError, KeyError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Nuage de points : {erreur}")

# %% [markdown]
# ## Rapport exécutif
#
# L'Archer gagne le plus souvent : 85,4 % de victoires sur 96 observations Pro, devant l'Assassin (77,3 % sur 97), alors que les quatre autres classes restent entre 21 % et 30 %.
#
# Le Warrior est la classe la plus fréquente (99 observations), mais son taux de victoire n'est que de 24,2 % : être très joué ne signifie pas gagner plus souvent.
#
# L'Archer inflige aussi le plus de dégâts en moyenne (environ 27 600), suivi de près par l'Assassin (environ 26 600), contre 10 000 à 13 600 pour les autres classes.
#
# Le nuage de points ne montre aucune relation visible entre les dégâts et le salaire (corrélation d'environ -0,04).
#
# Limite : les 573 observations Pro ne proviennent que de 50 joueurs dont le salaire est répété, et nous ignorons le niveau individuel : ces résultats décrivent des associations, pas des causes.
#
# Recommandation : étudier les stratégies de l'Archer et de l'Assassin lors des prochains entraînements avant de modifier la composition de l'équipe, et ne pas utiliser le salaire comme indicateur de performance.

# %% [markdown]
# ## 8.1 Grille de vérification (humaine)
#
# - [X] Le titre `## Rapport exécutif` et les 5 à 10 lignes de synthèse sont présents.
# - [X] Les trois questions métier sont traitées et les chiffres correspondent aux résultats du notebook.
# - [X] Au moins un effectif est cité et la popularité est distinguée du taux de victoire.
# - [X] Le rapport s'appuie sur les graphiques et comporte une limite méthodologique pertinente.
# - [X] La recommandation est liée aux observations, sans conclusion non démontrée.
# - [X] Après **Restart & Run All**, toutes les cellules de code s'exécutent sans erreur.
