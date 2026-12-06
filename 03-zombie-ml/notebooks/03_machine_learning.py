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
# # Survie à l’Apocalypse Zombie

# %% [markdown]
# ## 0. Préparation du Bunker

# %%
import sys

import pandas
import sklearn
import matplotlib
import seaborn

print(f"Python : {sys.version.split()[0]}")
print(f"pandas : {pandas.__version__}")
print(f"scikit-learn : {sklearn.__version__}")
print(f"Matplotlib : {matplotlib.__version__}")
print(f"Seaborn : {seaborn.__version__}")

# %% [markdown]
# ## 0.1 Tests
# %%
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

# %% [markdown]
# ## 1. Les archives du bunker - Target et Features

# %%
import pandas as pd

df = pd.read_csv("../data/zombie_survival.csv")

display(df.head(5))
print("Dimensions :", df.shape, sep="")
print("\nTypes :\n", df.dtypes, sep="")
print("\nValeurs manquantes :\n", df.isna().sum(), sep="")
print("\nDistribution de survived :\n", df["survived"].value_counts(), sep="")

y = df["survived"]
X = df.drop(columns="survived")
print("\nColonnes de X :", list(X.columns))
print("\nAperçu de X :"); display(X.head(5))
print("\nAperçu de y :"); display(y.head(5))

# %% [markdown]
# Les étiquettes de `survived` sont des codes binaires : `0` signifie que la personne est morte, `1` qu'elle a survécu. Dans les archives, on compte 709 morts et 291 survivants sur 1000 observations ; `survived` est la réponse historique que le modèle devra prédire.

# %% [markdown]
# ### Audit initial
#
# - **Répartition des classes :** les classes sont déséquilibrées, avec 709 morts (70,9 % en classe 0) contre 291 survivants (29,1 % en classe 1). Un modèle qui prédirait toujours « mort » atteindrait déjà environ 71 % d'accuracy, ce qui sera à garder en tête pour juger les futurs modèles.
# - **Qualité des données :** les colonnes `age`, `speed_kmh`, `rations` et `survived` sont complètes, mais `weapon` compte 141 valeurs manquantes sur 1000 (14,1 %). Ces valeurs ne sont pas nettoyées à cette étape ; leur traitement fait l'objet de la tâche suivante.

# %% [markdown]
# ## 1.1 Tests
# %%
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

# %% [markdown]
# ## 2. Le langage des machines - Valeurs manquantes et One-Hot Encoding

# %%
# Valeurs manquantes de weapon avant traitement
print("Valeurs manquantes dans weapon avant traitement :", X["weapon"].isna().sum())

# Les valeurs manquantes deviennent une catégorie à part entière (X uniquement)
X["weapon"] = X["weapon"].fillna("Unknown")

# One-Hot Encoding de weapon : une colonne weapon_... par catégorie
X = pd.get_dummies(X, columns=["weapon"], prefix="weapon")

print("\nColonnes de X :")
print(list(X.columns))
print("\nAperçu de X :")
display(X.head(5))
print("\nValeurs manquantes après traitement :")
print(X.isna().sum())

# %% [markdown]
# ### Traitement des données
#
# - **Pourquoi `Unknown` doit rester identifiable :** les 141 armes manquantes (14,1 % des observations) forment une catégorie à part, `weapon_Unknown`. Les supprimer ferait disparaître des personnes des archives, et les rattacher à une arme existante inventerait une information qui n'est pas dans les données. En gardant une colonne dédiée, le modèle peut apprendre ce que signifie « arme non renseignée », et nous pouvons ensuite repérer ces cas.
# - **Pourquoi une arme inconnue n'est pas nécessairement une absence d'arme :** une valeur manquante signifie seulement que l'information n'a pas été renseignée. La personne pouvait très bien être armée sans que cela figure dans la fiche. `Unknown` veut donc dire « arme non renseignée », et non « sans arme »

# %% [markdown]
# ## 2.1 Tests
# %%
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

# %% [markdown]
# ## 3. Le grand clivage - Séparer Train et Test

# %%
from sklearn.model_selection import train_test_split

# Séparation 80 % entraînement / 20 % test, stratifiée sur la cible
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Dimensions des quatre objets
print("Dimensions de X_train :", X_train.shape)
print("Dimensions de X_test  :", X_test.shape)
print("Dimensions de y_train :", y_train.shape)
print("Dimensions de y_test  :", y_test.shape)

# Proportion de la classe 1
print(f"\nProportion de la classe 1 dans y_train : {y_train.mean() * 100:.2f} %")
print(f"Proportion de la classe 1 dans y_test  : {y_test.mean() * 100:.2f} %")

# Observations communes entre train et test (index d'origine conservés)
communes = set(X_train.index) & set(X_test.index)
print("\nObservations communes entre train et test :", len(communes))

