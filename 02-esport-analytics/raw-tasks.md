<!-- Raw task markdown, copied unchanged from the intranet (project 4340). Each task is separated by a TASK marker. -->

## Introduction

Une base de données propre, c'est bien. Une base de données qui révèle des stratégies gagnantes, c'est mieux.

Bienvenue dans les coulisses de l'E-sport professionnel !

La saison vient de s'achever et une prestigieuse structure d'E-sport prépare déjà la suivante. Entre les performances des joueurs, les stratégies de jeu et les budgets de recrutement, la direction dispose de nombreuses données, mais manque encore de réponses pour prendre les bonnes décisions.

C'est là que vous entrez en jeu.

Recrutés en tant que **Data Analysts**, vous rejoignez la cellule d'analyse de la structure. Votre équipe récupère deux fichiers : un répertoire des joueurs et un historique de leurs performances. Ces données constituent votre point de départ pour répondre aux questions de la direction :

- Quelles classes sont les plus populaires sur le circuit professionnel ?
- Quelles classes obtiennent les meilleurs résultats ?
- Les joueurs les mieux rémunérés sont-ils aussi les plus performants ?
- Peut-on identifier des relations entre les différents indicateurs de performance ?

Votre mission : transformer ces données brutes en informations utiles à la prise de décision. Vous devrez croiser les fichiers, isoler les performances du circuit professionnel, calculer des indicateurs fiables et construire des visualisations avec **pandas**, **Matplotlib** et **Seaborn**.

Au terme de votre analyse, vous présenterez vos conclusions dans un **rapport exécutif** destiné à la direction. Vos graphiques devront être lisibles, vos résultats justifiés et vos recommandations appuyées sur les données.

Pour aller plus loin, les missions Advanced vous permettront d'affiner votre analyse, d'identifier des opportunités de recrutement, d'automatiser la production de rapports et de développer un tableau de bord interactif.

<br>

#### ⚠️ Attention au vocabulaire des données

Les fichiers sont **fictifs** : vous disposez de **800 observations de performances individuelles**, pas de 800 matchs collectifs complets.

Chaque ligne de `esport_matches.csv` décrit la performance d'un joueur dans un match. Un même joueur peut donc apparaître plusieurs fois.

La variable `salary_usd` correspond au salaire du joueur et non au match. Sa période (mensuelle ou annuelle) n'est pas précisée.

Vous ne devez donc pas inventer de conclusions sur le salaire mensuel ou la performance d'une équipe dans un match donné. Vos analyses doivent rester cohérentes avec les informations réellement disponibles.

<br>

---

## Ressources

#### Documentation Officielle

- [pandas - fusionner, joindre et concaténer](/rltoken/C_OBauwzsiZTdmMaggLzhQ)
- [pandas - GroupBy et agrégations](/rltoken/Iwo02kivPBtNTUn6_EBIcA)
- [pandas - sélectionner des sous-ensembles de données](/rltoken/CLuc82PCP-D1b0FNnxA3EQ)
- [pandas - agrégations statistiques](/rltoken/Xmz3Ka3SXPVeIKTaRxyfkQ)
- [Matplotlib - tutoriel pyplot](/rltoken/Z3kdXcJNzrYMY75IEJgXTQ)
- [Seaborn - countplot](/rltoken/-yuF_8ra0KMqS7eYXgckNg)
- [Seaborn - scatterplot](/rltoken/prqVAbXq-lbWWI16iaEQgA)
- [Seaborn - exemples](/rltoken/k_vEHAUVrRF1v5F-_uTPjA)
- [Seaborn - barplot et valeurs agrégées](/rltoken/0-DzsfXZhUQMvlbZ26AmTg)
- [Matplotlib - annoter un graphique](/rltoken/SCvTenQ641bBOCzOFe43bA)
- [Plotly Express - graphiques interactifs (optionnel)](/rltoken/_c4rpuR0xVKu-s8BIImmTA)
- [Streamlit - intégrer Plotly (optionnel)](/rltoken/JBaF0s_f0rL8Zoqv-eCwVQ)
- [VS Code - Jupyter Notebooks](/rltoken/cqT8RbukKKADE8P0hd1E2Q)

<br>

---

## Objectifs d'apprentissage

À la fin de ce projet, vous devez être en mesure d'expliquer à n'importe qui, **sans l'aide de Google** :

