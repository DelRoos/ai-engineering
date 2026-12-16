---
id: "0.1-ex48"
titre: "Trier et filtrer un catalogue avec lambda"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Trier et filtrer un catalogue avec lambda

**Objectif évalué** : O4 (utiliser des fonctions anonymes `lambda` et passer une fonction en argument).

## Contexte

À Dakar, Moussa gère un catalogue de produits locaux (mil, bissap, mangues, arachides) représentés par des dictionnaires `{"name": str, "price": int, "stock": int}`. Il veut trier, filtrer et ajuster les prix de son catalogue en passant des fonctions en paramètre.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les quatre fonctions suivantes :

### 1. `sort_products`

```python
def sort_products(
    products: list[dict[str, object]],
    key_fn: Callable[[dict[str, object]], object],
    reverse: bool = False,
) -> list[dict[str, object]]:
```

- Renvoie une nouvelle liste triée avec `sorted(products, key=key_fn, reverse=reverse)`, sans modifier `products`.

### 2. `filter_products`

```python
def filter_products(
    products: list[dict[str, object]],
    predicate: Callable[[dict[str, object]], bool],
) -> list[dict[str, object]]:
```

- Renvoie une nouvelle liste contenant uniquement les produits pour lesquels `predicate(product)` renvoie `True`.

### 3. `sort_by_stock_then_price`

```python
def sort_by_stock_then_price(
    products: list[dict[str, object]],
) -> list[dict[str, object]]:
```

- Trie les produits par `stock` **décroissant**, puis par `price` **croissant** en cas d'égalité de stock, à l'aide d'une fonction `lambda`.

### 4. `transform_prices`

```python
def transform_prices(
    prices: list[int],
    transform: Callable[[int], int],
) -> list[int]:
```

- Applique `transform` à chaque élément de `prices` et renvoie la nouvelle liste.

## Exemples

```python
>>> items = [{"name": "Mil", "price": 750, "stock": 10}, {"name": "Riz", "price": 650, "stock": 10}]
>>> [p["name"] for p in sort_by_stock_then_price(items)]
['Riz', 'Mil']
>>> transform_prices([500, 1000], lambda x: x + 100)
[600, 1100]
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/48-trier-produits-lambda
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
