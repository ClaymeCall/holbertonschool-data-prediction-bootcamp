<!-- Raw task markdown, copied unchanged from the intranet (project 4337). Each task is separated by a TASK marker. -->

## Introduction  
    
Dans un projet Data ou d&#39;intelligence artificielle, une part importante du travail consiste à rendre les données fiables avant de les analyser. Un algorithme, même puissant, produit des résultats douteux s&#39;il reçoit des informations incohérentes : **Garbage In**, **Garbage Out**.
  
Ce projet vous place chez **Retro-Glitch Corp**, une entreprise spécialisée dans la distribution et la valorisation de jeux vidéo rétro. L&#39;entreprise a exporté son ancien catalogue dans `retro_games_corrupted.csv`. Le fichier contient des informations incomplètes, des titres écrits de plusieurs manières, des formats de dates mélangés, des doublons et des prix impossibles.

Votre mission est de **construire un pipeline ETL (Extract, Transform, Load)** : charger ce CSV, restaurer la fiabilité du catalogue avec pandas dans Jupyter, puis **alimenter une collection MongoDB** avec les jeux nettoyés. Le fichier `clean_games.csv` restera un export de contrôle ; la base de données constitue le livrable final.
  
⚠️ **Attention** : le dataset est **synthétique**. Les dates et prix sont fictifs et ne constituent pas des informations historiques sur les jeux concernés.

---

## Ressources
  
#### Documentations officielles :

- [**Python 3**](/rltoken/3URU8f47DXcvqsr8YPv9wQ)
- [**Documentation pandas**](/rltoken/Uc8BIdpsmqxOp0diuMQF3Q)
- [**Jupyter Notebooks dans VS Code**](/rltoken/T6OXERSOS-p17OjYma4Lug)
- [**Antisèche pandas**](/rltoken/WNVXK2jSZ-dyjbvWZq7S_A)
- [**Documentation officielle MongoDB**](/rltoken/P1Gl3h7gpq5-yIKGrfFtNA)
- [**Documentation officielle PyMongo**](/rltoken/6Yl4IlpsYy3I-g63HDvh6A)
- [**MongoDB Compass : connexion**](/rltoken/Te_Kcpyy9MnNSaO_j9LvNg)
  
---

## Objectifs d’apprentissage

À la fin de ce projet, vous devez être en mesure d&#39;expliquer à n&#39;importe qui, **sans l&#39;aide de Google** :
  
- Pourquoi utilise-t-on un **environnement virtuel Python** et comment sélectionner son noyau Jupyter ?
- Qu&#39;est-ce qu&#39;un **Jupyter Notebook**, un `DataFrame` et une `Series` ?
- Comment observer et analyser un fichier CSV avant de commencer à le modifier ?
- Quelle est la différence entre une **valeur manquante**, une **ligne dupliquée** et une **valeur aberrante** ?
- Pourquoi la **médiane** peut-elle être plus pertinente que la **moyenne** dans certaines situations ?
- Pourquoi ne faut-il jamais inventer une valeur pour remplacer une date inconnue ?
- Comment vérifier qu&#39;un dataset nettoyé est suffisamment fiable pour être réutilisé ?
- Que signifient **Extract, Transform et Load (ETL)**, et quel est le rôle de chaque étape ?
- Quelle est la différence entre **une table relationnelle SQL** et **une collection de documents NoSQL** ?
- Comment importer des données depuis Python vers MongoDB et vérifier que l&#39;importation a fonctionné ?
- Pourquoi faut-il adapter certains types de données avant leur insertion dans MongoDB, notamment les dates manquantes ?
- Comment éviter de créer des doublons lorsqu&#39;on exécute plusieurs fois le même processus d&#39;importation ?

---

## Prérequis et contraintes

- **Python 3.10 à 3.13** conseillé ; VS Code et extensions **Python** et **Jupyter**; Docker avec Compose et MongoDB Compass pour la tâche 8.
- Utiliser le fichier source fourni, **sans le modifier**. Toutes les transformations doivent être reproductibles dans le notebook.
- Le dossier du projet doit contenir `requirements.txt`, `.gitignore`, `README.md` et `docker-compose.yml` (fichier de démarrage MongoDB fourni). La dépendance `pymongo` est ajoutée à `requirements.txt` en tâche 8.
- Utiliser un environnement virtuel `.venv`, ne pas le versionner.
- Organiser le notebook par des **titres Markdown** et garder des sorties visibles.
- Respecter l&#39;ordre des tâches ; les bonus n&#39;entrent pas dans la validation du socle.
- Ne pas introduire de traitement fictif : une date inconnue demeure inconnue (`NaT`).

---

## Structure du dépôt

```txt
holbertonschool-data-prediction-bootcamp/
└── 01-operation-glitch/
    ├── data/
    │   ├── retro_games_corrupted.csv  # fourni - à conserver intact
    │   └── clean_games.csv            # à générer
    ├── notebooks/
    │   └── 01_data_cleaning.ipynb
    ├── assets/
    │   └── captures/
    ├── docker-compose.yml            # fourni - MongoDB local de développement
    ├── .gitignore
    ├── requirements.txt
    ├── README.md
    ├── cleaner.py                    # bonus uniquement
    └── app.py                        # bonus uniquement
```