- Quelle est la différence entre une jointure (merge) et une concaténation de DataFrames ?
- Qu'est-ce qu'une clé de jointure et pourquoi une jointure mal réalisée peut-elle multiplier le nombre de lignes ?
- Comment utiliser `groupby()` pour regrouper des données et calculer une moyenne, un total ou un taux ?
- À quoi servent un diagramme en barres (Bar Chart) et un nuage de points (Scatter Plot), et dans quelles situations les utiliser ?
- Quelle est la différence entre corrélation et causalité, et pourquoi une corrélation ne prouve-t-elle pas une relation de cause à effet ?
- Comment présenter un résultat chiffré à un décideur en expliquant ce qu'il signifie et quelles sont ses limites ?
- Pourquoi est-il important d'afficher un effectif (nombre d'observations) à côté d'un pourcentage ou d'un taux ?
- Quelle est la différence entre un graphique de popularité et un graphique de performance ?
- Comment choisir le graphique le plus adapté à une question métier et le rendre compréhensible pour un public non technique ?

---

## Prérequis et exigences

- **Python 3.10 à 3.13**, VS Code et extensions Python/Jupyter.
- Un environnement virtuel `.venv` pour ce projet, indépendant de ceux des autres projets.
- `requirements.txt` contenant `pandas`, `matplotlib`, `seaborn`, `jupyterlab` et `ipykernel` (ou les composants Jupyter équivalents). Les versions exactes sont à choisir dans la plage compatible et à documenter.
- Un `README.md` expliquant l'installation, le lancement du notebook et le contenu des CSV.
- **Graphiques visibles dans le notebook**, avec titre, axes et unités pertinents ; les couleurs ne doivent pas être le seul moyen de lire l'information.
- Notebook structuré par titres Markdown, avec des observations écrites.
- **Restart & Run All** avant le commit final. Aucune cellule ne doit dépendre d'une ancienne exécution cachée.
- Les vérifications locales permettent de contrôler certains critères techniques. Un résultat `[OK]` ne valide pas à lui seul une tâche complète.

---

## Plus d'information

#### Jeux de données fournis

- **esport_players.csv** : table des **50 joueurs**.
- **esport_matches.csv** : **800 performances observées**.
- **dictionnaire_données.md** : signification des champs et limites des observations.

**Aucun CSV du projet 1 n'est nécessaire. Ne modifiez pas les fichiers sources fournis.**

---

## Structure attendue

```
holbertonschool-data-prediction-bootcamp/
└── 02-esport-analytics/
    ├── data/
    │   ├── esport_players.csv
    │   ├── esport_matches.csv
    │   └── dictionnaire_donnees.md
    ├── notebooks/
    │   └── 02_esport_analysis.ipynb
    ├── assets/                  # bonus uniquement
    ├── .gitignore
    ├── requirements.txt
    ├── requirements-dashboard.txt  # bonus uniquement
    ├── README.md
    ├── report_generator.py      # bonus uniquement
    └── app.py                   # bonus uniquement
```

Les captures et graphiques du sujet sont **des exemples visuels** utilisant d'autres données. Le swe évaluera les résultats et le raisonnement, **pas une seule écriture de code imposée**.

---

<!-- ===== TASK 0 (id 41962) : Base d'opérations et dépendances — 5 pts ===== -->

#### Énoncé :

Le premier briefing de pré-saison vient de se terminer. Dans la salle d'analyse, les écrans s'allument et les archives de la saison sont prêtes à être ouvertes. Le directeur sportif attend vos premiers résultats pour sa prochaine réunion avec les entraîneurs.

Mais avant de plonger dans les données, votre responsable technique vous confie une première mission : préparer un poste d'analyse que le reste de la cellule Data pourra reproduire sur sa propre machine. Hors de question de perdre du temps avec un notebook qui ne fonctionne que sur votre ordinateur.

<br>

#### Travail demandé

1. Créez le dossier `02-esport-analytics` et respectez l'arborescence attendue. Déposez les fichiers fournis dans `data/`.
2. Créez et activez `.venv`, préparez `requirements.txt` avec les dépendances requises et installez-les.
3. Créez `notebooks/02_esport_analysis.ipynb` et sélectionnez le noyau Python de `.venv`.
4. Dans le notebook, ajoutez le titre Markdown `# E-Sport Analytics`, puis la section `## 0. Base d'opérations`. Affichez les versions de Python, pandas, Matplotlib et Seaborn.
5. Complétez `.gitignore` et rédigez le `README.md` du projet.

<br>

#### Ressources utiles

- [Environnements virtuels (documentation Python FR)](/rltoken/LdzyUJnsD7wvuJktZ-3DRA)
- [Jupyter dans VS Code (Microsoft)](/rltoken/cqT8RbukKKADE8P0hd1E2Q)
- [Choisir un noyau Jupyter (Microsoft)](/rltoken/Com2syfIYNqkY_cg_PYnCA)

