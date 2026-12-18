---
id: "0.1-ex38"
titre: "Compter les ventes avec Counter"
module: "0.1"
objectifs: [O3, O6]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Compter les ventes avec Counter

**Objectifs évalués** : O6 (importer `Counter` depuis `collections`) et O3 (compter, classer et comparer des effectifs).

## Contexte

Au marché de Dantokpa à Cotonou, Adjoua enregistre chaque article vendu au fil de la journée. Elle souhaite compter rapidement les ventes, repérer les articles les plus demandés, cumuler deux journées et vérifier les articles manquants après une livraison.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les quatre fonctions suivantes à l'aide de `Counter` (déjà importé depuis `collections`) :

### 1. `count_articles`

```python
def count_articles(articles: list[str]) -> dict[str, int]:
```

- Renvoie un dictionnaire associant chaque nom d'article au nombre de fois où il apparaît dans `articles`.

### 2. `top_articles`

```python
def top_articles(articles: list[str], n: int) -> list[tuple[str, int]]:
```

- Si `n < 0`, lève une `ValueError`.
- Renvoie la liste des `n` articles les plus fréquents sous forme de tuples `(article, quantite)`, du plus vendu au moins vendu.

### 3. `merge_daily_sales`

```python
def merge_daily_sales(day1: list[str], day2: list[str]) -> dict[str, int]:
```

- Additionne les ventes de `day1` et `day2` et renvoie le dictionnaire des quantités totales.

### 4. `missing_from_delivery`

```python
def missing_from_delivery(ordered: list[str], delivered: list[str]) -> dict[str, int]:
```

- Calcule les quantités commandées (`ordered`) qui n'ont pas encore été livrées (`delivered`).
- Un article livré en surplus ne doit pas apparaître avec une quantité négative ou nulle.

## Exemples

```python
>>> count_articles(["Pagne", "Savon", "Pagne"])
{'Pagne': 2, 'Savon': 1}
>>> top_articles(["Pagne", "Savon", "Pagne"], 1)
[('Pagne', 2)]
>>> merge_daily_sales(["Pagne"], ["Pagne", "Huile"])
{'Pagne': 2, 'Huile': 1}
>>> missing_from_delivery(["Riz", "Riz", "Sucre"], ["Riz", "Huile"])
{'Riz': 1, 'Sucre': 1}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/38-compter-ventes-counter
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
