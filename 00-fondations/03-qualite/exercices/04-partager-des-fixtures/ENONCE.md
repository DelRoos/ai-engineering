---
id: "0.3-ex04"
titre: "Partager un stock entre deux fichiers de tests"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Partager un stock entre deux fichiers de tests

**Objectif évalué** : O1 — écrire des tests avec pytest. Ici, tu écris une fixture partagée et quatre tests qui l'utilisent.

## Contexte

À Cotonou, Nadège tient une pharmacie de quartier. Son cousin Sènan lui a écrit un petit programme de stock. Une vente retire des boîtes, et le total dit combien il en reste.

Sènan veut deux fichiers de tests : un pour les ventes, un pour le total. Les deux partent du même stock du matin. Ce stock change à chaque vente. Si les tests se le partagent mal, une vente testée dans un fichier fausse le total dans l'autre.

La pharmacie et ses chiffres sont inventés.

## Les fichiers

Tout se passe dans le dossier `starter/`.

| Fichier | Ce que tu en fais |
| --- | --- |
| `stock.py` | Le code à tester. Il est juste : lis-le, ne le modifie pas. |
| `conftest.py` | Tu y écris la fixture `pharmacy_stock`. |
| `test_remove.py` | Tu y écris deux tests sur les ventes. |
| `test_total.py` | Tu y écris deux tests sur le total. |

Le stock est un dictionnaire : chaque article a son nombre de boîtes. Voici les deux fonctions de `stock.py`, avec un autre stock que celui de l'exercice :

```python
>>> shelf = {"savon": 4, "gel": 10}
>>> total_boxes(shelf)
14
>>> remove_boxes(shelf, "gel", 6)
>>> shelf
{'savon': 4, 'gel': 4}
```

`remove_boxes` ne renvoie rien : elle modifie le dictionnaire reçu. S'il n'y a pas assez de boîtes, elle lève `ValueError`. On ne te demande pas de tester ce refus.

## Ce que tu dois faire

### 1. Regarde l'état de départ

Ouvre ton terminal Ubuntu, active l'environnement de la formation et va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/04-partager-des-fixtures/starter
code .
python -m pytest
```

pytest affiche `4 failed`, avec quatre fois `NotImplementedError: À toi de jouer` (sortie relevée le 27 décembre 2026). C'est normal : rien n'est encore écrit.

### 2. Écris la fixture dans `conftest.py`

La fonction `pharmacy_stock` existe, mais ce n'est pas encore une fixture. Ajoute ce qui manque, puis remplace la ligne `raise`. Elle doit fournir ce stock, sous forme de dictionnaire :

| Article (la clé) | Boîtes (la valeur) |
| --- | --- |
| `"aspirine"` | 30 |
| `"vitamine C"` | 18 |
| `"pansements"` | 7 |

Chaque test doit recevoir un stock **neuf**, même si un autre test vient de tout vendre.

### 3. Écris les quatre tests

Garde le nom des fonctions. Leurs parenthèses sont vides : à toi de demander la fixture. Remplace chaque ligne `raise` par ton test.

| Fichier | Test | Ce qu'il vérifie |
| --- | --- | --- |
| `test_remove.py` | `test_remove_some_boxes` | Après la vente de plusieurs boîtes d'un article, cet article a le bon nombre de boîtes. |
| `test_remove.py` | `test_remove_last_boxes` | On peut vendre toutes les boîtes d'un article. Il en reste zéro. |
| `test_total.py` | `test_total_in_the_morning` | Avant toute vente, le total compte tous les articles. |
| `test_total.py` | `test_total_after_a_sale` | Après une vente, le total baisse du nombre de boîtes vendues, et pas plus. |

Tu choisis les articles et les quantités. Calcule chaque résultat attendu à la main, puis écris ce nombre dans l'`assert`. Ne recopie pas le stock dans les fichiers de tests.

Relance `python -m pytest` après chaque test écrit. À la fin, tu dois lire `4 passed`.

### 4. Vérifie que tes tests sont indépendants

Par défaut, pytest lance `test_remove.py` en premier. Demande l'ordre contraire, puis un test tout seul :

```bash
python -m pytest test_total.py test_remove.py
python -m pytest test_total.py::test_total_in_the_morning
```

Tu dois lire `4 passed`, puis `1 passed`. Un test passe seul et échoue avec les autres ? Relis ta fixture : le stock n'est pas neuf à chaque fois.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance la vérification :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/04-partager-des-fixtures
```

La vérification lance tes tests plusieurs fois : attends quelques secondes. Elle regarde quatre choses :

- tes tests réussissent sur le code juste, dans l'ordre inverse et un par un ;
- la fixture donne un stock neuf à chaque test ;
- chaque test utilise bien la fixture de `conftest.py` ;
- au moins un test échoue quand on remplace `stock.py` par une version fausse.

Si un message dit que `stock.py` a été modifié, remets-le comme au départ. Dans le dossier `starter/`, lance `git restore stock.py`. Cette commande efface tes changements dans ce fichier seulement. Tes tests ne bougent pas.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