**Contrat de réalisation** : Chaque étape doit laisser une preuve observable dans le notebook. Un `[OK]` valide seulement un critère technique, jamais toute une tâche.  
  
**Comment utiliser les contrôles locaux ?** Exécutez-les **après** votre propre solution. Un contrôle `[OK]` ne remplace ni les explications Markdown ni la vérification du correcteur. Les commandes et snippets ne fournissent pas le nettoyage à copier.

---

Le fichier `clean_games.csv` est un artefact intermédiaire de contrôle ; le catalogue devient exploitable dans la collection MongoDB après la tâche 8.

---

## Plus d&#39;information

#### Fichiers fournis

Deux fichiers sont mis à votre disposition pour réaliser ce projet.

- [**docker-compose.yml**](/rltoken/ThhoXgNS49r0y-9dM3WJIw) - Configuration MongoDB pour la tâche 8.

<!-- ===== TASK 0 (id 41952) : Configuration de l’environnement de travail — 5 pts ===== -->

#### Énoncé :

Vous venez d'intégrer l'équipe technique de **Retro-Glitch Corp**, une entreprise spécialisée dans la distribution et la valorisation de jeux vidéo rétro.

L'entreprise prépare une modernisation de son catalogue historique. Jusqu'à présent, les informations sur les jeux étaient principalement exploitées à partir de fichiers CSV provenant de son ancien système de gestion. Ces données doivent désormais alimenter de nouveaux outils : un catalogue consultable par les équipes, des tableaux de bord pour suivre l'activité et, à terme, une base de données centralisée.

Mais les premiers contrôles ont révélé plusieurs problèmes dans l'export historique : des enregistrements en double, des informations manquantes, des titres incohérents et des valeurs qui semblent incorrectes. Avant de pouvoir utiliser ce catalogue, l'équipe Data doit mettre en place un traitement Python capable d'analyser les données, de les corriger selon des règles définies et de produire un fichier fiable.

**Votre responsable technique vous confie la préparation de l'environnement dans lequel ce traitement sera développé.**

Plusieurs développeurs seront amenés à travailler sur le projet. Chacun doit pouvoir installer les mêmes dépendances, exécuter le notebook et retrouver un environnement fonctionnel, sans perturber les autres projets présents sur sa machine.

Votre première livraison doit donc permettre à n'importe quel membre de l'équipe de récupérer le dépôt Git, d'installer le projet et de commencer à travailler dans les mêmes conditions. Cette préparation servira de base à toutes les prochaines étapes de restauration du catalogue.

<br>

#### Travail demandé

1. Créez le dossier `01-operation-glitch` et l’arborescence indiquée en début de sujet.
2. Créez un environnement virtuel local `.venv`, puis activez-le dans votre terminal.
3. Dans `requirements.txt`, listez `pandas`, `numpy`, `jupyter` et `ipykernel`, puis installez les dépendances. Utilisez des versions compatibles avec Python 3.10 à 3.13.
4. Installez les extensions **Python** et **Jupyter** dans VS Code. Créez le notebook indiqué et sélectionnez le noyau Python de `.venv`.
5. Complétez `.gitignore` pour exclure `.venv/`,` __pycache__/` et `.ipynb_checkpoints/`. Rédigez un `README.md` indiquant les commandes d’installation et d’ouverture du notebook (Windows ou macOS/Linux).

<br>

#### Ressources utiles

- [Environnements virtuels (documentation Python FR)](/rltoken/cp1Fn4uYyg7XtvMLKtkNXg)
- [Jupyter dans VS Code (Microsoft)](/rltoken/T6OXERSOS-p17OjYma4Lug)
- [Choisir un noyau Jupyter (Microsoft)](/rltoken/Z01wOzz9UOcyzcY1weeYXQ)
- [Environnements virtuels Python et dépendances](/rltoken/MyS4Qa7X-_63yke-_4tddw)

<br>

#### Résultat attendu

- Le notebook vierge s’ouvre et peut exécuter une cellule Python.
- Le noyau sélectionné est celui de `.venv`, pas le Python global.
- Le projet est versionnable sans fichiers d’environnement parasites.
- Un autre développeur peut suivre les instructions du `README.md` pour installer et utiliser le projet sur sa machine.

<br>