<br>

#### Résultat attendu

- Un notebook structuré, capable d'exécuter une cellule Python avec le noyau de `.venv`.
- Les versions de Python et des bibliothèques affichées dans le notebook.
- Un environnement fonctionnel, sans conflit de dépendances.
- Un dépôt contenant les fichiers attendus, sans environnement virtuel ni cache versionné.
- Un README permettant à un autre développeur d'installer et de lancer le projet.

<br>

#### Exemple de sortie

```text
Python : 3.12.0
pandas : 2.2.3
Matplotlib : 3.9.2
Seaborn : 0.13.2
```

*Les versions affichées sont données à titre d'exemple.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans le terminal, avec l'environnement virtuel activé :

```bash
python -m pip check
```

Dans une cellule du notebook :

```python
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
```

Ce test vérifie le noyau, les imports et la présence des fichiers. Vérifiez également que les fichiers d'environnement et les caches ne sont pas suivis par Git, et que les instructions du README permettent de reproduire l'installation.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `requirements.txt, .gitignore, README.md, notebooks/02_esport_analysis.ipynb, data/esport_players.csv, data/esport_matches.csv, data/dictionnaire_donnees.md`

---

<!-- ===== TASK 1 (id 41972) : Prise en main des bases de données — 10 pts ===== -->

#### Énoncé :

Les archives de la saison viennent d'arriver dans votre espace de travail. D'un côté, le service recrutement vous transmet le répertoire des joueurs. De l'autre, les analystes de match vous confient leur historique de performances.

Le directeur sportif veut savoir si les classes les plus jouées sont aussi les plus efficaces. Mais les informations sont réparties entre deux fichiers, et personne n'a encore vérifié ce qu'ils contiennent. Avant de répondre à la direction, votre équipe doit comprendre les données dont elle dispose et identifier comment les rapprocher.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 1. Prise en main des données`.
2. Importez pandas (`pd`), Matplotlib (`matplotlib.pyplot` sous `plt`) et Seaborn (`sns`). Chargez les deux CSV dans les DataFrames `df_players` et `df_matches`.
3. Affichez les **3 premières lignes** de chaque DataFrame, leurs dimensions, leurs colonnes et leurs types.
4. Vérifiez la présence d'identifiants manquants et le nombre de valeurs manquantes par colonne.
5. Ajoutez une cellule Markdown `### Observation initiale` : identifiez la clé commune et expliquez ce que représente une ligne dans chaque fichier.

<br>

#### Ressources utiles

- [pandas - Lire et écrire des fichiers](/rltoken/-J6jC5-wEvb5gDRC1yaHpQ)
- [pandas - Premiers aperçus](/rltoken/0lNmcA5bWq6MwIqu-GF4QQ)

<br>

#### Résultat attendu

- Deux DataFrames distincts, `df_players` et `df_matches`, contenant toutes les données des CSV sources.
- Un aperçu des trois premières lignes de chaque tableau, accompagné de ses dimensions, de ses colonnes et de leurs types.
- Un bilan des valeurs manquantes par colonne et des identifiants manquants.
- Une observation Markdown qui identifie la clé commune et distingue les deux granularités.

Les données restent séparées à cette étape.

<br>

#### Exemple de sortie

Exemple avec des données fictives différentes de celles du projet :

```text
Répertoire des joueurs :
 player_id  pseudo      team  salary_usd
       101  PlayerA     Nova       12000
       102  PlayerB    Orion       15000
       103  PlayerC     Nova       11000

Dimensions : (3, 4)

Historique des performances :
 match_id  player_id  champion division  kills  deaths  damage  win
        1        101   ClasseA      Pro      8       3   14000    1
        2        102   ClasseB      Pro      5       6    9000    0
        3        101   ClasseA  Amateur      6       2   11000    1

Dimensions : (4, 8)
```

*Cet exemple illustre les aperçus et les dimensions. Les colonnes, leurs types et le bilan des valeurs manquantes doivent également être affichés. Utilisez les véritables données fournies pour vos résultats.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Le test vérifie que chaque DataFrame contient les colonnes et les données de son CSV, sans perte ni modification de lignes. Les types compatibles peuvent différer selon les options de lecture. Vérifiez séparément que tous les aperçus, les types, le bilan des valeurs manquantes et l'observation Markdown sont présents dans le notebook.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 2 (id 41973) : La grande réunion (Merge) — 15 pts ===== -->

