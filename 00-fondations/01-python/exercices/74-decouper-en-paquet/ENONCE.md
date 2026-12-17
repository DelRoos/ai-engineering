---
id: "0.1-ex74"
titre: "Découper une boutique en paquet Python"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Découper une boutique en paquet Python

**Objectif évalué** : O6 (découper un programme en plusieurs modules et l'organiser en paquet avec `__init__.py`).

## Contexte

À Dakar, au marché de Sandaga, le code de gestion des ventes de Fatou tient jusqu'ici dans un seul fichier devenu trop long. Son neveu Ibrahima souhaite le réorganiser en un **paquet Python** nommé `sandaga_shop`, avec un module pour les modèles, un module pour les calculs de prix et un module pour les bilans journaliers.

## Ce que tu dois faire

Complète les fichiers du paquet `starter/sandaga_shop/` :

### 1. `models.py`

- Classe `Product(name: str, unit_price: int)` :
  - Nettoie `name` avec `.strip()`. Lève `ValueError` si le nom nettoyé est vide.
  - Lève `ValueError` si `unit_price <= 0`.
  - Stocke `self.name` et `self.unit_price`.

### 2. `pricing.py`

- `calculate_line_total(product: Product, quantity: int, discount_percent: float = 0.0) -> int` :
  - Lève `TypeError` si `product` n'est pas une instance de `Product`.
  - Lève `ValueError` si `quantity <= 0` ou si `discount_percent` est en dehors de `[0.0, 50.0]`.
  - Calcule le total après remise et l'arrondit à l'entier le plus proche avec `round()`.
- `format_fcfa(amount: int) -> str` :
  - Lève `ValueError` si `amount < 0`.
  - Renvoie le montant suivi de `" FCFA"` avec un espace comme séparateur de milliers (ex. `"1 500 FCFA"`).

### 3. `reports.py`

- `daily_summary(sales: list[tuple[Product, int]]) -> dict[str, int]` :
  - Lève `ValueError` si `sales` est vide.
  - Réutilise `calculate_line_total` pour chaque couple `(product, quantity)`.
  - Renvoie `{"items_sold": <total_articles>, "total_fcfa": <recette_totale>}`.

### 4. `__init__.py`

Le fichier `starter/sandaga_shop/__init__.py` expose déjà les quatre symboles (`Product`, `calculate_line_total`, `daily_summary`, `format_fcfa`) via `__all__` afin qu'on puisse importer directement depuis `sandaga_shop`.

## Exemples

```python
>>> from sandaga_shop import Product, calculate_line_total, daily_summary, format_fcfa
>>> beignet = Product("Beignet", 100)
>>> calculate_line_total(beignet, 15, discount_percent=10.0)
1350
>>> format_fcfa(1350)
'1 350 FCFA'
>>> daily_summary([(beignet, 15)])
{'items_sold': 15, 'total_fcfa': 1350}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/74-decouper-en-paquet
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