#### Vérification locale
*Capture d’un terminal Linux. Les versions affichées sont celles de la machine de démonstration, pas des versions à reproduire à l’identique.*

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `requirements.txt, .gitignore, README.md, notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 1 (id 41953) : Importation et audit initial — 10 pts ===== -->

#### Énoncé :
   
L'environnement de développement est prêt. Votre responsable technique vous transmet maintenant le fichier `retro_games_corrupted.csv`, extrait de l'ancien système de gestion de **Retro-Glitch Corp**.

L'entreprise souhaite exploiter ces données dans son futur catalogue numérique. Les équipes commerciales devront pouvoir consulter les références disponibles, retrouver les jeux par plateforme ou par genre et obtenir des informations fiables sur les prix. La direction souhaite également disposer de tableaux de bord pour suivre la composition du catalogue et préparer certaines décisions commerciales.

Mais personne ne sait précisément dans quel état se trouve le fichier historique. Les équipes ont signalé des informations manquantes, des incohérences et des résultats de recherche parfois surprenants. Jusqu'à présent, ces problèmes n'ont jamais fait l'objet d'un diagnostic structuré.

**Votre responsable vous demande donc de réaliser un audit initial des données avant toute opération de nettoyage.**

L'objectif est de dresser un état des lieux objectif : combien d'enregistrements contient le fichier, quelles informations sont disponibles, quels types de données sont utilisés et quelles anomalies sont déjà visibles. Votre analyse permettra à l'équipe Data de déterminer les corrections nécessaires et de disposer d'une référence pour mesurer l'amélioration de la qualité du catalogue.

À ce stade, vous ne devez modifier aucune donnée. Une correction réalisée trop tôt pourrait masquer un problème ou rendre impossible la comparaison avec le fichier d'origine. Votre travail constituera le premier compte rendu technique de l'opération de restauration.

<br>

#### Travail demandé
  
1. Dans le notebook, créez une section Markdown `## 1. Audit initial` et importez la bibliothèque pandas.
2. Chargez `data/retro_games_corrupted.csv` depuis le notebook dans une variable appelée `df`. Attention : le notebook est situé dans `notebooks/`.
3. Affichez les **cinq premières lignes**, le nombre de lignes et de colonnes, puis la liste des noms de colonnes.
4. Affichez les types et les nombres de valeurs non nulles par colonne, puis les statistiques descriptives des colonnes numériques.
5. Ajoutez une cellule Markdown `### Mes observations` : décrivez au moins trois anomalies réellement observées. Ne modifiez aucune donnée à cette étape.

<br>

#### Ressources utiles

- [Lire un fichier CSV avec pandas](/rltoken/qndYazXRT2gpRA6eFY64uA)
- [DataFrame.info](/rltoken/ReAdvjMTV_YVQm13Vz8CyQ)
- [DataFrame.describe](/rltoken/z8o3g_5uKRjsdG6org58Xg)

<br>

#### Résultat attendu

- Un tableau affichant cinq lignes du dataset, suivi de l’état technique de ses colonnes.
- Une analyse textuelle personnelle des anomalies rencontrées.
- Le DataFrame de travail reste disponible sous le nom `df`, avec ses données d’origine.

<br>

#### Vérification locale

Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>

Ce contrôle vérifie que le DataFrame correspond au fichier source et que les données n'ont pas été modifiées. Il ne vérifie pas l'affichage des statistiques, les sorties du notebook ni la qualité de vos observations écrites.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 2 (id 41954) : La chasse aux fantômes (doublons) — 10 pts ===== -->

#### Énoncé : 
  
Votre premier rapport a permis à l'équipe Data de repérer plusieurs problèmes dans le catalogue historique.

L'équipe Reporting de **Retro-Glitch Corp** travaille actuellement sur les indicateurs qui alimenteront les futurs tableaux de bord de l'entreprise. Elle souhaite notamment connaître le nombre de références présentes dans le catalogue et leur répartition par plateforme ou par genre.

Mais un problème apparaît : certaines lignes du fichier semblent strictement identiques. Ces doublons pourraient provenir d'anciens exports successifs du système de gestion, au cours desquels des enregistrements auraient été ajoutés plusieurs fois.

Pour l'entreprise, les conséquences sont concrètes. Un même jeu enregistré plusieurs fois pourrait être comptabilisé plusieurs fois dans les statistiques, apparaître en double dans le catalogue ou fausser certaines analyses commerciales.

**L'équipe Reporting vous demande de supprimer les copies exactes afin de fiabiliser les décomptes.**

Attention toutefois : plusieurs lignes peuvent porter le même titre sans représenter la même référence. Un jeu peut avoir été commercialisé sur différentes plateformes. Deux fiches ayant le même titre, mais des caractéristiques différentes, doivent donc être conservées. Supprimer toutes les lignes portant un nom identique provoquerait une perte d'informations légitimes.

Votre intervention doit respecter une règle précise : **seuls les enregistrements identiques sur l'ensemble des colonnes peuvent être considérés comme des doublons exacts**.

Vous devez mesurer le nombre de copies détectées, montrer quelques exemples et appliquer cette règle au DataFrame. Le résultat sera utilisé par l'équipe Reporting pour produire des indicateurs plus fiables, tout en préservant les références distinctes du catalogue.

<br>

#### Travail demandé