#### Énoncé :

Sur le mur d'écrans de la salle d'analyse, les meilleures performances de la saison défilent. Un record de dégâts attire l'attention du directeur sportif. Il veut savoir quel joueur l'a signé, pour quelle équipe il joue et quel salaire figure dans son dossier.

Problème : les archives de match ne révèlent que les identifiants des joueurs. Le service recrutement possède les informations manquantes. Il est temps de réunir les deux sources. Une mauvaise association pourrait attribuer un record au mauvais joueur ou gonfler artificiellement ses statistiques. Et les entraîneurs comptent sur vos chiffres pour préparer la prochaine saison.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 2. La grande réunion (Merge)`.
2. Réalisez une **jointure interne** entre `df_matches` et `df_players` à partir de la clé commune identifiée. Stockez le résultat dans `df_full`, avec les statistiques et les champs `pseudo`, `team` et `salary_usd`.
3. Affichez les dimensions de `df_full`, quelques lignes et le nombre de valeurs manquantes dans les champs ajoutés.
4. Vérifiez l'unicité des clés attendues, la conservation des identifiants de performance et l'absence de multiplication ou de perte inattendue d'observations.
5. Ajoutez une cellule Markdown `### Contrôle de la jointure` : précisez la cardinalité de la relation, justifiez vos contrôles et expliquez en une phrase pourquoi une concaténation ne convient pas.

<br>

#### Ressources utiles

- [pandas - Fusionner, joindre et concaténer](/rltoken/C_OBauwzsiZTdmMaggLzhQ)
- [pandas - DataFrame.merge](/rltoken/WxAcku7R2ksYr0nQOg18SA)

<br>

#### Résultat attendu

- Un DataFrame `df_full` contenant les 11 colonnes issues des deux sources, avec une ligne par performance individuelle.
- Toutes les performances initiales sont conservées, sans duplication de leur identifiant.
- Chaque performance est associée aux informations du bon joueur, sans valeur manquante dans les trois champs ajoutés.
- Les dimensions, l'aperçu et le bilan des valeurs manquantes sont visibles dans le notebook.
- Une observation Markdown justifie la cardinalité, l'intégrité de la jointure et le choix de la jointure plutôt que de la concaténation.

<br>

#### Exemple de sortie

Exemple avec des données fictives différentes de celles du projet :

```text
 match_id  player_id champion division  kills  deaths  damage  win  pseudo   team  salary_usd
        1        101  ClasseA      Pro      8       3   14000    1 PlayerA   Nova       12000
        2        102  ClasseB      Pro      5       6    9000    0 PlayerB  Orion       15000
        3        101  ClasseA  Amateur      6       2   11000    1 PlayerA   Nova       12000
```

*Un même joueur peut apparaître plusieurs fois. Cet exemple illustre le format du tableau enrichi, pas les résultats du projet. Affichez aussi les dimensions et le bilan des valeurs manquantes.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Ce test vérifie les identifiants, les valeurs initiales et les informations associées à chaque joueur, indépendamment de l'ordre des lignes. Il utilise les DataFrames de la tâche 1. Il ne vérifie ni la méthode de jointure utilisée, ni les affichages, ni l'explication Markdown.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 3 (id 41974) : Le filtre d'élite — 10 pts ===== -->

#### Énoncé :

Dans la salle de stratégie, les entraîneurs préparent leurs choix pour la prochaine saison. Les premières statistiques viennent d'apparaître sur le mur d'écrans, mais un coach remarque que les performances des amateurs sont mélangées à celles des professionnels.

« *Si on veut préparer notre équipe à la compétition de haut niveau, il faut comparer ce qui est comparable.* »

Le directeur sportif vous demande de resserrer l'analyse sur le circuit professionnel. Les archives complètes doivent rester disponibles, mais désormais, seuls les résultats Pro alimenteront vos indicateurs. Votre prochaine mission consiste à définir ce périmètre avant d'établir les premiers classements.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 3. Le filtre d'élite`.
2. À partir de `df_full`, sélectionnez uniquement les lignes dont `division` vaut exactement `Pro`. Stockez-les dans `df_pro`, sous forme de copie indépendante, sans modifier `df_full`.
3. Affichez le nombre d'observations conservées et un aperçu de `df_pro`.
4. Vérifiez qu'aucune observation Amateur ne figure dans cette sélection.
5. Ajoutez une cellule Markdown `### Périmètre d'analyse` : expliquez pourquoi il est important de comparer des indicateurs sur un même périmètre.

