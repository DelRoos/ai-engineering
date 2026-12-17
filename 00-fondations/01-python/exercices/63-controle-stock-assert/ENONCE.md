---
id: "0.1-ex63"
titre: "Contrôle de stock et invariants avec assert"
module: "0.1"
objectifs: [O5]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Contrôle de stock et invariants avec assert

**Objectif évalué** : O5 (distinguer la validation des entrées avec `raise` de la vérification d'invariants internes avec `assert`).

## Contexte

À Lomé et Dakar, l'application de gestion de stock de Fatou doit rester fiable : les saisies douteuses d'un utilisateur doivent lever des exceptions claires (`ValueError`, `KeyError`), tandis que les invariants internes du programme sont vérifiés avec `assert`.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `compute_discount_price(unit_price, discount_percent)`

- Lève `ValueError` si `unit_price < 0` ou si `discount_percent` n'est pas entre `0` et `100` inclus.
- Calcule le prix remisé entier avec `(unit_price * (100 - discount_percent)) // 100`.
- Vérifie avec `assert` que `0 <= final_price <= unit_price`.
- Renvoie `final_price`.

### 2. `merge_stock_batches(batches)`

- Vérifie avec `assert isinstance(batches, list)` que `batches` est bien une liste.
- Pour chaque `(product, quantity)` : nettoie `product` avec `.strip()`. Lève `ValueError` si le nom nettoyé est vide ou si `quantity < 0`.
- Cumule les quantités par produit, vérifie avec `assert` que toutes les valeurs finales sont `>= 0`, puis renvoie le dictionnaire.

### 3. `transfer_stock(stock, product, quantity)`

- Lève `KeyError` si `product` n'est pas dans `stock`.
- Lève `ValueError` si `quantity <= 0` ou si `quantity > stock[product]`.
- Crée une **copie** de `stock` (sans modifier le dictionnaire d'origine), retire `quantity`, vérifie avec `assert` que le stock restant est `>= 0`, et renvoie la copie.

## Exemples

```python
>>> compute_discount_price(1000, 20)
800
>>> merge_stock_batches([("Beignets", 10), ("Beignets", 5)])
{'Beignets': 15}
>>> transfer_stock({"Beignets": 20}, "Beignets", 5)
{'Beignets': 15}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/63-controle-stock-assert
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