1. Créez la section `## 2. Doublons` dans votre notebook.
2. Calculez le nombre de **doublons exacts** : toutes les colonnes doivent être identiques, pas seulement le titre.
3. Affichez le nombre de doublons détectés ainsi que quelques exemples de lignes concernées.
4. Supprimez les doublons dans votre DataFrame `df` et affichez le nombre de lignes restantes.
5. Ajoutez une phrase expliquant pourquoi deux jeux portant le même titre ne sont pas nécessairement des doublons.

<br>

#### Ressource utile

- [DataFrame.drop_duplicates](/rltoken/lje_eTrft_xrnYU2Wz9Wag)

<br>

#### Résultat attendu

- Un compteur de doublons avant traitement.
- Un DataFrame contenant moins de lignes, sans doublons exacts restants à cette étape.
- Les différentes éditions ou lignes réellement distinctes doivent être conservées.
- Une explication de la règle de suppression utilisée, compréhensible par l'équipe Reporting.

<br>

#### Exemple de sortie

```txt
Doublons détectés : [votre compteur]
Lignes après suppression : [votre compteur]
```

<br>

#### Vérification locale

Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>

**Important :** exécutez ce contrôle immédiatement, avant de commencer l'harmonisation des titres. Il vérifie le nombre de lignes, l'absence de doublons exacts et la conservation des enregistrements distincts. Il ne remplace pas votre explication de la règle de suppression.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 3 (id 41955) : Standardisation textuelle — 9 pts ===== -->

#### Énoncé : 

Après la suppression des doublons exacts, l'équipe Catalogue de **Retro-Glitch Corp** prépare la future recherche par titre. Un premier aperçu met en évidence un problème : certaines références sont écrites en majuscules, d'autres avec des espaces superflus, et plusieurs variantes désignent manifestement le même jeu.

Dans le futur outil, une personne qui recherche un titre doit retrouver les références correspondantes, quelle que soit la façon dont leur nom a été saisi autrefois. Des libellés incohérents compliqueraient aussi les filtres, les exports destinés aux partenaires et les regroupements réalisés par les analystes.

**La responsable du catalogue vous demande donc d'harmoniser les titres sans modifier leur identité.** Votre traitement doit retirer les espaces parasites, adopter une écriture cohérente et conserver les particularités importantes des noms de jeux. Une correction automatique trop agressive pourrait, par exemple, déformer des chiffres romains, supprimer un accent ou altérer un nom commercial.

Votre livrable sera une colonne `Title` fiabilisée dans le DataFrame, accompagnée d'une explication de la limite des transformations automatiques. Le service Catalogue utilisera ces libellés comme base commune pour la consultation et les recherches futures.

<br>

#### Travail demandé

1. Créez la section `## 3. Titres harmonisés`.
2. Dans `Title`, supprimez les espaces au début/à la fin et réduisez les espaces multiples au milieu à un seul espace.
3. Uniformisez les majuscules et les minuscules pour que deux variantes du même titre aient exactement la même écriture.
4. Préservez l’orthographe des noms particuliers : `Final Fantasy VII`, `Street Fighter II`, `GoldenEye 007`, `Pokémon Red`, `Pac-Man`, `Sonic the Hedgehog`, `The Legend of Zelda`.
5. Affichez les titres distincts après transformation et décrivez une limite d’une normalisation automatique naïve (par exemple le traitement des chiffres romains).

<br>

#### Ressources utiles

- [Manipuler des chaînes de caractères avec pandas](/rltoken/X35Ux1WQmbtFf3GyGAfy3A)
- [Series.str.casefold - comparer sans tenir compte de la casse](/rltoken/Wyv14f6HRefC4yDFe-dOsQ)
- [Series.str.replace - harmoniser des espaces](/rltoken/8WzL0hHiZ7LiMMiAWlMKBg)

<br>

#### Résultat attendu

- Plus aucun titre avec des espaces parasites.
- Les variantes d’un même jeu sont regroupées sous une écriture commune.
- Les chiffres romains `II` et `VII`, les accents et l’écriture particulière des titres sont préservés.

<br>

#### Exemple de sortie

Avant / Après - uniquement un exemple de forme, sans utiliser le CSV :

```txt
"  SUPER   ROCKET II "   →   "Super Rocket II"
```

<br>

#### Vérification locale

Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>

**Important :** exécutez ce contrôle immédiatement, avant de commencer le traitement des valeurs manquantes. Il vérifie les espaces, la cohérence des titres, les noms particuliers et la conservation des enregistrements. Il ne remplace pas votre explication sur les limites de la normalisation automatique.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 4 (id 41956) : Comblement des vides (valeurs manquantes) — 10 pts ===== -->

#### Énoncé : 

L'équipe Reporting prépare les premiers indicateurs de **Retro-Glitch Corp** : répartition du catalogue par genre et analyse des prix. Les noms ont été harmonisés, mais plusieurs fiches ne renseignent pas leur genre, leur prix, ou les deux.

Ces absences posent un problème concret. Un tableau de bord qui ignore silencieusement les jeux sans genre sous-estimerait certaines catégories. Une moyenne ou une comparaison des prix pourrait également devenir trompeuse si les valeurs manquantes étaient traitées sans méthode claire.