# %% [markdown]
# ### Séparation des données
#
# - **Pourquoi le jeu test ne doit pas être donné à `.fit()` :** le jeu test sert à mesurer la capacité du modèle à généraliser à des observations qu'il n'a jamais vues. Si le modèle les reçoit pendant l'entraînement, il peut les mémoriser : c'est une fuite de données. Le score obtenu serait alors trop optimiste et ne dirait plus rien de sa performance réelle.
# - **À quoi sert la stratification :** avec `stratify=y`, les jeux d'entraînement et de test conservent la même proportion de survivants (environ 29 %) que le jeu complet. Sans elle, le hasard pourrait mettre trop peu de survivants dans l'un des lots, ce qui fausserait l'apprentissage ou l'évaluation, surtout pour une classe minoritaire.

# %% [markdown]
# ## 3.1 Tests
# %%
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

# %% [markdown]
# ## 4. Première IA - La Régression Logistique

# %%
from sklearn.linear_model import LogisticRegression

# Modèle : max_iter élevé pour laisser l'optimiseur converger
log_model = LogisticRegression(max_iter=1000)

# Apprentissage uniquement sur le jeu d'entraînement
log_model.fit(X_train, y_train)

print("Entraînement de la régression logistique terminé.")
print("Nombre de variables reconnues :", log_model.n_features_in_)
print("Classes apprises :", log_model.classes_.tolist())
print("Itérations utilisées :", log_model.n_iter_[0])

# %% [markdown]
# ### Entraîner ou prédire ?
#
# - **`.fit(X_train, y_train)` (apprendre) :** le modèle ajuste ses paramètres (ici les coefficients et l'intercept) en cherchant le lien entre les variables explicatives et les réponses connues. Il a donc besoin des deux : les features `X_train` **et** les étiquettes `y_train`. Il ne doit jamais recevoir le jeu test.
# - **`.predict(X)` (prédire) :** le modèle, déjà entraîné, applique ce qu'il a appris à de nouvelles observations et renvoie une étiquette (0 ou 1) pour chacune. Il n'a besoin que des features, au même format que celles de l'entraînement : les réponses réelles ne sont pas fournies, elles servent seulement ensuite à comparer.

# %% [markdown]
# ## 4.1 Tests
# %%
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

# %% [markdown]
# ## 5. Deuxième IA - L'Arbre de Décision

# %%
from sklearn.tree import DecisionTreeClassifier

tree_model = DecisionTreeClassifier(random_state=42, max_depth=None)
tree_model.fit(X_train, y_train)

print("Entraînement de l'arbre de décision terminé.")
print("Nombre de variables reconnues :", tree_model.n_features_in_)
print("Profondeur de l'arbre :", tree_model.get_depth())
print("Nombre de feuilles :", tree_model.get_n_leaves())
print("Les deux modèles sont disponibles pour l'évaluation :", log_model, tree_model)

# %% [markdown]
# ### Une comparaison équitable
#
# Pour que la comparaison ait un sens, les deux modèles doivent être évalués sur **le même jeu test**. Si chacun était évalué sur des observations différentes, un écart de score pourrait venir de la difficulté de ces observations (par exemple plus ou moins de survivants, plus ou moins de profils atypiques) et non de la qualité du modèle. Avec un jeu test commun, seule la méthode d'apprentissage change : la différence de score reflète vraiment celle des modèles. Le jeu test reste de plus scellé : aucun des deux modèles ne l'a vu pendant `.fit()`.

# %% [markdown]
# ## 5.1 Tests
# %%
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

# %% [markdown]
# ## 6. Le Verdict - Baseline, Accuracy et Rappel

# %%
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, recall_score

baseline_model = DummyClassifier(strategy="most_frequent")
baseline_model.fit(X_train, y_train)

pred_baseline = baseline_model.predict(X_test)
pred_log = log_model.predict(X_test)
pred_tree = tree_model.predict(X_test)

scores = pd.DataFrame({
    "modele": ["Baseline", "Logistique", "Arbre"],
    "accuracy": [accuracy_score(y_test, p) for p in (pred_baseline, pred_log, pred_tree)],
    "rappel_survivants": [
        recall_score(y_test, p, pos_label=1) for p in (pred_baseline, pred_log, pred_tree)
    ],
})

print("Jeu test :", len(y_test), "observations dont", int(y_test.sum()), "survivants")
print(scores.round(3).to_string(index=False))

# %% [markdown]
# ### Interprétation des scores
#
# - **Quels modèles dépassent la baseline en accuracy ?** La baseline, qui prédit toujours « mort », obtient 71 % d'accuracy (la proportion de morts du jeu test). Seule la régression logistique la dépasse, avec 74 %. L'arbre de décision fait moins bien, avec 66 %.
# - **Lequel retrouve la plus grande proportion de survivants ?** La régression logistique, avec un rappel de 48,3 % (28 survivants retrouvés sur 58), devant l'arbre à 44,8 % (26 sur 58). La baseline n'en retrouve aucun (0 %), alors que son accuracy semble correcte : une accuracy élevée peut cacher un modèle qui ne repère jamais la classe minoritaire.
# - **Quelques points d'écart prouvent-ils la fiabilité ?** Non. L'avantage de la régression logistique sur la baseline est de 3 points, soit environ 6 observations sur 200, et le rappel repose sur seulement 58 survivants. Un autre découpage train/test pourrait donner un classement différent. De plus, aucun modèle ne retrouve même la moitié des survivants, et les données sont fictives : ces scores ne garantissent rien sur de vraies personnes.

