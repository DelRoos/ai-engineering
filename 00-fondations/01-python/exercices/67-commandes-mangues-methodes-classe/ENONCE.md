---
id: "0.1-ex67"
titre: "Commandes de mangues avec @classmethod et @staticmethod"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Commandes de mangues avec `@classmethod` et `@staticmethod`

**Objectif évalué** : O6 (écrire des constructeurs alternatifs avec `@classmethod` et `cls`, des utilitaires avec `@staticmethod` et utiliser les variables de classe).

## Contexte

À Bamako, Mariam gère les commandes de mangues de sa coopérative. Elle reçoit des commandes sous forme de lignes CSV ou de dictionnaires, et propose une livraison standard (`1 000 FCFA`) ou express vers Ségou et Sikasso (`2 500 FCFA`). Tu vas structurer `MangoOrder` et sa sous-classe `ExpressMangoOrder`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète la classe `MangoOrder` (`ExpressMangoOrder` hérite déjà de `MangoOrder` avec `delivery_fee = 2500`) :

### 1. Méthodes statiques (`@staticmethod`)

- `is_valid_quantity(quantity)` : renvoie `True` uniquement si `quantity` est un entier (`type(quantity) is int`, donc pas un booléen ni un flottant) strictement positif (`> 0`), sinon `False`.
- `format_fcfa(amount)` : renvoie le montant formaté avec une espace pour les milliers suivi de `" FCFA"` (ex. `"13 500 FCFA"`).

### 2. Constructeur `__init__(self, product, quantity, unit_price)`

- Nettoie `product` avec `.strip()` ; lève `ValueError` si le nom est vide.
- Lève `ValueError` si `not self.is_valid_quantity(quantity)`.
- Lève `ValueError` si `unit_price <= 0`.

### 3. Constructeurs alternatifs (`@classmethod`)

- `from_csv_line(cls, line)` : nettoie la ligne avec `.strip()`, découpe sur `","`. Si le nombre de champs est différent de `3`, lève `ValueError`. Convertit quantité et prix en `int` et renvoie `cls(product, int(raw_qty), int(raw_price))`.
- `from_dict(cls, data)` : renvoie `cls(data["product"], data["quantity"], data["unit_price"])`.

### 4. Méthode d'instance `total_with_delivery(self)`

- Renvoie `self.quantity * self.unit_price + self.delivery_fee`.

## Exemples

```python
>>> order = MangoOrder.from_csv_line("mangues séchées,4,2500")
>>> order.total_with_delivery()
11000
>>> MangoOrder.format_fcfa(11000)
'11 000 FCFA'
>>> express = ExpressMangoOrder.from_dict({"product": "mangues", "quantity": 4, "unit_price": 2500})
>>> express.total_with_delivery()
12500
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/67-commandes-mangues-methodes-classe
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