<br>

#### Ressources utiles

- [pandas - Sélectionner des sous-ensembles de données](/rltoken/CLuc82PCP-D1b0FNnxA3EQ)
- [pandas - DataFrame.copy](/rltoken/iQPj_xqJ1SDHr_AJiKX5kQ)

<br>

#### Résultat attendu

- Un DataFrame `df_pro` contenant toutes les performances Pro et aucune performance Amateur.
- Les colonnes et les valeurs des observations sélectionnées sont conservées.
- `df_full` contient toujours toutes les observations initiales.
- Le nombre d'observations Pro, leur aperçu et le contrôle de la division sont visibles dans le notebook.
- Une observation Markdown explique le périmètre retenu et son importance pour la comparaison des indicateurs.

Les statistiques et visualisations des tâches suivantes utiliseront `df_pro` comme périmètre d'analyse.

<br>

#### Exemple de sortie

Exemple avec des données fictives différentes de celles du projet :

```text
Observations conservées : 3

 match_id  player_id champion division  kills  deaths  damage  win  pseudo   team  salary_usd
        1        101  ClasseA      Pro      8       3   14000    1 PlayerA   Nova       12000
        2        102  ClasseB      Pro      5       6    9000    0 PlayerB  Orion       15000
        4        103  ClasseC      Pro      7       4   12500    1 PlayerC   Nova       11000

Présence d'observations Amateur : False
```

*Les valeurs sont fictives et illustrent uniquement le format attendu. Utilisez les données du projet pour vos résultats.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Ce test compare les identifiants et les valeurs avec les tableaux des tâches précédentes, sans imposer l'ordre des lignes. Il vérifie également que les performances initiales sont toujours présentes dans `df_full`. Il ne prouve pas que `df_pro` est une copie indépendante et ne contrôle ni les affichages ni l'explication Markdown.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 4 (id 41975) : Révéler la méta (Le GroupBy) — 15 pts ===== -->

#### Énoncé :

La salle de stratégie s'anime. À quelques semaines de la reprise du championnat, les entraîneurs débattent des classes à privilégier. Certains misent sur les personnages qui infligent le plus de dégâts, d'autres sur ceux qu'ils voient le plus souvent remporter leurs parties.

Le directeur sportif interrompt la discussion : « *On ne va pas préparer toute une saison sur des impressions. Je veux des chiffres !* »

À vous de révéler la méta du circuit professionnel. Préparez un classement des classes, comparez leurs performances et donnez aux entraîneurs de quoi défendre leurs choix. Attention toutefois : quelques victoires sur un petit nombre d'observations ne suffisent pas à désigner une classe dominante.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 4. Révéler la méta (Le GroupBy)`.
2. À partir de `df_pro`, utilisez `groupby()` pour calculer, par `champion`, le taux de victoire (moyenne de `win`), les dégâts moyens et le nombre d'observations Pro.
3. Stockez les résultats dans `meta_stats`, avec une ligne par classe et exactement trois colonnes numériques : `win`, `damage` et `n_obs`. Conservez `champion` comme colonne ou index nommé.
4. Triez les six classes par taux de victoire décroissant et affichez le tableau. Les taux peuvent être affichés en pourcentage, mais les valeurs de `win` doivent rester comprises entre 0 et 1.
5. Ajoutez une cellule Markdown `### Interprétation des indicateurs` : expliquez ce que signifie un taux de victoire de `0.75`, puis pourquoi il faut tenir compte de `n_obs` avant de comparer les classes.

<br>

#### Ressources utiles

- [pandas - GroupBy](/rltoken/Iwo02kivPBtNTUn6_EBIcA)
- [pandas - Agrégations nommées](/rltoken/EaXfoSOMsAD3dwXeYwDLCQ)
- [pandas - Taille des groupes](/rltoken/SZ2l6uGrJNynNQ2YAtB4UA)

<br>

#### Résultat attendu

- Un DataFrame `meta_stats` contenant exactement six lignes, une par classe, avec les trois indicateurs demandés.
- Les taux de victoire sont des proportions entre 0 et 1, les dégâts moyens sont numériques et les effectifs correspondent au nombre de performances Pro par classe.
- La somme des effectifs correspond au nombre d'observations de `df_pro`.
- Un tableau lisible, trié par taux de victoire décroissant.
- Une interprétation Markdown expliquant le taux de victoire et l'importance des effectifs.

Ce tableau servira de référence pour le graphique de performance de la tâche 6.

<br>

#### Exemple de sortie

Exemple avec des données fictives différentes de celles du projet :