# %% [markdown]
# ## 6.1 Tests
# %%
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

# %% [markdown]
# ## 7. Autopsie des erreurs - Matrice de Confusion

# %%
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import accuracy_score, confusion_matrix

# Sélection : meilleure accuracy entre les deux IA (égalité : on garde la régression logistique)
acc_log = accuracy_score(y_test, pred_log)
acc_tree = accuracy_score(y_test, pred_tree)

if acc_tree > acc_log:
    best_name, best_model, best_predictions = "Arbre", tree_model, pred_tree
else:
    best_name, best_model, best_predictions = "Logistique", log_model, pred_log

print("Modèle retenu :", best_name)
print("Accuracy :", round(accuracy_score(y_test, best_predictions), 3))

cm = confusion_matrix(y_test, best_predictions, labels=[0, 1])
print("\nMatrice de confusion :")
print(cm)

etiquettes = ["Mort (0)", "Survivant (1)"]
plt.figure(figsize=(5, 4))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="Blues",
    xticklabels=etiquettes, yticklabels=etiquettes,
)
plt.title(f"Matrice de confusion - {best_name}")
plt.xlabel("Prédit")
plt.ylabel("Réel")
plt.show()

# %% [markdown]
# ### Analyse des erreurs
#
# - **Faux positifs :** il y en a **22** (réel 0, prédit 1). Dans le scénario, ce sont 22 personnes qui sont mortes mais que le modèle a déclarées survivantes : il est trop optimiste à leur sujet, et le bunker aurait pu compter sur des survivants qui n'existent pas.
# - **Faux négatifs :** un faux négatif est une personne réelle survivante (réel 1) que le modèle a prédite morte (prédit 0). Ici il y en a **30** : plus de la moitié des 58 survivants du jeu test sont ratés, ce qui correspond au rappel de 48,3 % vu à la tâche précédente.
# - **Lecture d'ensemble :** les 120 vrais négatifs et les 28 vrais positifs sont les bonnes prédictions (148 sur 200, soit 74 % d'accuracy). Le modèle se trompe surtout en laissant passer des survivants.

# %% [markdown]
# ## 7.1 Tests
# %%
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

# %% [markdown]
# ## Rapport du Bunker
#
# Les archives fictives recensent 1 000 profils, dont 709 non-survivants (70,9 %) et 291 survivants (29,1 %).
# La baseline, qui prédit toujours « mort », atteint 71 % d'accuracy sur le jeu test de 200 profils.
# La régression logistique atteint 74 % d'accuracy, contre 66 % pour l'arbre de décision, qui fait donc moins bien que la baseline.
# Nous retenons la régression logistique, qui obtient la meilleure accuracy sur le jeu test.
# Son rappel de 48,3 % signifie qu'elle retrouve 28 des 58 survivants du test : 30 survivants sont donc prédits morts (faux négatifs).
# Elle produit aussi 22 faux positifs : ces profils sont prédits survivants alors qu'ils sont morts.
# Son avantage de 3 points sur la baseline ne repose que sur environ 6 profils, et une bonne accuracy globale cache une détection des survivants insuffisante.
# Le jeu test ne compte que 200 profils (58 survivants), avec un seul découpage et quatre variables : les résultats pourraient changer avec un autre tirage.
# Surtout, les archives sont fictives : ces scores ne garantissent aucune survie réelle.
# Nous n'utiliserions pas cette IA pour décider automatiquement du sort d'une personne, car elle rate plus de la moitié des survivants et ses données sont fictives.

# %% [markdown]
# ## 8.1 Grille de vérification (humaine)
#
# - [ ] Le titre `## Rapport du Bunker` est présent, suivi de 8 à 12 lignes de synthèse.
# - [ ] La composition des classes correspond à l'audit de la tâche 1.
# - [ ] Les trois accuracies et le choix du modèle correspondent aux résultats des tâches 6 et 7.
# - [ ] Le rappel de la classe 1 et les faux positifs sont correctement expliqués à partir de vos résultats.
# - [ ] Au moins une limite de l'expérience est expliquée, et le caractère fictif des données est rappelé.
# - [ ] La conclusion répond à la question de la décision automatique et la justifie sans promettre une survie réelle.
# - [ ] Après **Restart & Run All**, toutes les cellules s'exécutent dans l'ordre, sans erreur, et les résultats et graphiques demandés sont visibles.