La responsable Data propose deux règles **pour le traitement analytique de ce catalogue** : afficher explicitement `Unknown` lorsqu'un genre n'est pas connu, et compléter les prix absents avec la médiane calculée sur les prix disponibles, après la première suppression des doublons et avant le filtrage des valeurs aberrantes. Ce montant est une **valeur imputée pour les analyses**, pas la preuve du prix réel du jeu. Il ne doit pas être présenté à un client comme un tarif commercial vérifié.

**Votre mission est d'appliquer ces règles, puis de mesurer leur effet.** L'équipe Reporting doit pouvoir comprendre ce qui a été complété, quelle valeur a été utilisée et pourquoi la médiane a été retenue plutôt que la moyenne. Les prix anormaux restent présents à cette étape : ils seront traités plus tard.

<br>

#### Travail demandé

1. Créez la section `## 4. Valeurs manquantes` et affichez le nombre de valeurs manquantes par colonne **avant** modification.
2. Remplacez les valeurs manquantes de `Genre` par le texte exact `Unknown`.
3. Calculez la **médiane** des valeurs existantes de `Price_Eur`, après suppression des doublons et avant le filtrage des prix aberrants. Arrondissez cette médiane à **deux décimales avec la fonction Python `round(..., 2)`**, puis utilisez le résultat pour compléter les prix manquants. Le montant doit être calculé dans le notebook, et non écrit en dur.
4. Affichez de nouveau les valeurs manquantes de `Genre` et `Price_Eur` ainsi que la médiane utilisée.
5. En Markdown, expliquez en une ou deux phrases pourquoi une médiane est souvent préférable à une moyenne en présence de prix extrêmes.

<br>

#### Ressources utiles

- [Valeurs manquantes dans pandas](/rltoken/18RnFgY5kdN6VWH1COl3ZQ)
- [Series.median](/rltoken/6u8n6yADfg30mhhKPOPG_w)

<br>

#### Résultat attendu

- `Genre` ne comporte plus de cellule manquante.
- `Price_Eur` ne comporte plus de cellule manquante.
- Les prix aberrants **ne sont pas encore supprimés** : ce sera l’objet de la tâche 6. La colonne `Release_Date` n’a pas encore été convertie.

<br>

#### Exemple de sortie

**Sortie attendue exemple avec un autre catalogue :**

```txt
Valeurs manquantes AVANT : tableau de compteurs
Valeurs manquantes APRÈS : Genre = 0, Price_Eur = 0
Médiane utilisée : [valeur calculée sur votre fichier]
```

<br>

#### Vérification locale
Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>
  
**Important :** exécutez ce contrôle, avant de commencer la conversion des dates. Il vérifie le traitement des valeurs manquantes, la médiane utilisée et la conservation des autres données. Il ne vérifie pas vos explications Markdown ni toutes les associations entre les lignes.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 5 (id 41957) : Voyage dans le temps (conversion des dates) — 15 pts ===== -->

#### Énoncé : 
  
Le service Archives de **Retro-Glitch Corp** souhaite pouvoir classer les jeux par période et préparer une chronologie du catalogue. Mais la colonne `Release_Date` mélange plusieurs conventions : dates françaises, dates au format ISO, mois écrits en anglais et valeurs indiquées comme inconnues.

Pour un archiviste, une date mal interprétée peut être plus gênante qu'une date absente. Le texte `05/01/1996`, par exemple, ne doit pas changer de sens selon la configuration d'une machine ou les paramètres par défaut de Python. Un graphique chronologique construit sur des mois inversés donnerait une image fausse de l'histoire du catalogue.

**Votre responsable vous demande de transformer cette colonne en véritables dates exploitables par pandas**, tout en respectant les conventions du fichier. Avant la conversion, vous conserverez une copie des valeurs brutes afin de pouvoir expliquer ou contrôler les transformations. Les valeurs `Unknown` resteront inconnues : les équipes préfèrent une absence clairement identifiée à une date arbitraire.

Le résultat permettra au service Archives de filtrer les références par année, tandis que l'équipe Data pourra distinguer les dates valides des informations indisponibles et documenter les décisions prises pendant la conversion.

<br>

#### Travail demandé

1. Créez la section `## 5. Dates`.
2. Repérez les valeurs `Unknown` : elles indiquent une date **inconnue**, et non le 1er janvier d’une année inventée.
3. Avant toute conversion, conservez une copie de la colonne `Release_Date` dans une variable nommée `dates_brutes`, à l'aide de `.copy()`.
4. Convertissez ensuite `Release_Date` en type datetime pandas. Les formats présents comprennent `JJ/MM/AAAA`, `AAAA-MM-JJ` et `Mon DD, YYYY` (mois anglais). Attention : `05/01/1996` correspond au **5 janvier 1996**, pas au **1er mai 1996**.
5. Une valeur non convertible doit devenir `NaT` sans arrêter le notebook. Consultez notamment les options de format et de gestion des erreurs de `pd.to_datetime`.
6. Affichez le type de la colonne, le nombre de dates inconnues et quelques dates valides converties. Expliquez pourquoi `NaT` n’est pas forcément une erreur de nettoyage.

