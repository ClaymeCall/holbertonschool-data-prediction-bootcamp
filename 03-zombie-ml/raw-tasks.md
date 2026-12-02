<!-- Raw task markdown, copied unchanged from the intranet (project 4341). Each task is separated by a TASK marker. -->

## Introduction

**Jour 47 après l'effondrement.**

Les villes sont désertes, les communications sont coupées et les zombies rôdent toujours à l'extérieur. Dans les sous-sols d'un ancien centre de recherche, un bunker abrite les derniers membres d'une cellule scientifique. Les réserves diminuent. Les expéditions de ravitaillement se multiplient, mais toutes ne reviennent pas.

Au cours d'une mission, une équipe récupère le disque dur d'un ancien laboratoire. À l'intérieur : les archives de 1 000 personnes ayant traversé les premières semaines de l'apocalypse. Leur âge, leur vitesse de course, leur arme, leurs rations et une dernière information essentielle : ont-elles survécu ?

Le commandant du bunker réunit ses scientifiques. « *On a des archives, des ordinateurs qui fonctionnent et des zombies devant la porte. Est-ce qu'on peut tirer quelque chose de tout ça ?* »

C'est là que vous entrez en jeu.

Recrutés en tant que **développeurs Machine Learning**, vous rejoignez la cellule scientifique du bunker. Votre mission : exploiter ces observations pour construire un premier modèle de classification capable de prédire une étiquette de survie pour un profil fictif.

Plusieurs questions attendent votre équipe :

- Comment transformer les archives en données utilisables par un algorithme ?
- La vitesse, l'équipement ou les rations permettent-ils de distinguer les survivants ?
- Quel modèle obtient les meilleurs résultats sur des observations qu'il n'a jamais vues ?
- Peut-on faire confiance à un modèle qui prédit correctement beaucoup de cas, mais retrouve peu de survivants ?

Vous allez utiliser **pandas** et **scikit-learn** pour préparer vos données, entraîner une régression logistique et un arbre de décision, comparer leurs performances à une stratégie de référence et analyser leurs erreurs.

Au terme de votre mission, vous présenterez vos conclusions dans le **Rapport du Bunker**. Le commandement attend un diagnostic argumenté : ce que votre modèle a appris, où il se trompe et quelles sont ses limites. Un résultat décevant est aussi un résultat d'expérience, à condition de savoir l'expliquer.

Pour aller plus loin, les missions Advanced vous permettront d'explorer les variables qui influencent l'arbre, de tester de nouveaux profils fictifs, de sauvegarder votre modèle, d'expérimenter avec sa complexité et de développer un simulateur de survie interactif.

<br>

#### ⚠️ Attention aux limites des données

Les 1 000 observations et le scénario sont **entièrement fictifs**. La cible `survived` contient deux étiquettes : `0` pour une personne morte et `1` pour une personne survivante dans les archives simulées.

Une prédiction de classe ne représente pas une probabilité réelle de survie. Un bon score sur ce jeu de données ne prouve pas que le modèle fonctionnerait dans la réalité. Les associations observées ne démontrent pas non plus qu'une arme ou une caractéristique cause la survie.

Ce projet sert à découvrir le Machine Learning et ses limites, pas à prendre des décisions concernant de vraies personnes.

---

## Ressources

#### Documentations officielles :

