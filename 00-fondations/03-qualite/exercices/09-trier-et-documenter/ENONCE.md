---
id: "0.3-ex09"
titre: "Trier et documenter"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Trier et documenter

**Objectif évalué** : O1 — écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs. Ici, les tests existent déjà : tu les ranges, tu les marques, et tu écris un exemple vérifié.

## Contexte

À Bobo-Dioulasso, au Burkina Faso, une radio de quartier prépare ses programmes. Issouf a écrit `duration.py`, qui lit et écrit la durée des émissions. Il a aussi écrit quatre tests. Puis il est parti en formation.

Alizèta reprend le projet. Elle trouve un exemple faux dans une docstring, un test plus long que les autres et un test rouge depuis des semaines. Tu vas l'aider à remettre de l'ordre.

**Tu ne changes pas le code des deux fonctions, ni le contenu des quatre tests.** Tu modifies les docstrings, tu ajoutes des marqueurs et tu ranges les fichiers.

## La règle de la radio

Cette règle est inventée pour l'exercice.

- Une durée s'écrit `minutes:secondes`. Les secondes ont toujours deux chiffres : 3 minutes et 8 secondes s'écrivent `3:08`.
- Une longue émission peut dépasser 59 minutes : `75:00` est correct.
- Certains animateurs écrivent aussi les heures : `1:15:00`. Le programme devrait accepter cette forme, mais il la refuse. **C'est un bug connu.** Issouf le réparera à son retour, pas toi.

| Fonction | Reçoit | Renvoie |
| --- | --- | --- |
| `parse_duration(text)` | un texte, comme `"3:08"` | le nombre de secondes : `188` |
| `format_duration(seconds)` | un nombre de secondes, comme `188` | le texte `'3:08'` |

## Ce que tu dois faire

Tu travailles dans `starter/`. À la fin, ce dossier doit ressembler à ceci :

```text
starter/
├── duration.py
├── pytest.toml
└── tests/
    └── test_duration.py
```

Ne confonds pas ce nouveau dossier `tests/` avec celui qui est à côté de `starter/`. L'autre contient le contrôle de l'exercice : n'y touche pas.

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/09-trier-et-documenter/starter
code .
```

Reste dans `starter/` pour toutes les commandes des étapes 1 à 5.

### 1. Répare et complète les exemples

Lance doctest :

```bash
python -m doctest duration.py
```

Un exemple échoue. Qui a tort, l'exemple ou le code ? Décide avec la règle de la radio, puis corrige la docstring de `format_duration`.

La docstring de `parse_duration` n'a aucun exemple. Ajoutes-en un : un appel, et sa réponse sur la ligne du dessous. Choisis une durée absente de cet énoncé et calcule la réponse à la main.

Vérifie avec `python -m doctest -v duration.py`. La sortie doit se terminer par `2 passed.`, puis `Test passed.`

### 2. Range les tests

Crée un dossier `tests` dans `starter/`, puis déplace `test_duration.py` dedans. Relance ensuite tous les tests :

```bash
python -m pytest
```

Tu dois lire `1 failed, 3 passed`, comme avant le déplacement. L'échec est le bug connu : tu t'en occupes à l'étape 4.

### 3. Mets le test long à part

Cherche le test le plus long :

```bash
python -m pytest --durations=5
```

Sur ton PC, il prend peut-être moins d'une seconde. Le geste est le même pour un test de dix minutes.

1. Marque ce test, et seulement lui, avec un marqueur nommé `slow`. Pense à `import pytest` en haut du fichier.
2. Crée `pytest.toml` à côté de `duration.py`, et déclare le marqueur dedans.

N'ajoute pas `testpaths = ["tests"]` cette fois. pytest ne chercherait plus les exemples de `duration.py`, qui est hors de `tests/`.

Vérifie :

```bash
python -m pytest -m "not slow"
```

La dernière ligne doit contenir `1 failed, 2 passed, 1 deselected`, sans avertissement (`warning`).

### 4. Signale le bug connu

Marque le test rouge pour que pytest le lance toujours, mais attende son échec. Ce marqueur doit remplir deux conditions :

- il donne une **raison** de quelques mots, qui dit ce que le programme refuse ;
- le jour où Issouf réparera le bug, le test deviendra **rouge**, pour rappeler d'enlever le marqueur.

Les autres tests ne doivent être ni sautés, ni attendus en échec.

### 5. Regarde l'ensemble

Une seule commande lance maintenant les tests et les exemples :

```bash
python -m pytest --doctest-modules -ra
```

Voici la fin de la sortie attendue (relevé du 27 décembre 2026 ; ta raison et ta durée seront différentes) :

```text
duration.py ..                                                           [ 33%]
tests/test_duration.py ...x                                              [100%]

=========================== short test summary info ============================
XFAIL tests/test_duration.py::test_parse_long_show - …
========================= 5 passed, 1 xfailed in 0.63s =========================
```

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance le contrôle :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/09-trier-et-documenter
```

Il copie ton dossier et lance doctest et pytest dessus. Il fait aussi deux essais que tu ne vois pas :

- il remplace les réponses des fonctions par des réponses fausses : tes deux exemples doivent alors échouer ;
- il répare le bug d'Issouf : le test marqué à l'étape 4 doit alors devenir rouge.

Le message commence par le numéro de l'étape à revoir. Seule exception : si pytest ne peut pas lire ton `pytest.toml`, il le dit d'abord. Corrige, puis relance. Le contrôle ne juge pas si ta raison est bien écrite : relis-la toi-même.

Tu as changé une ligne de code par erreur ? Dans `starter/`, `git restore duration.py` remet ce fichier comme au départ. Attention : cette commande efface aussi tes exemples de l'étape 1.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` de l'exercice qu'après avoir réussi, pour comparer ta façon de faire.