<br>

#### Ressources utiles

- [Conversion des dates avec pandas - paramètres de format et gestion des erreurs](/rltoken/Phk2G1CpUoUiOSGoj4NYhA)
- [Codes des formats de date en Python](/rltoken/R7CZvMk5qh3DCP9eR-4FYQ)

<br>

#### Résultat attendu

- `Release_Date` a un véritable type datetime pandas.
- Les trois formats valides sont reconnus, et une date ambiguë avec `/` respecte le format français.
- Une variable `dates_brutes` conserve la colonne avant conversion
- Les dates inconnues restent absentes (`NaT`) ; aucune date artificielle n’est créée.

#### Exemple de sortie

**Exemple de sortie (données fictives) :**

```txt
2020-10-07 00:00:00
NaT
2019-04-21 00:00:00
```

<br>

#### Vérification locale

Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>
  
**Important :** Ce contrôle vérifie le type, les Unknown et un cas français ambigu. Il ne prouve pas à lui seul que tous les formats anglais/ISO sont corrects.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 6 (id 41958) : Filtrage des anomalies numériques et second contrôle — 15 pts ===== -->

#### Énoncé : 
  
La direction de **Retro-Glitch Corp** souhaite recevoir une première synthèse du catalogue restauré. L'équipe Finance doit notamment pouvoir comparer les prix des références et fournir au Reporting des données cohérentes.

L'audit révèle encore des montants problématiques : certains prix sont nuls ou négatifs, d'autres se situent hors de la plage retenue pour ce jeu de données. Ces valeurs pourraient fausser les moyennes, les graphiques et les analyses transmises aux responsables métier. La direction fixe donc un **contrat de qualité propre à cet exercice** : ne conserver que les prix strictement supérieurs à 0 € et strictement inférieurs à 1 000 €. Il ne s'agit pas d'une règle universelle sur le prix des jeux vidéo.

**Votre mission est de mesurer les enregistrements exclus, d'appliquer la règle puis de contrôler à nouveau les données.** Un deuxième passage sur les doublons est nécessaire : les opérations précédentes ont pu rendre identiques deux lignes initialement différentes.

L'équipe attend un bilan traçable : nombre de lignes écartées, nombre de références conservées, minimum et maximum des prix et limites encore présentes. Les dates inconnues ne doivent pas disparaître uniquement pour rendre le résultat plus flatteur.

<br>

#### Travail demandé

1. Créez la section `## 6. Prix aberrants et contrôle final`.
2. Avant toute suppression, conservez une copie indépendante du DataFrame dans une variable `df_avant_filtrage`, à l'aide de `.copy()`. Comptez ensuite les lignes pour lesquelles `Price_Eur` est inférieur ou égal à 0, puis celles pour lesquelles il est supérieur ou égal à 1 000.
3. Supprimez du DataFrame les lignes ne respectant pas ces règles ; affichez les compteurs avant et après.
4. Recherchez **une nouvelle fois** les doublons exacts : certaines lignes peuvent être devenues identiques après la normalisation ou le comblement des vides. Supprimez les éventuels nouveaux doublons.
5. Contrôlez les prix minimum et maximum, l’absence de doublons exacts et rédigez un bref bilan : lignes conservées, lignes éliminées, limites persistantes (notamment les dates inconnues).

<br>

#### Ressources utiles

- [Filtrer des lignes avec pandas](/rltoken/AWEVIXMiwS4yZbLJt9uPhQ)
- [DataFrame.drop_duplicates](/rltoken/lje_eTrft_xrnYU2Wz9Wag)

<br>

#### Résultat attendu

- Une variable `df_avant_filtrage` conserve l’état avant filtrage
- Tous les prix conservés sont strictement supérieurs à 0 et strictement inférieurs à 1 000.
- Le DataFrame final ne contient plus de doublons exacts.
- Les dates inconnues peuvent toujours exister ; c’est une limite documentée, pas un échec.

<br>

#### Exemple de sortie

**Sortie attendue - structure à reproduire :**

```txt
Prix non positifs : [nombre]
Prix à 1 000 € ou plus : [nombre]
Doublons après harmonisation : [nombre]
Lignes finales : [nombre]
```

<br>

#### Vérification locale

Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>