- [Scikit-learn : apprentissage supervisé](/rltoken/z9WM86g_BYOWti84beY6UA)
- [pandas : premiers pas](/rltoken/-PjGKatXO8zTP02BjCyKDQ)
- [pandas : valeurs manquantes](/rltoken/KkUmP5XJNg4Ijjl5cpJnVw)
- [pandas : One-Hot Encoding](/rltoken/z1J8ACa-Dk5gqeg6cNzhVA)
- [Scikit-learn : train_test_split](/rltoken/Stlio-zjWXP38-YOF1j3Xw)
- [Scikit-learn : régression logistique](/rltoken/VDjFdoy-6JW4AFa5oKod8Q)
- [Scikit-learn : arbres de décision](/rltoken/gOP2NLMeuiUM8SgEx6iOJw)
- [Scikit-learn : métriques d'évaluation](/rltoken/UdHc7P0QBNrAhuYS_5hA6A)
- [Scikit-learn : erreurs courantes et fuites de données](/rltoken/O0jG2kFNq0tt6SPyZmMdPw)
- [Scikit-learn : sauvegarde de modèles (Advanced)](/rltoken/Z2Bm_kXJiOfDlg2k9Jm3wQ)
- [Streamlit : démarrage (Advanced)](/rltoken/Qq2DgpKYDWGMWXOEDM88vQ)
- [VS Code : Jupyter Notebooks](/rltoken/mt1B9Nt3-DYm0rAwyLcpvQ)

<br>

---

## Objectifs d'apprentissage

À la fin de ce projet, vous devez être en mesure d'expliquer à n'importe qui, **sans l'aide de Google** :

- Qu'est-ce que l'apprentissage supervisé et quelle est la différence entre classification et régression ?
- Quelle est la différence entre les variables explicatives `X` et la cible `y` ?
- Pourquoi faut-il traiter les valeurs manquantes avant l'entraînement et comment fonctionne le One-Hot Encoding ?
- Pourquoi sépare-t-on les données d'entraînement et de test, et à quoi servent la stratification et `random_state` ?
- Que font les méthodes `.fit()` et `.predict()` ?
- Comment fonctionnent une régression logistique et un arbre de décision ?
- À quoi servent une baseline, l'accuracy et le rappel, et pourquoi le déséquilibre des classes peut-il rendre un score trompeur ?
- Comment lire une matrice de confusion et distinguer les faux positifs des faux négatifs ?
- Pourquoi une bonne performance sur les données d'entraînement ne garantit-elle pas une bonne généralisation ?
- Pourquoi faut-il respecter les mêmes transformations et le même schéma de colonnes lors d'une nouvelle prédiction ?

---

## Prérequis et contraintes

- **Python 3.10 à 3.13**, VS Code et extensions Python/Jupyter.
- Un environnement virtuel `.venv` (ou `venv`) indépendant de ceux des projets précédents.
- `requirements.txt` contenant `pandas`, `scikit-learn`, `matplotlib`, `seaborn` et `jupyter` ou les composants Jupyter équivalents, dont `ipykernel`. Choisissez des versions compatibles et documentez-les.
- Un `README.md` expliquant l'objectif, les prérequis, l'installation, le lancement et les limites du modèle.
- Un seul notebook `notebooks/03_machine_learning.ipynb`, organisé par titres Markdown, avec les observations et graphiques demandés. Les tâches Advanced 11 et 13 produisent également des fichiers externes.
- Des graphiques visibles et lisibles, avec titres, axes et étiquettes explicites ; la couleur ne doit pas être le seul moyen de lire l'information.
- Ne modifiez pas le CSV initial. Ne mélangez jamais la cible aux variables explicatives. Entraînez les modèles uniquement sur les données d'entraînement.
- **Restart & Run All** avant le commit final : aucune cellule ne doit dépendre d'une ancienne exécution cachée.
- Les vérifications locales contrôlent certains critères techniques. Un résultat `[OK]` ne valide pas à lui seul une tâche complète.

---

## Plus d'informations

#### Structure du dépôt

```text
holbertonschool-data-prediction-bootcamp/
└── 03-zombie-ml/
    ├── data/
    │   ├── zombie_survival.csv
    │   └── dictionnaire_donnees.md
    ├── notebooks/
    │   └── 03_machine_learning.ipynb
    ├── assets/                  # Advanced 11 et 13 uniquement
    │   ├── zombie_model.joblib
    │   └── feature_columns.json
    ├── .gitignore
    ├── requirements.txt
    ├── requirements-streamlit.txt  # Advanced 13 uniquement
    ├── README.md
    └── app.py                   # Advanced 13 uniquement
```

<br>

#### Dictionnaire des données

| **Champ**   | **Signification**                             |
| :---------- | :-------------------------------------------- |
| `age`       | Âge en années                                 |
| `speed_kmh` | Vitesse en km/h                               |
| `weapon`    | Arme ; certaines observations sont manquantes |
| `rations`   | Rations disponibles                           |
| `survived`  | 0 = mort ; 1 = survivant                      |

<br>

#### Fichiers fournis

Fichier CSV mis à votre disposition pour réaliser ce projet.

- **zombie_survival.csv** - Jeux de données.

---

<!-- ===== TASK 0 (id 41963) : Préparation du Bunker - environnement — 7 pts ===== -->

#### Énoncé :

La porte blindée du laboratoire vient de s'ouvrir. Les ordinateurs ont survécu à l'apocalypse, mais leur dernière mise à jour remonte à une époque où les zombies n'existaient que dans les films.

Un technicien rétablit le courant pendant que le commandant dépose le disque dur des archives sur votre bureau. « Vous avez de quoi travailler. Faites-moi simplement en sorte que ces machines ne rendent pas l'âme avant notre première prédiction ! »

Votre première mission consiste à remettre le poste d'analyse en service. Toute la cellule scientifique doit pouvoir reproduire votre environnement, même si vous devez changer d'ordinateur en pleine alerte zombie.

<br>

#### Travail demandé

1. Créez le dossier `03-zombie-ml` avec les sous-dossiers `data/` et `notebooks/`. Déposez les fichiers fournis dans `data/`.
2. Créez et activez un environnement virtuel local `.venv` (ou `venv`), préparez `requirements.txt` avec les dépendances requises et installez-les.
3. Installez les extensions Python et Jupyter de VS Code, ouvrez `notebooks/03_machine_learning.ipynb` et sélectionnez le noyau Python de votre environnement virtuel.
4. Dans le notebook, ajoutez le titre Markdown `# Survie à l’Apocalypse Zombie`, puis la section `## 0. Préparation du Bunker`. Affichez les versions de Python, pandas, scikit-learn, Matplotlib et Seaborn.
5. Complétez `.gitignore` pour exclure au minimum `.venv/`, `venv/`, `__pycache__/` et `.ipynb_checkpoints/`. Rédigez le `README.md` : objectif, prérequis, installation, lancement et limites du modèle fictif.

<br>

#### Ressources utiles

- [Python - Environnements virtuels](/rltoken/90ojlwS7pJJXDTtw5i48hg)
- [VS Code - Jupyter Notebooks](/rltoken/mt1B9Nt3-DYm0rAwyLcpvQ)
- [VS Code - Gestion des noyaux Jupyter](/rltoken/rmj1xBlEmktsBhtvRJ4cxg)
- [Scikit-learn - Installation](/rltoken/fkG7KNyAIFOZ73UtO1K9zA)

<br>

#### Résultat attendu

- Un environnement virtuel isolé, avec les dépendances du projet installées et compatibles entre elles.
- Un notebook structuré, exécutable avec le noyau Python de l'environnement local, affichant les versions de Python et des quatre bibliothèques.
- Les fichiers de données fournis, `requirements.txt`, `.gitignore` et `README.md` présents aux emplacements attendus.
- Un dépôt sans environnement virtuel ni caches versionnés, avec un README permettant à un autre développeur de reproduire l'installation et rappelant le caractère fictif des données et du modèle.

Aucun modèle n'est entraîné à cette étape.

<br>

#### Exemple de sortie

```text
Python : 3.13.5
pandas : 2.2.3
scikit-learn : 1.8.0
Matplotlib : 3.9.2
Seaborn : 0.13.2
```

*Ces versions sont données à titre d'exemple. Les versions installées doivent être compatibles avec Python et les dépendances du projet.*

*Capture de l'environnement de référence fourni avec le projet. Elle illustre le contrôle des versions dans le terminal.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Depuis la racine du projet, avec l'environnement virtuel activé :

```bash
python --version
python -m pip --version
python -m pip check
python -m pip show pandas scikit-learn matplotlib seaborn ipykernel
```

Dans une cellule du notebook :

```python
import sys
from pathlib import Path

import pandas
import sklearn
import matplotlib
import seaborn
import ipykernel

racine = Path.cwd().resolve()
if racine.name == "notebooks":
    racine = racine.parent

assert (3, 10) <= sys.version_info[:2] <= (3, 13), "Version Python incompatible"

environnements = {
    (racine / nom).resolve() for nom in (".venv", "venv")
}
assert Path(sys.prefix).resolve() in environnements, "Mauvais noyau Python"
assert sys.prefix != sys.base_prefix, "Environnement virtuel non actif"

fichiers = [
    "data/zombie_survival.csv",
    "data/dictionnaire_donnees.md",
    "requirements.txt",
    ".gitignore",
    "README.md",
    "notebooks/03_machine_learning.ipynb",
]

for fichier in fichiers:
    assert (racine / fichier).is_file(), f"Fichier absent : {fichier}"

print("[OK] Environnement, dépendances et fichiers vérifiés")
```

Ce contrôle vérifie le noyau sélectionné, les imports et la présence des fichiers. Il accepte `.venv` ou `venv` et ne nécessite pas JupyterLab. Il ne vérifie pas le contenu de `requirements.txt`, du README, du notebook ou de `.gitignore`.

Vérifiez également que `python -m pip check` ne signale aucun conflit, que les versions sont affichées dans le notebook et que l'environnement virtuel et les caches ne sont pas suivis par Git. Pour l'activation de l'environnement sous Windows, macOS ou Linux, consultez la documentation `venv` ci-dessus.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `requirements.txt, .gitignore, README.md, notebooks/03_machine_learning.ipynb, data/zombie_survival.csv, data/dictionnaire_donnees.md`

---

<!-- ===== TASK 1 (id 42004) : Les archives du bunker - Target et Features — 10 pts ===== -->

#### Énoncé :

Le courant est rétabli. Un scientifique branche enfin le disque dur récupéré pendant l'expédition. Les fiches apparaissent à l'écran : des âges, des vitesses de course, des armes et quelques notes de ravitaillement. Une colonne indique même qui a réussi à survivre.

Pendant que le technicien tente de faire taire une alarme un peu trop enthousiaste, le commandant vous demande un premier diagnostic. Les archives sont-elles complètes ? Que sait-on des personnes recensées ? Et quelle information faudra-t-il prédire ?

Avant de construire une IA, votre cellule scientifique doit comprendre ces données et séparer les informations disponibles des réponses historiques. Impossible de confier les réponses au modèle parmi ses variables d'entrée !

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 1. Les archives du bunker - Target et Features`. Chargez `data/zombie_survival.csv` avec pandas dans un DataFrame nommé `df`.
2. Affichez les cinq premières lignes, les dimensions (lignes et colonnes), les types des colonnes et le nombre de valeurs manquantes par colonne.
3. Affichez la distribution de `survived` : nombre de `0` et de `1`. Expliquez en deux phrases la signification de ces étiquettes.
4. Créez `y`, série pandas contenant uniquement `survived`, et `X`, DataFrame contenant les variables explicatives sans la cible. Affichez un aperçu des deux objets et les colonnes de `X`.
5. Ajoutez une cellule Markdown `### Audit initial` : formulez une observation sur la répartition des classes et une autre sur la qualité des données. Ne nettoyez pas encore les valeurs manquantes.

<br>

#### Ressources utiles

- [pandas - Lire et écrire des données](/rltoken/fFtJqHzSUJgdfPo-63BeNA)
- [pandas - Sélectionner des sous-ensembles](/rltoken/hGa60hCdFJUes-215sAT9A)
- [pandas - Valeurs manquantes](/rltoken/KkUmP5XJNg4Ijjl5cpJnVw)

<br>

#### Résultat attendu

- Un DataFrame `df` contenant toutes les observations et les cinq colonnes du CSV, sans modification des données sources.
- Une inspection visible dans le notebook : cinq premières lignes, dimensions, types, valeurs manquantes et effectifs des deux classes de `survived`.
- Un DataFrame `X` contenant uniquement `age`, `speed_kmh`, `weapon` et `rations`, et une Series `y` contenant les étiquettes originales de `survived`. Les deux objets conservent toutes les observations dans le même ordre.
- Les aperçus de `X` et `y`, ainsi que les colonnes explicatives, sont visibles. La cible est absente de `X`.
- Une explication des deux étiquettes et un audit Markdown fondé sur les résultats réellement observés.

<br>

#### Exemple de sortie

Exemple avec huit observations fictives, différentes des données du projet :

```text
   age  speed_kmh       weapon  rations  survived
0   28       15.2        Radio        8         1
1   46        9.4          NaN        3         0
2   33       12.1        Baton        6         0
3   21       18.3        Baton       10         1
4   57        7.8        Radio        2         0

Dimensions : (8, 5)

Types :
age            int64
speed_kmh    float64
weapon        object
rations        int64
survived       int64

Valeurs manquantes :
age          0
speed_kmh    0
weapon       2
rations      0
survived     0

Distribution de survived :
0    5
1    3

Colonnes de X : ['age', 'speed_kmh', 'weapon', 'rations']

Aperçu de X :
   age  speed_kmh       weapon  rations
0   28       15.2        Radio        8
1   46        9.4          NaN        3
2   33       12.1        Baton        6
3   21       18.3        Baton       10
4   57        7.8        Radio        2

Aperçu de y :
0    1
1    0
2    0
3    1
4    0
Name: survived, dtype: int64
```

*Les valeurs et les catégories sont fictives. Cet exemple illustre uniquement le format attendu ; vos résultats doivent provenir du CSV fourni. Selon la version de pandas, le type de la colonne texte peut être affiché différemment.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
from pathlib import Path
import pandas as pd

try:
    racine = Path.cwd().resolve()
    if racine.name in ("notebook", "notebooks"):
        racine = racine.parent

    source = pd.read_csv(racine / "data" / "zombie_survival.csv")
    donnees = globals().get("df")
    features = globals().get("X")
    cible = globals().get("y")
    colonnes = ["age", "speed_kmh", "weapon", "rations"]

    assert isinstance(donnees, pd.DataFrame), "df absent ou invalide"
    assert isinstance(features, pd.DataFrame), "X absent ou invalide"
    assert isinstance(cible, pd.Series), "y doit être une Series pandas"

    pd.testing.assert_frame_equal(donnees, source, check_dtype=False)

    assert features.columns.is_unique, "Colonnes dupliquées dans X"
    assert set(features.columns) == set(colonnes), "Variables explicatives incorrectes"
    assert "survived" not in features.columns, "Fuite de la cible dans X"
    assert features.index.equals(cible.index), "X et y ne sont pas alignés"

    pd.testing.assert_frame_equal(
        features[colonnes], source[colonnes], check_dtype=False
    )
    pd.testing.assert_series_equal(cible, source["survived"], check_dtype=False)

    print("[OK] Données originales, features et cible vérifiées")
except (AssertionError, OSError, ValueError, TypeError, KeyError) as erreur:
    print(f"[ERREUR] Audit initial : {erreur}")
```

Ce test vérifie les données chargées, les colonnes de `X`, les valeurs de `y` et l'alignement des observations. Il accepte un ordre différent des colonnes explicatives, mais pas une modification des lignes ou de leurs valeurs. Il ne contrôle pas les affichages ni la pertinence des observations Markdown. Exécutez-le avant la tâche 2, qui transformera `X`.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 2 (id 42009) : Le langage des machines - Valeurs manquantes et One-Hot Encoding — 15 pts ===== -->

#### Énoncé :

Dans le laboratoire, les premières fiches sont affichées sur les écrans. Un scientifique remarque que plusieurs personnes n'ont aucune information dans la rubrique « arme ». Un collègue propose de les retirer des archives pour aller plus vite.

« *Et si l'équipement de ces personnes n'avait simplement pas été renseigné ?* » rétorque la responsable des données. Effacer leurs fiches reviendrait à perdre une partie de l'histoire. Le commandant tranche : aucune observation ne doit disparaître.

Il reste un autre obstacle : les machines du bunker attendent des nombres, alors que les armes sont décrites avec des mots. À vous de transformer les archives en un langage que les algorithmes pourront comprendre, sans inventer les informations qui manquent.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 2. Le langage des machines - Valeurs manquantes et One-Hot Encoding`. Affichez le nombre de valeurs manquantes de `weapon` dans `X`.
2. Remplacez uniquement ces valeurs manquantes dans `X` par la chaîne exacte `Unknown`. Ne supprimez aucune ligne et ne modifiez ni `df` ni `y`.
3. Avec pandas, encodez `weapon` en colonnes indicatrices (One-Hot Encoding), avec le préfixe `weapon_`. Conservez toutes les catégories, y compris `Unknown`. Les indicateurs peuvent être des booléens ou des valeurs 0/1.
4. Conservez le nom `X` pour le DataFrame préparé. Affichez ses colonnes, ses cinq premières lignes et le nombre de valeurs manquantes restantes par colonne.
5. Ajoutez une cellule Markdown `### Traitement des données` : expliquez pourquoi `Unknown` doit rester identifiable et pourquoi une arme inconnue ne signifie pas nécessairement une absence d'arme.

<br>

#### Ressources utiles

- [pandas : valeurs manquantes](/rltoken/KkUmP5XJNg4Ijjl5cpJnVw)
- [pandas : One-Hot Encoding](/rltoken/z1J8ACa-Dk5gqeg6cNzhVA)
- [Concept: Valeurs manquantes et encodage catégoriel](/rltoken/C1ralQ2RIb7t0eLC9LwblA)

<br>

#### Résultat attendu

- Un DataFrame `X` entièrement numérique ou booléen, contenant toutes les observations initiales dans leur ordre d'origine, sans valeur manquante.
- Les variables `age`, `speed_kmh` et `rations` sont conservées à l'identique. La colonne texte `weapon` est remplacée par une colonne `weapon_...` par catégorie, dont `weapon_Unknown`.
- Pour chaque observation, exactement une colonne indicatrice d'arme est active ; elle correspond à la catégorie d'origine ou à `Unknown` si l'arme était manquante.
- La cible `y` et le DataFrame brut `df` restent inchangés. La cible `survived` est absente de `X`.
- Les affichages demandés et une explication Markdown justifiant la catégorie `Unknown` sont présents dans le notebook.

<br>

#### Exemple de sortie

Exemple avec les huit observations fictives de la tâche 1 :

```text
Valeurs manquantes dans weapon avant traitement : 2

Colonnes de X :
['age', 'speed_kmh', 'rations', 'weapon_Baton', 'weapon_Radio', 'weapon_Unknown']

Aperçu de X :
   age  speed_kmh  rations  weapon_Baton  weapon_Radio  weapon_Unknown
0   28       15.2        8             0             1               0
1   46        9.4        3             0             0               1
2   33       12.1        6             1             0               0
3   21       18.3       10             1             0               0
4   57        7.8        2             0             1               0

Valeurs manquantes après traitement :
age               0
speed_kmh         0
rations           0
weapon_Baton      0
weapon_Radio      0
weapon_Unknown    0
```

*Les catégories et les valeurs sont fictives. Vos colonnes doivent correspondre aux armes présentes dans le CSV fourni. L'ordre des colonnes peut varier ; les booléens `True` et `False` sont également acceptés pour les indicateurs.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
from pathlib import Path
import numpy as np
import pandas as pd

try:
    racine = Path.cwd().resolve()
    if racine.name in ("notebook", "notebooks"):
        racine = racine.parent

    source = pd.read_csv(racine / "data" / "zombie_survival.csv")
    donnees = globals().get("df")
    prepare = globals().get("X")
    cible = globals().get("y")

    assert isinstance(donnees, pd.DataFrame), "df absent ou invalide"
    assert isinstance(prepare, pd.DataFrame), "X absent ou invalide"
    assert isinstance(cible, pd.Series), "y absent ou invalide"
    pd.testing.assert_frame_equal(donnees, source, check_dtype=False)
    pd.testing.assert_series_equal(cible, source["survived"], check_dtype=False)
    assert prepare.index.equals(source.index), "Observations supprimées, ajoutées ou réordonnées"
    assert prepare.columns.is_unique, "Colonnes dupliquées"

    numeriques = ["age", "speed_kmh", "rations"]
    armes = source["weapon"].fillna("Unknown")
    indicateurs = {f"weapon_{arme}" for arme in armes.unique()}
    assert set(prepare.columns) == set(numeriques) | indicateurs, "Colonnes explicatives ou indicatrices incorrectes"
    assert "weapon_Unknown" in prepare.columns, "Catégorie Unknown absente"
    assert all(pd.api.types.is_numeric_dtype(prepare[c]) or
               pd.api.types.is_bool_dtype(prepare[c]) for c in prepare.columns), "Données non numériques"
    assert not prepare.isna().any().any(), "Valeurs manquantes dans X"
    pd.testing.assert_frame_equal(prepare[numeriques], source[numeriques], check_dtype=False)

    assert prepare[list(indicateurs)].isin([0, 1]).all().all(), "Indicateurs non binaires"
    assert prepare[list(indicateurs)].astype(int).sum(axis=1).eq(1).all(), "Une seule arme active par observation attendue"

    for arme in armes.unique():
        obtenu = prepare[f"weapon_{arme}"].to_numpy(dtype=int)
        attendu = armes.eq(arme).to_numpy(dtype=int)
        assert np.array_equal(obtenu, attendu), f"Encodage incorrect : {arme}"

    print("[OK] Données, cible, catégories et encodage vérifiés")
except (AssertionError, OSError, ValueError, TypeError, KeyError) as erreur:
    print(f"[ERREUR] Préparation des données : {erreur}")
```

Ce test compare le résultat aux données sources, sans imposer l'ordre des colonnes ni le type booléen ou numérique des indicateurs. Il vérifie les catégories, les valeurs de chaque indicateur, les observations conservées et la cible inchangée. Il ne contrôle pas les affichages, l'utilisation effective de pandas pour encoder les catégories ni l'explication Markdown.

Exécutez ce contrôle avant la tâche 3. Dans cette initiation, les catégories sont déterminées à partir des archives complètes avant le split. En pratique, un encodeur qui apprend ses catégories doit être ajusté sur le train uniquement ; le concept 03 développe cette approche.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 3 (id 42010) : Le grand clivage - Séparer Train et Test — 12 pts ===== -->

#### Énoncé :

Le laboratoire est en pleine effervescence. Les archives sont enfin prêtes et un scientifique s'apprête à lancer le premier entraînement. Son collègue lui arrache le clavier des mains : « *Attends ! Si on lui donne toutes les réponses maintenant, comment saura-t-on s'il a vraiment appris ?* »

Le commandant fait apporter deux caisses métalliques. La première contiendra les fiches accessibles aux machines. La seconde sera placée sous scellés jusqu'au contrôle final. Dans le couloir, un zombie particulièrement obstiné tente de passer son badge à l'envers devant le lecteur de sécurité.

Votre mission : répartir les archives entre apprentissage et évaluation, sans mélanger les deux lots et sans déséquilibrer davantage les groupes de survivants et de non-survivants.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 3. Le grand clivage - Séparer Train et Test`.
2. À partir de `X` préparé et `y`, utilisez `train_test_split` pour obtenir `X_train`, `X_test`, `y_train` et `y_test`, avec `test_size=0.2`, `random_state=42` et `stratify=y`.
3. Affichez les dimensions des quatre objets et vérifiez que les observations d'entraînement et de test sont distinctes.
4. Affichez la proportion de la classe `1` dans `y_train` et `y_test`.
5. Ajoutez une cellule Markdown `### Séparation des données` : expliquez pourquoi le modèle ne doit pas recevoir le jeu test pendant `.fit()` et à quoi sert la stratification.

<br>

#### Ressources utiles

- [Scikit-learn : train_test_split](/rltoken/Stlio-zjWXP38-YOF1j3Xw)
- [Scikit-learn : erreurs courantes et fuites de données](/rltoken/O0jG2kFNq0tt6SPyZmMdPw)

<br>

#### Résultat attendu

- Quatre objets distincts : `X_train`, `X_test` (DataFrames pandas), `y_train`, `y_test` (Series pandas).
- Toutes les observations sont réparties entre les deux ensembles, avec 80 % pour l'entraînement et 20 % pour le test. Aucune observation n'appartient aux deux ensembles.
- Les deux DataFrames conservent les mêmes colonnes que `X`, dans le même ordre. Chaque cible reste associée à sa ligne d'origine.
- Les proportions de la classe `1` restent proches de celle du jeu complet grâce à la stratification.
- Les dimensions, les proportions et le contrôle de séparation sont visibles, ainsi qu'une explication Markdown du rôle du jeu test.

Aucun modèle n'est entraîné à cette étape.

<br>

#### Exemple de sortie

Exemple avec un autre jeu de données fictif de 50 observations et 6 variables explicatives :

```text
Dimensions de X_train : (40, 6)
Dimensions de X_test  : (10, 6)
Dimensions de y_train : (40,)
Dimensions de y_test  : (10,)

Proportion de la classe 1 dans y_train : 30.00 %
Proportion de la classe 1 dans y_test  : 30.00 %

Observations communes entre train et test : 0
```

*Les dimensions et les proportions sont fictives. Elles illustrent uniquement le format attendu. Vos résultats doivent provenir des données du projet. Conservez les index des observations pour contrôler leur répartition.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedShuffleSplit

try:
    features = globals().get("X")
    cible = globals().get("y")
    train = globals().get("X_train")
    test = globals().get("X_test")
    cible_train = globals().get("y_train")
    cible_test = globals().get("y_test")

    assert all(isinstance(t, pd.DataFrame) for t in (features, train, test)), "DataFrames manquants ou invalides"
    assert all(isinstance(t, pd.Series) for t in (cible, cible_train, cible_test)), "Series manquantes ou invalides"
    assert features.index.is_unique and features.index.equals(cible.index), "Index sources incohérents"
    assert train.index.is_unique and test.index.is_unique, "Observations dupliquées"
    assert train.index.equals(cible_train.index) and test.index.equals(cible_test.index), "Features et cibles non alignées"
    assert set(train.index).isdisjoint(test.index), "Observations partagées entre train et test"
    assert set(train.index) | set(test.index) == set(features.index), "Partition incomplète ou incorrecte"
    assert len(test) == int(np.ceil(len(features) * 0.2)), "Taille du test incorrecte"
    assert len(train) + len(test) == len(features), "Taille du train incorrecte"
    assert train.columns.equals(features.columns) and test.columns.equals(features.columns), "Colonnes modifiées"

    for sous_ensemble, etiquettes in ((train, cible_train), (test, cible_test)):
        pd.testing.assert_frame_equal(
            sous_ensemble, features.loc[sous_ensemble.index], check_dtype=False
        )
        pd.testing.assert_series_equal(
            etiquettes, cible.loc[sous_ensemble.index], check_dtype=False
        )

    reference = StratifiedShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    positions_train, positions_test = next(reference.split(features, cible))
    assert set(train.index) == set(features.index[positions_train]), "Partition train différente de la référence stratifiée"
    assert set(test.index) == set(features.index[positions_test]), "Partition test différente de la référence stratifiée"

    print("[OK] Partition 80/20, observations, cibles et stratification vérifiées")
except (AssertionError, ValueError, TypeError, KeyError) as erreur:
    print(f"[ERREUR] Séparation train/test : {erreur}")
```

Ce test compare la partition à une séparation stratifiée de référence avec la graine demandée. Il accepte un ordre différent des observations à l'intérieur de chaque ensemble, à condition que les index et les cibles restent alignés. Il vérifie aussi les valeurs des quatre objets à partir de `X` et `y`, validés aux tâches précédentes.

Il ne prouve pas l'utilisation effective de `train_test_split`, ni l'absence de fuite lors des futurs entraînements. Les affichages et l'explication Markdown restent à vérifier. Dans les tâches suivantes, conservez cette partition et entraînez vos modèles uniquement sur `X_train` et `y_train`.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 4 (id 42011) : Première IA - La Régression Logistique — 10 pts ===== -->

#### Énoncé :

Les archives de test sont sous scellés. Dans le laboratoire, le technicien vient de rétablir la dernière machine disponible. Les ventilateurs se mettent à tourner, un écran s'allume et le commandant s'approche : « *Alors, votre intelligence artificielle, elle est prête à apprendre ?* »

La responsable scientifique propose de commencer avec une régression logistique. Malgré son nom, ce modèle peut classer les profils en deux groupes : survivants et non-survivants. Pour apprendre, il disposera des caractéristiques des personnes et des réponses historiques du lot d'entraînement.

À vous de mettre en service ce premier cerveau numérique. Les archives de test restent fermées : le moment de vérifier ce qu'il a appris viendra plus tard.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 4. Première IA - La Régression Logistique`.
2. Importez `LogisticRegression` depuis scikit-learn et instanciez le modèle `log_model`. Prévoyez un nombre d'itérations suffisant (`max_iter`) pour permettre la convergence.
3. Entraînez `log_model` uniquement sur `X_train` et `y_train`, sans modifier la partition de la tâche 3. Vérifiez l'absence d'avertissement de non-convergence ou expliquez celui qui subsiste.
4. Affichez une confirmation de l'entraînement. Vous pouvez également afficher le nombre de variables reconnues par le modèle.
5. Ajoutez une cellule Markdown `### Entraîner ou prédire ?` : expliquez la différence entre `.fit()` et `.predict()` et les données dont chaque méthode a besoin.

<br>

#### Ressources utiles

- [Scikit-learn : LogisticRegression](/rltoken/VDjFdoy-6JW4AFa5oKod8Q)
- [Scikit-learn : erreurs courantes et fuites de données](/rltoken/O0jG2kFNq0tt6SPyZmMdPw)

<br>

#### Résultat attendu

- Un objet `log_model` de type `LogisticRegression`, effectivement entraîné sur les données d'entraînement de la tâche 3.
- Un modèle qui reconnaît toutes les variables explicatives préparées, dans leur ordre d'entraînement, et les deux classes de la cible.
- Un entraînement sans avertissement significatif de non-convergence, ou une justification claire si un avertissement subsiste.
- Une confirmation de l'entraînement visible dans le notebook et une explication Markdown distinguant apprentissage et prédiction.

Le jeu test ne doit jamais être utilisé pour entraîner le modèle. Conservez `log_model` pour les tâches suivantes. Aucun calcul d'accuracy ou de rappel n'est demandé à cette étape.

<br>

#### Exemple de sortie

Exemple obtenu avec un jeu de données fictif différent de celui du projet, contenant six variables explicatives :

```text
Entraînement de la régression logistique terminé.
Nombre de variables reconnues : 6
```

*Le nombre de variables est fictif. Le message de confirmation est libre et l'affichage du nombre de variables reste facultatif.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.utils.validation import check_is_fitted
from sklearn.exceptions import NotFittedError

try:
    modele = globals().get("log_model")
    train = globals().get("X_train")
    cible_train = globals().get("y_train")

    assert isinstance(modele, LogisticRegression), "log_model doit être une LogisticRegression"
    assert isinstance(train, pd.DataFrame), "X_train absent ou invalide"
    assert isinstance(cible_train, pd.Series), "y_train absent ou invalide"
    assert train.index.equals(cible_train.index), "Features et cibles non alignées"

    check_is_fitted(modele)
    assert modele.n_features_in_ == train.shape[1], "Nombre de variables incorrect"
    assert hasattr(modele, "feature_names_in_"), "Noms des variables d'entraînement absents"
    assert list(modele.feature_names_in_) == list(train.columns), "Colonnes ou ordre incorrects"
    assert np.array_equal(modele.classes_, [0, 1]), "Classes 0 et 1 attendues"
    assert modele.coef_.shape == (1, train.shape[1]), "Dimensions des coefficients incorrectes"
    assert modele.intercept_.shape == (1,), "Dimensions de l'intercept incorrectes"
    assert np.isfinite(modele.coef_).all(), "Coefficients non finis"
    assert np.isfinite(modele.intercept_).all(), "Intercept non fini"
    assert np.all(modele.n_iter_ > 0), "Aucune itération d'entraînement détectée"

    print("[OK] Modèle logistique entraîné, variables et classes vérifiées")
except (AssertionError, NotFittedError, AttributeError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Régression logistique : {erreur}")
```

Ce test vérifie le type du modèle, son état entraîné, son schéma de variables et ses paramètres numériques. Il suppose que le modèle a été entraîné avec le DataFrame `X_train` dont les colonnes sont nommées.

Il ne prouve pas que seules les lignes d'entraînement ont été utilisées, ni que l'optimisation a convergé. Vérifiez les arguments réels de `.fit()` et les éventuels avertissements lors de l'exécution du notebook. Le staff vérifiera également la confirmation affichée et l'explication Markdown. Aucun score de test n'est calculé ici.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 5 (id 42012) : Deuxième IA - L'Arbre de Décision — 10 pts ===== -->

#### Énoncé :

La première IA du bunker est opérationnelle. Alors que le technicien s'apprête à fermer le terminal, une scientifique débarque avec un tableau couvert de flèches et de questions.

« *Et si notre machine apprenait autrement ? Un arbre de décision pourrait distinguer les profils en enchaînant des questions sur leurs caractéristiques.* » Le commandant accepte de lui donner une chance. Dans le laboratoire, les deux cerveaux numériques vont bientôt se retrouver face aux mêmes archives.

Votre mission : entraîner ce deuxième modèle sans lui donner d'avantage sur son concurrent. Les deux IA devront apprendre à partir des mêmes observations et affronter, plus tard, le même jeu test.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 5. Deuxième IA - L'Arbre de Décision`.
2. Importez `DecisionTreeClassifier` depuis scikit-learn et créez `tree_model` avec `random_state=42`, sans limiter sa profondeur (`max_depth=None`).
3. Entraînez `tree_model` uniquement sur les mêmes `X_train` et `y_train` que la régression logistique. Ne modifiez pas la partition de la tâche 3, ni les données d'entraînement ou de test.
4. Affichez une confirmation de l'entraînement. Conservez `log_model` et `tree_model` dans le notebook pour les tâches suivantes.
5. Ajoutez une cellule Markdown `### Une comparaison équitable` : expliquez pourquoi les deux modèles doivent être évalués sur le même jeu test.

<br>

#### Ressources utiles

- [Scikit-learn : arbres de décision](/rltoken/gOP2NLMeuiUM8SgEx6iOJw)
- [Scikit-learn : DecisionTreeClassifier](/rltoken/sCO7ekLW9zzKttXGWWvupQ)

<br>

#### Résultat attendu

- Un objet `tree_model` de type `DecisionTreeClassifier`, entraîné avec `random_state=42` et sans limite de profondeur.
- Les deux modèles `log_model` et `tree_model` sont entraînés et disponibles dans le notebook. Ils ont utilisé les mêmes variables explicatives et les mêmes observations d'entraînement.
- L'arbre reconnaît les deux classes de la cible et toutes les variables explicatives, dans leur ordre d'entraînement.
- La partition train/test et les valeurs des quatre objets issus de la tâche 3 restent inchangées.
- Une confirmation de l'entraînement et une explication Markdown de l'intérêt d'un jeu test commun sont visibles.

Aucun score de test n'est demandé à cette étape. La comparaison des modèles aura lieu à la tâche 6.

<br>

#### Exemple de sortie

Exemple obtenu avec un jeu de données fictif différent de celui du projet :

```text
Entraînement de l'arbre de décision terminé.
Nombre de variables reconnues : 6
Les deux modèles sont disponibles pour l'évaluation.
```

*Le nombre de variables est fictif. Le message de confirmation est libre ; l'affichage du nombre de variables et de la disponibilité des modèles est facultatif.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedShuffleSplit
from sklearn.utils.validation import check_is_fitted
from sklearn.exceptions import NotFittedError

try:
    arbre = globals().get("tree_model")
    logistique = globals().get("log_model")
    features = globals().get("X")
    cible = globals().get("y")
    train = globals().get("X_train")
    test = globals().get("X_test")
    cible_train = globals().get("y_train")
    cible_test = globals().get("y_test")

    assert isinstance(arbre, DecisionTreeClassifier), "tree_model doit être un DecisionTreeClassifier"
    assert isinstance(logistique, LogisticRegression), "log_model absent ou invalide"
    assert arbre.random_state == 42, "random_state=42 attendu"
    assert arbre.max_depth is None, "Aucune limite de profondeur attendue"
    check_is_fitted(arbre)
    check_is_fitted(logistique)

    assert all(isinstance(t, pd.DataFrame) for t in (features, train, test)), "DataFrames manquants"
    assert all(isinstance(t, pd.Series) for t in (cible, cible_train, cible_test)), "Cibles manquantes"
    assert features.index.is_unique and features.index.equals(cible.index), "Index sources incohérents"
    assert train.index.is_unique and test.index.is_unique, "Observations dupliquées"
    assert train.index.equals(cible_train.index) and test.index.equals(cible_test.index), "Cibles non alignées"

    reference = StratifiedShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    pos_train, pos_test = next(reference.split(features, cible))
    assert set(train.index) == set(features.index[pos_train]), "Partition train modifiée"
    assert set(test.index) == set(features.index[pos_test]), "Partition test modifiée"
    for ensemble, etiquettes in ((train, cible_train), (test, cible_test)):
        pd.testing.assert_frame_equal(ensemble, features.loc[ensemble.index], check_dtype=False)
        pd.testing.assert_series_equal(etiquettes, cible.loc[ensemble.index], check_dtype=False)

    for modele in (arbre, logistique):
        assert modele.n_features_in_ == train.shape[1], "Nombre de variables incorrect"
        assert list(modele.feature_names_in_) == list(train.columns), "Colonnes ou ordre incorrects"
        assert np.array_equal(modele.classes_, [0, 1]), "Classes 0 et 1 attendues"

    assert arbre.tree_.n_node_samples[0] == len(train), "Effectif à la racine incorrect"
    assert arbre.tree_.node_count >= 1, "Arbre invalide"

    print("[OK] Arbre entraîné, paramètres, modèles et partition vérifiés")
except (AssertionError, NotFittedError, AttributeError, ValueError, TypeError, KeyError) as erreur:
    print(f"[ERREUR] Arbre de décision : {erreur}")
```

Ce test vérifie les paramètres de l'arbre, l'état entraîné des deux modèles, leurs variables et leurs classes. Il compare également les quatre objets train/test à `X` et `y`, validés lors des tâches précédentes, sans imposer l'ordre des lignes à l'intérieur de chaque ensemble.

Le contrôle de l'effectif à la racine suppose un entraînement sur les observations du train, sans pondération nulle ni rééchantillonnage. Le test ne prouve pas à lui seul que les deux appels `.fit()` ont utilisé exactement les données demandées : vérifiez le code d'entraînement. Il ne contrôle pas la confirmation affichée ni l'explication Markdown. Aucun score de test n'est calculé ici.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 6 (id 42013) : Le Verdict - Baseline, Accuracy et Rappel — 15 pts ===== -->

#### Énoncé :

Dans la salle de contrôle, les deux IA sont prêtes. Le commandant brise les scellés des archives de test. Un technicien, un peu trop sûr de lui, annonce qu'il a lui aussi trouvé une stratégie : « *Je prédis que personne ne survit. Vu l'état du monde, je devrais avoir pas mal de bonnes réponses !* »

La responsable scientifique lui accorde une place dans le tableau des résultats. Sa stratégie servira de référence. Les deux IA devront désormais répondre aux mêmes fiches, sans avoir accès à leurs réponses pendant l'entraînement.

Le commandant veut savoir laquelle reconnaît réellement les survivants. À vous de comparer les trois approches : un bon score global suffira-t-il à convaincre le conseil du bunker ?

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 6. Le Verdict - Baseline, Accuracy et Rappel`.
2. Créez `baseline_model` avec `DummyClassifier(strategy="most_frequent")` et entraînez-le sur `X_train` et `y_train` uniquement.
3. Pour `baseline_model`, `log_model` et `tree_model`, prédisez les étiquettes de `X_test` uniquement. Stockez les résultats dans `pred_baseline`, `pred_log` et `pred_tree`, respectivement.
4. Calculez l'accuracy et le rappel de la classe `1` (survivant) pour chaque modèle, en comparant ses prédictions à `y_test`. Présentez les six métriques dans un DataFrame `scores`, avec les colonnes `modele`, `accuracy` et `rappel_survivants`. Identifiez les trois lignes par `Baseline`, `Logistique` et `Arbre`.
5. Ajoutez une cellule Markdown `### Interprétation des scores` : quels modèles dépassent la baseline en accuracy ? Lequel retrouve la plus grande proportion de survivants ? Une différence de quelques points suffit-elle à prouver la fiabilité d'un modèle ? Justifiez vos constats avec les résultats obtenus.

<br>

#### Ressources utiles

- [Scikit-learn : DummyClassifier](/rltoken/_0tQMPaAl_y_w6nlEo0_OA)
- [Scikit-learn : accuracy_score](/rltoken/tQLp68OGg835YAyqb_kkKg)
- [Scikit-learn : recall_score](/rltoken/I4QG7Znja2NL3sV0ZGRB2g)

<br>

#### Résultat attendu

- Une baseline entraînée qui prédit la classe majoritaire apprise sur `y_train`, sans utiliser le jeu test pour choisir cette classe.
- Trois vecteurs de prédictions contenant chacun une étiquette 0 ou 1 par observation de `X_test`, dans son ordre d'origine. Les deux IA entraînées aux tâches 4 et 5 sont réutilisées sans réentraînement.
- Un DataFrame `scores` affiché dans le notebook, contenant trois lignes, une par modèle, et les six métriques calculées sur le même `y_test`. Les valeurs numériques restent entre 0 et 1 ; leur affichage peut être exprimé en pourcentage.
- Une interprétation Markdown qui compare les deux IA à la baseline, distingue l'accuracy du rappel des survivants et explique pourquoi un écart de score ne garantit pas la fiabilité future.

**Les modèles n'ont aucune obligation de dépasser la baseline.** Le résultat de l'expérience doit être interprété tel qu'il est.

<br>

#### Exemple de sortie

Exemple avec un autre jeu de données fictif, dont le jeu test contient 50 observations et 10 cas positifs :

```text
    modele  accuracy  rappel_survivants
  Baseline      0.80                0.00
Logistique      0.84                0.50
     Arbre      0.76                0.60
```

*Les scores sont fictifs et illustrent uniquement le format attendu. L'ordre des lignes est libre. Conservez les valeurs non arrondies dans `scores` ; arrondissez uniquement leur affichage. Vos résultats doivent provenir des modèles et du jeu test du projet.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.utils.validation import check_is_fitted
from sklearn.exceptions import NotFittedError

try:
    train = globals().get("X_train")
    test = globals().get("X_test")
    cible_train = globals().get("y_train")
    cible_test = globals().get("y_test")
    tableau = globals().get("scores")
    baseline = globals().get("baseline_model")
    logistique = globals().get("log_model")
    arbre = globals().get("tree_model")

    assert isinstance(train, pd.DataFrame) and isinstance(test, pd.DataFrame), "Jeux de données absents"
    assert isinstance(cible_train, pd.Series) and isinstance(cible_test, pd.Series), "Cibles absentes"
    assert train.index.equals(cible_train.index) and test.index.equals(cible_test.index), "Cibles non alignées"
    assert set(train.index).isdisjoint(test.index), "Train et test se recouvrent"
    assert set(cible_train.unique()) == set(cible_test.unique()) == {0, 1}, "Classes invalides"

    assert isinstance(baseline, DummyClassifier), "DummyClassifier attendu"
    assert baseline.strategy == "most_frequent", "Stratégie most_frequent attendue"
    assert isinstance(logistique, LogisticRegression), "log_model invalide"
    assert isinstance(arbre, DecisionTreeClassifier), "tree_model invalide"
    for modele in (baseline, logistique, arbre):
        check_is_fitted(modele)

    frequences = cible_train.value_counts(normalize=True).reindex(baseline.classes_)
    assert np.allclose(baseline.class_prior_, frequences), "Distribution apprise par la baseline incorrecte"

    assert isinstance(tableau, pd.DataFrame), "scores absent ou invalide"
    colonnes = ["modele", "accuracy", "rappel_survivants"]
    assert tableau.columns.is_unique and set(colonnes).issubset(tableau.columns), "Colonnes de scores manquantes"
    assert len(tableau) == 3 and tableau["modele"].is_unique, "Trois modèles uniques attendus"
    assert set(tableau["modele"]) == {"Baseline", "Logistique", "Arbre"}, "Libellés des modèles incorrects"
    assert all(pd.api.types.is_numeric_dtype(tableau[c]) for c in colonnes[1:]), "Métriques numériques attendues"
    assert tableau[colonnes[1:]].apply(lambda c: c.between(0, 1)).all().all(), "Métriques hors de [0, 1]"

    lignes = tableau.set_index("modele")
    reel = cible_test.to_numpy()
    positifs = reel == 1

    for nom, modele, variable in (
        ("Baseline", baseline, "pred_baseline"),
        ("Logistique", logistique, "pred_log"),
        ("Arbre", arbre, "pred_tree"),
    ):
        prediction = np.asarray(globals().get(variable))
        assert prediction.shape == reel.shape, f"Dimensions incorrectes : {variable}"
        assert np.isin(prediction, [0, 1]).all(), f"Étiquettes invalides : {variable}"
        assert np.array_equal(prediction, modele.predict(test)), f"Prédictions incorrectes : {nom}"

        # Contrôler les métriques par comptage des bonnes réponses.
        exactitude = (prediction == reel).sum() / len(reel)
        rappel = (prediction[positifs] == 1).sum() / positifs.sum()
        assert np.isclose(lignes.loc[nom, "accuracy"], exactitude, rtol=1e-9, atol=1e-12), f"Accuracy incorrecte : {nom}"
        assert np.isclose(lignes.loc[nom, "rappel_survivants"], rappel, rtol=1e-9, atol=1e-12), f"Rappel incorrect : {nom}"

    print("[OK] Baseline, prédictions et six métriques vérifiées")
except (AssertionError, NotFittedError, AttributeError, ValueError, TypeError, KeyError) as erreur:
    print(f"[ERREUR] Évaluation des modèles : {erreur}")
```

Ce test vérifie l'état des modèles, la stratégie de la baseline, la distribution des classes apprise, les prédictions dans l'ordre de `X_test` et les six métriques. Il accepte un ordre différent des lignes du tableau et des vecteurs de prédictions sous forme de listes, de tableaux NumPy ou de Series.

Il s'appuie sur la partition validée à la tâche 3 et les modèles validés aux tâches 4 et 5. Il ne prouve pas que les appels d'entraînement ont utilisé exclusivement le train, ni que les métriques ont été calculées avec les fonctions scikit-learn. Vérifiez le code, les affichages et l'interprétation Markdown séparément. Le test ne fixe aucun score minimal.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 7 (id 42014) : Autopsie des erreurs - Matrice de Confusion — 14 pts ===== -->

#### Énoncé :

Le tableau des scores s'affiche dans la salle de contrôle. Un technicien s'apprête à coller une médaille au-dessus de l'ordinateur gagnant, quand la responsable scientifique lui retire le ruban des mains.

« *Avant de le décorer, regardons les fiches sur lesquelles il s'est trompé !* »

Le commandant ouvre les dossiers individuels. Certains profils ont été déclarés survivants alors que les archives racontent une tout autre histoire. D'autres ont été condamnés par la machine alors qu'ils ont survécu. Dans le couloir, un zombie vêtu d'une blouse de laboratoire tente de se faire passer pour un scientifique en brandissant un badge de cantine.

Votre mission : examiner les erreurs du modèle retenu et les rendre visibles. Le conseil du bunker veut savoir précisément ce que le meilleur score dissimule.

<br>

#### Travail demandé

1. Dans votre notebook, créez la section Markdown `## 7. Autopsie des erreurs - Matrice de Confusion`.
2. Choisissez parmi `log_model` et `tree_model` celui qui obtient la meilleure accuracy sur le jeu test. Stockez le modèle retenu dans `best_model` et ses prédictions sur `X_test` dans `best_predictions`. En cas d'égalité, indiquez votre critère de départage. Ne réentraînez pas les modèles.
3. Calculez la matrice `cm` avec `confusion_matrix` à partir de `y_test` et `best_predictions`, en fixant l'ordre des classes à `[0, 1]`.
4. Affichez les quatre effectifs dans une heatmap Seaborn ou avec `ConfusionMatrixDisplay`. Ajoutez un titre, les axes « Réel » et « Prédit », et les étiquettes `Mort (0)` et `Survivant (1)` sur chaque axe.
5. Sous le graphique, ajoutez une cellule Markdown `### Analyse des erreurs` : indiquez le nombre de faux positifs, expliquez leur signification dans le scénario et définissez un faux négatif.

<br>

#### Ressources utiles

- [Scikit-learn : confusion_matrix](/rltoken/1xRKkVFhBnRLdn-iR9dQZw)
- [Scikit-learn : ConfusionMatrixDisplay](/rltoken/qj0oI5dK2GtbSjdR8rGPkg)
- [Seaborn : heatmap](/rltoken/rMg8WRovGUK_boPkaTzqhg)

<br>

#### Résultat attendu

- `best_model` référence l'un des deux modèles déjà entraînés, celui dont l'accuracy est la plus élevée. En cas d'égalité, le choix est justifié. La baseline n'est pas un modèle candidat à cette sélection.
- `best_predictions` contient une étiquette par observation du jeu test, dans l'ordre de `X_test`.
- `cm` est une matrice numérique 2 × 2 d'effectifs entiers, avec les lignes pour les classes réelles et les colonnes pour les classes prédites, dans l'ordre `[0, 1]`. La somme des quatre cases correspond au nombre d'observations de test.
- Un graphique annoté, lisible, avec les quatre effectifs, un titre et les axes et étiquettes demandés.
- Une analyse Markdown donnant le nombre de faux positifs (réel 0, prédit 1), leur signification et la définition d'un faux négatif (réel 1, prédit 0).

<br>

#### Exemple de sortie

Exemple fictif dans la continuité de la tâche 6, avec 50 observations de test et 10 cas positifs :

```text
Modèle retenu : Logistique
Accuracy : 0.84

Matrice de confusion :
[[37  3]
 [ 5  5]]
```

*Ces effectifs sont fictifs et illustrent uniquement le format attendu. Le graphique doit être généré à partir de vos prédictions réelles. L'interprétation des erreurs doit correspondre aux cases de votre propre matrice.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher le test**</summary>

Dans une cellule du notebook, après votre solution :

```python
import numpy as np
import pandas as pd
from sklearn.utils.validation import check_is_fitted
from sklearn.exceptions import NotFittedError

try:
    test = globals().get("X_test")
    cible = globals().get("y_test")
    logistique = globals().get("log_model")
    arbre = globals().get("tree_model")
    retenu = globals().get("best_model")
    matrice = globals().get("cm")

    assert isinstance(test, pd.DataFrame), "X_test absent ou invalide"
    assert isinstance(cible, pd.Series), "y_test absent ou invalide"
    assert test.index.equals(cible.index), "Observations et cibles non alignées"
    assert set(cible.unique()) == {0, 1}, "Classes réelles invalides"
    assert logistique is not None and arbre is not None, "Modèles manquants"
    assert retenu is logistique or retenu is arbre, "Choisir l'un des deux modèles entraînés"

    reel = cible.to_numpy()
    for modele in (logistique, arbre):
        check_is_fitted(modele)

    exactitudes = [
        np.mean(modele.predict(test) == reel)
        for modele in (logistique, arbre)
    ]
    prediction = np.asarray(globals().get("best_predictions"))
    assert prediction.shape == reel.shape, "Dimensions des prédictions incorrectes"
    assert np.isin(prediction, [0, 1]).all(), "Étiquettes prédites invalides"
    assert np.array_equal(prediction, retenu.predict(test)), "Prédictions du modèle retenu incorrectes"
    assert np.isclose(np.mean(prediction == reel), max(exactitudes)), "Le modèle retenu n'a pas la meilleure accuracy"

    assert isinstance(matrice, np.ndarray) and matrice.shape == (2, 2), "Matrice 2 × 2 attendue"
    assert np.issubdtype(matrice.dtype, np.integer), "Effectifs entiers attendus"
    assert (matrice >= 0).all(), "Effectifs négatifs"
    assert matrice.sum() == len(reel), "Total de la matrice incorrect"

    for classe_reelle in (0, 1):
        for classe_predite in (0, 1):
            effectif = np.count_nonzero(
                (reel == classe_reelle) & (prediction == classe_predite)
            )
            assert matrice[classe_reelle, classe_predite] == effectif, (
                f"Case incorrecte : réel {classe_reelle}, prédit {classe_predite}"
            )

    print("[OK] Modèle retenu, prédictions et quatre effectifs vérifiés")
except (AssertionError, NotFittedError, AttributeError, ValueError, TypeError) as erreur:
    print(f"[ERREUR] Matrice de confusion : {erreur}")
```

Ce test vérifie le choix du modèle selon l'accuracy, ses prédictions et les quatre effectifs à partir du jeu test. Il accepte les deux modèles en cas d'égalité. Il s'appuie sur la partition et les modèles déjà validés lors des tâches précédentes.

Il ne contrôle pas le graphique, l'utilisation effective de `confusion_matrix`, l'absence de réentraînement ou l'explication Markdown. Vérifiez visuellement que les quatre cases, les axes et les classes correspondent à `cm`, et justifiez le départage si nécessaire.

**Limite de l'expérience :** le jeu test sert ici à comparer et à choisir les deux modèles. Le score du modèle retenu n'est donc plus une mesure indépendante de sa sélection. Pour une évaluation finale en conditions professionnelles, on réserverait un test distinct ou on sélectionnerait le modèle sur une validation (Concept 03).

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---

<!-- ===== TASK 8 (id 42015) : Rapport du Bunker - Ce que vaut vraiment votre IA — 7 pts ===== -->

#### Énoncé :

Le conseil du bunker se réunit dans la salle de commandement. Une carte du territoire est déployée sur la table. Les responsables des expéditions attendent les conclusions de votre cellule scientifique : ils veulent savoir ce que les deux IA ont appris des archives.

Le commandant regarde les résultats, puis pose une question : « *Votre meilleure machine se trompe encore. Alors, qu'est-ce qu'on peut réellement en tirer ?* » Derrière lui, le technicien referme discrètement le dossier intitulé « IA infaillible ».

Votre dernière mission consiste à présenter un diagnostic clair au conseil. Expliquez ce que le modèle réussit, où il échoue et pourquoi ses prédictions ne suffisent pas à prendre une décision dans le monde réel. Le commandement attend une conclusion fondée sur les faits, pas une promesse de survie.

<br>

#### Travail demandé

1. À la fin des tâches obligatoires du notebook, créez une cellule Markdown portant exactement le titre `## Rapport du Bunker`.
2. En 8 à 12 lignes de texte, présentez la composition des classes de `survived`, l'accuracy de la baseline et celle des deux modèles.
3. Indiquez le modèle retenu et justifiez ce choix. Commentez son rappel des survivants et le nombre de faux positifs observés.
4. Expliquez au moins une limite du dataset ou de l'évaluation, en rappelant le caractère fictif des données.
5. Concluez en une phrase : utiliseriez-vous ce résultat pour prendre une décision automatique dans la vraie vie ? Justifiez votre réponse.
6. Exécutez **Restart & Run All** avant votre commit final et corrigez les éventuelles erreurs d'exécution.

<br>

#### Ressources utiles

- [VS Code : Jupyter Notebooks](/rltoken/mt1B9Nt3-DYm0rAwyLcpvQ)
- [Scikit-learn : erreurs courantes et fuites de données](/rltoken/O0jG2kFNq0tt6SPyZmMdPw)

<br>

#### Résultat attendu

- Une cellule Markdown `## Rapport du Bunker` contenant une synthèse de 8 à 12 lignes, compréhensible par un lecteur non technique.
- La répartition des deux classes, les accuracies des trois approches et le choix du meilleur des deux modèles sont présentés avec des chiffres conformes aux résultats du notebook.
- Le rappel des survivants et le nombre de faux positifs du modèle retenu sont correctement interprétés, en distinguant les bonnes prédictions globales de la détection des survivants.
- Au moins une limite pertinente des données ou de l'évaluation est expliquée. Le rapport rappelle que les données sont fictives et qu'une prédiction ne garantit pas la survie réelle.
- Une conclusion argumentée répond à la question de l'utilisation du modèle pour une décision automatique dans la vraie vie.
- Le notebook s'exécute intégralement depuis un kernel neuf, avec les sorties et graphiques demandés visibles.

<br>

#### Exemple de sortie

Exemple fictif dans la continuité des tâches 6 et 7, avec un autre jeu de données :

> Les archives fictives recensent 200 profils, dont 160 non-survivants et 40 survivants.  
> La baseline atteint 80 % d'accuracy en prédisant toujours la classe majoritaire.  
> La régression logistique atteint 84 % d'accuracy, contre 76 % pour l'arbre.  
> Nous retenons la régression logistique, qui obtient la meilleure accuracy sur le jeu test.  
> Son rappel de 50 % signifie qu'elle retrouve 5 des 10 survivants du test.  
> Elle produit aussi 3 faux positifs : ces profils sont prédits survivants alors qu'ils ne le sont pas.  
> Le jeu test est limité à 50 observations et les archives sont fictives ; ces résultats ne garantissent pas une survie réelle.  
> Nous n'utiliserions pas cette IA pour décider automatiquement du sort d'une personne, car ses erreurs et ses limites sont trop importantes.

*Les chiffres et les constats sont fictifs. Cet exemple illustre uniquement la forme du rapport. Vos chiffres, votre interprétation et votre conclusion doivent s'appuyer sur vos propres résultats aux tâches 1, 6 et 7.*

<br>

#### Vérification locale

<details>
<summary>**▶️ Afficher la grille de vérification**</summary>

Cette tâche comporte une **vérification humaine**, pas un test automatique de rédaction.

Avant de rendre votre notebook, vérifiez les points suivants :

- [ ] Le titre `## Rapport du Bunker` est présent, suivi de 8 à 12 lignes de synthèse.
- [ ] La composition des classes correspond à l'audit de la tâche 1.
- [ ] Les trois accuracies et le choix du modèle correspondent aux résultats des tâches 6 et 7.
- [ ] Le rappel de la classe 1 et les faux positifs sont correctement expliqués à partir de vos résultats.
- [ ] Au moins une limite de l'expérience est expliquée, et le caractère fictif des données est rappelé.
- [ ] La conclusion répond à la question de la décision automatique et la justifie sans promettre une survie réelle.
- [ ] Après **Restart & Run All**, toutes les cellules s'exécutent dans l'ordre, sans erreur, et les résultats et graphiques demandés sont visibles.

Le staff contrôlera la cohérence entre les données, les prédictions, les métriques, la matrice de confusion et le rapport. Une vérification technique `[OK]` ne suffit pas à valider la qualité des conclusions.

</details>

<br>

**Repo:**

- GitHub repository: `holbertonschool-data-prediction-bootcamp`
- Directory: `03-zombie-ml`
- File: `notebooks/03_machine_learning.ipynb`

---