```text
champion     win    damage  n_obs
Classe A    0.75   18500.5     40
Classe B    0.60   15200.0     50
Classe C    0.45   12300.8     60
```

*Cet exemple illustre le format du tableau. Vos résultats doivent contenir les six classes du projet et être calculés à partir des données fournies.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Ce test vérifie les valeurs du tableau à partir des observations de `df_pro`, validées à la tâche 3. Il accepte les classes en colonne ou en index. Il ne vérifie pas l'utilisation effective de `groupby()`, les affichages ni l'interprétation Markdown. Conservez les valeurs non arrondies dans `meta_stats` ; arrondissez uniquement leur affichage.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 5 (id 41976) : Dataviz 1 : L'art du Bar Chart — 10 pts ===== -->

#### Énoncé :

La réunion des entraîneurs bat son plein. Sur les écrans, le classement des classes vient de tomber. Un coach fait remarquer que les personnages qui gagnent le plus souvent ne sont pas forcément ceux que l'on rencontre le plus dans l'arène.

Le directeur sportif veut éclaircir ce point avant de revoir les stratégies de l'équipe. Il vous demande une première visualisation pour repérer les classes les plus présentes sur le circuit Pro. Plus besoin de parcourir des centaines de lignes : un coup d'œil doit suffire pour comprendre leur répartition.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 5. Dataviz 1 : L'art du Bar Chart`.
2. À partir de `df_pro`, créez avec Seaborn un diagramme en barres représentant le nombre d'observations Pro par `champion`.
3. Faites apparaître les six classes, avec un titre explicite, des noms de classes lisibles et l'unité « Nombre d'observations Pro ».
4. Stockez la figure Matplotlib dans `fig_popularity` et affichez-la dans le notebook.
5. Sous le graphique, ajoutez une cellule Markdown `### Observation du graphique` : décrivez en une phrase les différences de fréquence observées.

<br>

#### Ressources utiles

- [Seaborn - countplot](/rltoken/-yuF_8ra0KMqS7eYXgckNg)
- [Matplotlib - titres et labels](/rltoken/QN-nHX1K0djVxTUPv7b_MQ)

<br>

#### Résultat attendu

- Une figure `fig_popularity` affichée dans le notebook, avec une barre par classe et des effectifs calculés sur les performances Pro.
- Six classes identifiables, un titre explicite et des axes lisibles, avec l'unité demandée.
- Des hauteurs (ou longueurs) de barres correspondant aux effectifs, et non aux taux de victoire.
- Une observation Markdown fidèle aux différences de fréquence réellement observées.

<br>

#### Exemple de sortie

*Ce graphique utilise trois classes et des effectifs fictifs. Il illustre uniquement la représentation attendue. Votre graphique doit afficher les six classes du projet.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Ce test vérifie les catégories et les valeurs des barres, indépendamment de leur ordre, pour un diagramme vertical ou horizontal. Il ne vérifie ni l'utilisation de Seaborn, ni le titre, les unités, la lisibilité ou l'observation Markdown. Ces éléments restent à contrôler séparément.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 6 (id 41977) : Dataviz 2 : Le taux de victoire en un coup d'œil — 10 pts ===== -->

#### Énoncé :

Dans la salle de stratégie, le graphique de popularité est projeté face aux entraîneurs. Un coach s'apprête à bâtir sa composition autour des classes les plus présentes dans l'arène. Son collègue l'interrompt : « Attends, on sait combien de fois elles sont jouées. Mais combien de fois elles gagnent ? »

Le directeur sportif se tourne vers votre cellule Data. Il lui faut un classement des taux de victoire avant de trancher. À vous de confronter les habitudes des joueurs aux résultats observés et de rendre les effectifs visibles : personne ne veut revoir toute une stratégie sur la base d'un pourcentage trompeur.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 6. Dataviz 2 : Le taux de victoire en un coup d'œil`.
2. À partir de `meta_stats`, réalisez avec Seaborn ou Matplotlib un diagramme en barres représentant les six classes, classées par taux de victoire décroissant.
3. Affichez les taux en pourcentage, sur une échelle de 0 à 100 %, avec l'axe « Taux de victoire (%) ». Ne modifiez pas les valeurs de `meta_stats["win"]`.
4. Annotez chaque barre avec son effectif `n_obs` (par exemple `n = …`), issu des données. Ajoutez un titre explicite, stockez la figure dans `fig_winrate` et affichez-la.
5. Sous le graphique, ajoutez une cellule Markdown `### Interprétation des résultats` : en deux phrases, identifiez la classe au taux de victoire le plus élevé et expliquez pourquoi son effectif importe.