**Important :** exécutez ce contrôle, avant l'export du CSV. Il vérifie les limites des prix, l'absence de doublons et la conservation des enregistrements valides. La vérification repose sur `df_avant_filtrage`, qui doit avoir été créé avant toute suppression. Elle ne remplace pas votre bilan Markdown ni les contrôles du correcteur.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb`

---

<!-- ===== TASK 7 (id 41959) : Sauvegarde du catalogue : export et validation — 1 pt ===== -->

#### Énoncé : 

L'équipe Data considère que le nettoyage du catalogue est suffisamment avancé pour préparer une première livraison. Le service Catalogue doit pouvoir consulter le résultat, et les développeurs de la future application souhaitent disposer d'un fichier qu'ils pourront importer dans leurs propres outils.

Or votre DataFrame n'existe pour l'instant que dans le notebook. Un collègue qui ouvre le dépôt ne peut pas exploiter directement les variables de votre session Jupyter. De plus, un export mal réalisé peut introduire une colonne d'index supplémentaire, altérer la représentation des dates ou masquer l'absence de certaines valeurs.

**Votre responsable technique vous demande de publier un CSV propre et de le contrôler comme un destinataire externe le ferait.** Vous devrez enregistrer le fichier à l'emplacement prévu, puis le relire dans un nouveau DataFrame. Le fichier source historique restera intact pour permettre un audit ultérieur.

Le livrable est destiné aux équipes qui n'utilisent pas pandas : il doit respecter les cinq colonnes métier, contenir les enregistrements réellement validés et conserver les limites connues du catalogue. Votre bilan Markdown servira de note de livraison pour expliquer les traitements effectués.

<br>

#### Travail demandé

1. Créez la section `## 7. Export et bilan`.
2. Exportez le DataFrame final dans `data/clean_games.csv`, sans colonne d’index supplémentaire.
3. Relisez ce nouveau CSV dans une **nouvelle variable**, par exemple `df_export`. Vérifiez les colonnes et le nombre de lignes.
4. Affichez quelques lignes du fichier exporté et assurez-vous que les valeurs manquantes des dates n’ont pas été remplacées artificiellement.
5. Terminez par une cellule Markdown `## Bilan du nettoyage` de 5 à 8 lignes : données initiales, modifications, résultat final et ce qui reste à améliorer.

<br>

#### Ressources utiles

- [DataFrame.to_csv](/rltoken/Qwzda2FKYLG0OnJ-F9cm9A)
- [Chemins portables avec pathlib](/rltoken/x1LOTd5srOrUbNxhY8PZ7A)
- [Lire un fichier CSV avec pandas](/rltoken/qndYazXRT2gpRA6eFY64uA)

<br>

#### Résultat attendu

- Le fichier `data/clean_games.csv` existe et peut être ouvert dans VS Code.
- Il contient les cinq colonnes métier attendues, sans sixième colonne d’index automatique.
- Les résultats proviennent du DataFrame final, pas d’un fichier rempli manuellement.

#### Exemple de sortie

**Illustration de la forme d’un export :**

```txt
Title,Genre,Platform,Release_Date,Price_Eur
Astro Runner,Arcade,PC,2020-10-07,29.90
Pixel Quest,Adventure,Switch,,39.50
```

<br>

#### Vérification locale

Contrôle local à exécuter dans une nouvelle cellule du notebook :

<details>
<summary>**▶️ Afficher le test**</summary>

```python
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
```

</details>

**Important :** exécutez ce contrôle, avant de commencer la tâche 8. Il vérifie la structure, les lignes, les dates manquantes et la fidélité des données exportées. Il ne garantit pas à lui seul que le nettoyage effectué dans les tâches précédentes est correct ni que le notebook est entièrement reproductible.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb, data/clean_games.csv`

---

<!-- ===== TASK 8 (id 41960) : Mission ETL : charger le catalogue dans MongoDB — 15 pts ===== -->

#### Énoncé : 

La première version de `clean_games.csv` est validée pour transmission. Chez **Retro-Glitch Corp**, l'équipe qui prépare le futur catalogue numérique veut désormais accéder aux références depuis une base de données, sans analyser un CSV à chaque recherche.

MongoDB a été retenu pour cette première intégration locale. Pour autant, transférer des données ne consiste pas simplement à copier des lignes : les prix doivent rester numériques, les dates connues doivent être enregistrées dans un type compatible BSON et les dates inconnues doivent être représentées par `null`. Une nouvelle exécution ne doit pas multiplier artificiellement les références.

**Votre responsable vous confie la dernière étape du pipeline ETL : le chargement contrôlé du catalogue.** Vous démarrerez un serveur MongoDB avec Docker Compose, préparerez les documents depuis le DataFrame final, puis les insérerez avec PyMongo. Vous vérifierez ensuite leur nombre et leur structure dans le notebook et dans MongoDB Compass.

La manipulation reste limitée à l'environnement local et à la collection réservée au projet. L'objectif est de fournir aux futurs développeurs une base exploitable, de documenter ce qui a été chargé et de prouver qu'une seconde importation ne crée pas de doublons supplémentaires. Vous n'avez pas à développer d'API ni d'interface web.

<br>

#### Travail demandé

1. **Démarrer MongoDB**. Placez le `docker-compose.yml` fourni à la racine du projet, lancez le service avec `docker compose up -d`, puis vérifiez son état. Dans **MongoDB Compass**, connectez-vous à l'instance locale avec `mongodb://localhost:27017`. La base et la collection seront créées lors du premier chargement.
2. **Préparer Python**. Ajoutez `pymongo` dans `requirements.txt`, installez cette dépendance dans `.venv`, puis créez à la fin du notebook une section Markdown `## 8. Chargement MongoDB`. Établissez une connexion et vérifiez que le serveur répond. Utilisez la base `retro_games` et la collection `clean_games`. Conservez la référence à cette collection dans une variable Python nommée `collection`, qui sera utilisée par le contrôle local.
3. **Préparer les documents**. À partir de votre **DataFrame** `df` **final**, créez une liste de dictionnaires Python (un dictionnaire par ligne, avec les cinq colonnes métier). Utilisez les outils de conversion pandas appropriés. Avant l'insertion, rendez les types compatibles avec MongoDB : `Price_Eur` doit être un nombre, `Release_Date` une date Python valide **ou** `None` pour une date inconnue. N'inventez pas de date. Le nombre de documents préparés doit être égal au nombre de lignes du DataFrame.
4. **Charger les données**. Insérez les documents dans `retro_games.clean_games` avec PyMongo, en une opération de chargement de lot. Votre notebook doit pouvoir relancer l'importation sans accumuler les mêmes jeux plusieurs fois. Pour ce projet local, vous pouvez remplacer le contenu de **cette collection dédiée seulement** avant chaque importation. Ne supprimez aucune autre base ou collection.
5. **Contrôler l'importation**. Comptez les documents stockés et vérifiez que ce nombre correspond au nombre de lignes du DataFrame final. Dans **MongoDB Compass**, examinez au moins trois enregistrements et vérifiez qu'un prix est bien numérique, qu'une date connue est enregistrée au format date MongoDB et qu'une date inconnue apparaît sous la valeur `null`. Enregistrez au moins une capture de Compass dans `assets/captures/`.
6. **Vérifier l'idempotence et rédiger le bilan ETL**. Après une première importation réussie, relancez votre cellule d'insertion sans redémarrer MongoDB. Exécutez à nouveau le contrôle local et vérifiez que le nombre de documents reste identique, qu'aucun doublon n'a été créé et que les données stockées correspondent toujours au DataFrame final. Terminez par une cellule Markdown `### Bilan ETL` dans laquelle vous expliquez brièvement les trois étapes **Extract**, **Transform** et **Load**, les contrôles réalisés et le comportement observé lors de la seconde exécution.

