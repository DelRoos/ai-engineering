---
id: "0.1-ex36"
titre: "Compréhensions imbriquées, dictionnaires et ensembles"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Compréhensions imbriquées, dictionnaires et ensembles

**Objectif évalué** : O3 — utiliser des compréhensions imbriquées pour aplatir des listes et construire des dictionnaires et ensembles en compréhension.

## Contexte

Au marché de Tilène à Dakar, Ibrahima centralise les paniers de plusieurs clients (une liste de listes d'articles), prépare un index des prix en dictionnaire à partir de couples `(produit, prix)` et recense sans doublon les catégories d'articles disponibles.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `flatten_and_filter_items`

```python
def flatten_and_filter_items(baskets: list[list[str]], min_length: int = 1) -> list[str]:
```

- Si `min_length < 1`, lève une `ValueError`.
- Aplatit la liste de listes `baskets` avec une compréhension imbriquée.
- Nettoie chaque article avec `.strip()` et ne garde que ceux dont la longueur après nettoyage est supérieure ou égale à `min_length`.

### 2. `build_price_index`

```python
def build_price_index(products: list[tuple[str, int]]) -> dict[str, int]:
```

- Si un nom nettoyé (`.strip()`) est vide ou si un prix est strictement négatif, lève une `ValueError`.
- Renvoie un dictionnaire `{nom_nettoye: prix}` construit par compréhension de dictionnaire.

### 3. `unique_categories`

```python
def unique_categories(items: list[dict[str, str]]) -> set[str]:
```

- Chaque élément de `items` est un dictionnaire pouvant contenir la clé `"category"`.
- Renvoie un ensemble (`set`) des catégories nettoyées (`.strip()`) et en minuscules (`.lower()`), en ignorant les articles sans clé `"category"` ou dont la catégorie nettoyée est vide.

## Exemples

```python
>>> flatten_and_filter_items([["  Riz ", "Eau"], ["Attiéké", "  "]], min_length=4)
['Attiéké']
>>> build_price_index([("  Beignet ", 100), ("Bissap", 250)])
{'Beignet': 100, 'Bissap': 250}
>>> unique_categories([{"name": "Bissap", "category": " Boisson "}, {"name": "Ataya", "category": "BOISSON"}])
{'boisson'}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/36-comprehensions-imbriquees-dict-set
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