<br>

#### Ressources utiles

- [Seaborn - barplot](/rltoken/0-DzsfXZhUQMvlbZ26AmTg)
- [Matplotlib - Barres annotées](/rltoken/SCvTenQ641bBOCzOFe43bA)
- [Matplotlib - Axes et graduations](/rltoken/QN-nHX1K0djVxTUPv7b_MQ)

<br>

#### Résultat attendu

- Une figure `fig_winrate` affichée dans le notebook, contenant une barre par classe, avec les six taux de victoire Pro issus de `meta_stats`.
- Un classement décroissant, lisible de gauche à droite ou de haut en bas, et une échelle exprimée de 0 à 100 %.
- Six effectifs associés aux bonnes classes, calculés à partir des données et affichés près des barres.
- Un titre, des axes et des annotations lisibles, sans modification des valeurs initiales de `meta_stats`.
- Deux phrases Markdown identifiant le meilleur taux observé et expliquant l'importance de l'effectif, sans attribuer de causalité à la classe.

<br>

#### Exemple de sortie

*Les trois classes, leurs taux et leurs effectifs sont fictifs. Le graphique illustre uniquement le format attendu. Votre figure doit représenter les six classes du projet.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Ce test contrôle les valeurs, le classement visuel, l'échelle en pourcentage et les effectifs proches des barres (annotations classiques `n = ...`, `... observations` ou effectif seul).

Il accepte les taux tracés entre 0 et 1 avec un formatteur de pourcentage, ou convertis en 0 à 100 dans la figure. Une marge au-delà de 100 % est tolérée pour les annotations.

Il ne prouve pas que les annotations sont générées à partir des données, ni que `meta_stats` est intégralement resté inchangé. Vérifiez aussi le titre, la lisibilité, l'utilisation de `meta_stats` et l'interprétation Markdown.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 7 (id 41978) : Dataviz 3 : Chercher la corrélation (Scatter Plot) — 10 pts ===== -->

#### Énoncé :

Le directeur sportif quitte la salle de stratégie avec le classement des classes sous le bras. Direction le bureau du recrutement, où les dossiers des joueurs et les budgets de la prochaine saison sont étalés sur la table.

Un recruteur pointe du doigt le salaire d'un joueur : « *À ce prix-là, j'espère qu'il fait des ravages dans l'arène !* » Le responsable financier, lui, demande des preuves avant de valider les prochaines offres.

Votre cellule Data reçoit une nouvelle mission : confronter les dégâts infligés aux salaires des joueurs. Sur vos écrans, chaque performance devient un point. La direction veut savoir si les chiffres dessinent une tendance ou si les résultats sont plus surprenants que prévu.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 7. Dataviz 3 : Chercher la corrélation (Scatter Plot)`.
2. À partir de `df_pro`, créez avec Seaborn un nuage de points : `damage` en abscisse et `salary_usd` en ordonnée.
3. Utilisez `hue="champion"` pour distinguer les six classes. Complétez la couleur par un autre repère visuel, avec une légende lisible.
4. Ajoutez un titre explicite, les libellés des axes et l'unité USD pour le salaire. Stockez la figure dans `fig_scatter` et affichez-la.
5. Sous le graphique, ajoutez une cellule Markdown `### Analyse du nuage de points` : décrivez la relation observée entre dégâts et salaire, sans conclure à une causalité. Expliquez pourquoi les salaires répétés d'un même joueur limitent l'interprétation.

<br>

#### Ressources utiles

- [Seaborn - scatterplot](/rltoken/prqVAbXq-lbWWI16iaEQgA)
- [pandas - Corrélation](/rltoken/YIkO6vmJC07wWeuvLOBSIA)

<br>

#### Résultat attendu

- Une figure `fig_scatter` affichée dans le notebook, représentant toutes les performances Pro, avec un point par observation (certains points peuvent se superposer).
- Les dégâts sur l'axe horizontal et le salaire en USD sur l'axe vertical.
- Les six classes identifiables par la couleur et un repère visuel complémentaire, avec une légende lisible et un titre explicite.
- Une analyse Markdown décrivant la relation réellement observée, sans conclusion causale ni confusion entre performances individuelles et joueurs distincts.

<br>

#### Exemple de sortie