<br>

#### Ressources utiles

- [pandas - convertir en dictionnaires (to_dict)](/rltoken/3gztqkhazOB18OeW4eqbHQ)
- [MongoDB Compass - établir une connexion](/rltoken/Te_Kcpyy9MnNSaO_j9LvNg)
- [PyMongo - MongoClient](/rltoken/N30jUn9uD7H7a0qwvegTrg)
- [PyMongo - opérations d'insertion](/rltoken/P2mBawkK3UvKtxS74A28sA)
- [PyMongo - dates et types BSON](/rltoken/r5DQ25CoMLAbS2lkIKrp8g)
- [Docker Compose - démarrer un service](/rltoken/7wFreSAWX3J0VrR0NLDVsg)

<br>

#### Résultat attendu

- Le conteneur MongoDB démarre et la connexion locale fonctionne dans Compass.
- Dans la base `retro_games`, la collection `clean_games` contient **autant de documents que le DataFrame final contient de lignes** ; les cinq colonnes deviennent des champs métier (MongoDB ajoute son identifiant `_id`).
- Les prix sont numériques ; les dates connues sont de type date MongoDB et les inconnues sont `null`, pas des chaînes de caractères "`NaT`" ou "`None`".
- Une seconde exécution du chargement conserve le même nombre de documents et les mêmes données métier, sans créer de doublons.
- Votre notebook affiche un contrôle de quantité et une cellule Markdown avec un court bilan ETL.

<br>

#### Exemple de sortie

Exemple de navigation attendu dans Compass : `localhost:27017` → `retro_games` → `clean_games` → onglet Documents.

```txt
$ docker compose ps
NAME                 SERVICE     STATUS
[conteneur local]    mongodb     Up ...

Notebook :
Connexion MongoDB : [OK]
Documents préparés : [compteur de votre DataFrame]
Documents stockés  : [compteur de votre collection]
Chargement cohérent : [OK / ERREUR]
```

Sortie illustrative : les noms et compteurs réels dépendent de votre environnement.

#### Vérification locale

**Dans le terminal** (aucune installation ni configuration effectuée par le contrôle) :

<details>
<summary>**▶️ Afficher le test**</summary>

```bash
docker compose ps
python -m pip show pymongo
```

**Puis dans une cellule Jupyter, après votre propre insertion :**

```python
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
```

</details>

**Important :** exécutez ce contrôle après votre propre importation, puis après une seconde exécution de la cellule de chargement. Il vérifie la collection utilisée, le nombre de documents, les champs, les types et la fidélité des données. Il ne réalise aucune insertion et ne remplace pas la vérification visuelle dans MongoDB Compass.

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `01-operation-glitch`
- File: `notebooks/01_data_cleaning.ipynb, assets/captures/, requirements.txt, docker-compose.yml, README.md`