*Les trois classes et les valeurs de cet exemple sont fictives. Le graphique illustre uniquement le format attendu. Votre figure doit représenter toutes les observations Pro et les six classes du projet.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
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
```

Ce test compare les couples dégâts/salaire à ceux de `df_pro`, indépendamment de leur ordre, et tient compte des observations qui ont exactement les mêmes coordonnées. Il contrôle aussi la présence des six classes dans la légende.

Il ne vérifie pas l'association des couleurs ou des formes aux bonnes classes, l'utilisation de Seaborn, les titres, les unités, la lisibilité ou l'analyse Markdown : ces éléments restent à vérifier séparément.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---

<!-- ===== TASK 8 (id 41979) : Le Rapport Exécutif — 15 pts ===== -->

#### Énoncé :

C'est le jour du conseil sportif. Les entraîneurs, le responsable du recrutement et la direction sont réunis autour de la même table. Dans quelques minutes, il faudra discuter des stratégies et des investissements de la prochaine saison.

Vos graphiques sont prêts. Mais le directeur sportif ne veut pas parcourir des centaines de lignes de données ni ouvrir votre code. Il vous laisse quelques minutes pour lui présenter l'essentiel : ce que révèlent les chiffres, ce qu'ils ne permettent pas d'affirmer et ce que la direction pourrait en faire.

À vous de transformer vos découvertes en un rapport qui pourra guider les décisions de la prochaine saison.

<br>

#### Travail demandé

1. Après les graphiques, à la fin des tâches obligatoires du notebook, ajoutez une cellule Markdown portant exactement le titre `## Rapport exécutif`.
2. En **5 à 10 lignes de texte**, identifiez la classe qui gagne le plus souvent, celle qui inflige le plus de dégâts en moyenne et la relation observée entre dégâts et salaire.
3. Appuyez-vous sur au moins **deux résultats chiffrés** du notebook, dont au moins un **effectif**. Distinguez la classe la plus fréquente de celle qui possède le meilleur taux de victoire.
4. Formulez une **limite méthodologique** et terminez par une **recommandation** à la direction, justifiée par vos résultats.
5. Exécutez **Restart & Run All** et vérifiez que le notebook fonctionne depuis un kernel neuf.

<br>

#### Résultat attendu

- Un rapport Markdown de 5 à 10 lignes, placé sous le titre `## Rapport exécutif`, compréhensible par un lecteur non technique.
- Les trois questions métier sont traitées à partir des résultats du notebook, avec au moins deux résultats chiffrés et un effectif.
- Les conclusions s'appuient sur les deux diagrammes en barres et le nuage de points, sans confondre fréquence et performance.
- Une limite méthodologique pertinente et une recommandation cohérente avec les données sont formulées, sans conclusion causale ni prédiction de performance future.
- Le notebook s'exécute intégralement sans erreur depuis un kernel neuf.

<br>

#### Exemple de sortie

Exemple de synthèse avec des classes et des données fictives différentes de celles du projet :

> La Classe A présente le meilleur taux de victoire, avec 75 % de victoires sur 40 observations.
>
> La Classe B est la plus fréquente avec 50 observations, tandis que la Classe C inflige le plus de dégâts en moyenne (21 000).
>
> Le nuage de points suggère une tendance positive entre les dégâts et le salaire.
>
> Cette association ne démontre pas que la rémunération explique les performances, et un même joueur peut apparaître plusieurs fois.
>
> Nous recommandons d'étudier les stratégies de la Classe A dans les prochaines séances d'entraînement avant de modifier la composition de l'équipe.

*Les chiffres et les constats ci-dessus sont fictifs. Cet exemple illustre uniquement la forme du rapport. Vos conclusions et votre recommandation doivent découler des résultats du projet.*

<br>

#### Vérification locale

<details>
<summary>▶️ Afficher la grille de vérification</summary>

Cette tâche comporte une **vérification humaine**, pas un test automatique de rédaction.

Avant de rendre votre notebook, vérifiez les points suivants :

- [ ] Le titre `## Rapport exécutif` et les 5 à 10 lignes de synthèse sont présents.
- [ ] Les trois questions métier sont traitées et les chiffres correspondent aux résultats du notebook.
- [ ] Au moins un effectif est cité et la popularité est distinguée du taux de victoire.
- [ ] Le rapport s'appuie sur les graphiques et comporte une limite méthodologique pertinente.
- [ ] La recommandation est liée aux observations, sans conclusion non démontrée.
- [ ] Après **Restart & Run All**, toutes les cellules de code s'exécutent sans erreur.

Le staff évaluera la cohérence entre vos calculs, vos graphiques, votre analyse et votre recommandation.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `02-esport-analytics`
- File: `notebooks/02_esport_analysis.ipynb`

---
