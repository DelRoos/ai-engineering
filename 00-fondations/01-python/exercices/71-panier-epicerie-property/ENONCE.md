---
id: "0.1-ex71"
titre: "Panier d'épicerie et attributs calculés avec property"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Panier d'épicerie et attributs calculés avec `property`

**Objectif évalué** : O6 (protéger des attributs avec `@property` et des setters validants, et exposer des attributs calculés en lecture seule).

## Contexte

Au marché de Sandaga, à Dakar, Fatou modernise sa caisse pour éviter les erreurs de saisie : un prix unitaire nul ou négatif, une quantité négative ou une remise de 100 % doivent être bloqués dès l'affectation, et le sous-total doit se recalculer automatiquement.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète la classe `ProductItem` :

- `__init__(self, name, unit_price, quantity=1, discount_rate=0.0)` :
  - Stocke `self.name = name`.
  - Passe par les propriétés (`self.unit_price = unit_price`, `self.quantity = quantity`, `self.discount_rate = discount_rate`) pour valider dès la création.
- Propriété `unit_price` (getter + `@unit_price.setter`) :
  - Stocke la valeur dans `self._unit_price`.
  - Lève `ValueError` si `value <= 0`.
- Propriété `quantity` (getter + `@quantity.setter`) :
  - Stocke la valeur dans `self._quantity`.
  - Lève `ValueError` si `value < 0`.
- Propriété `discount_rate` (getter + `@discount_rate.setter`) :
  - Stocke la valeur dans `self._discount_rate`.
  - Lève `ValueError` si `value < 0.0` ou `value >= 1.0`.
- Propriété en lecture seule `subtotal` (sans setter) :
  - Renvoie `round(self._unit_price * self._quantity * (1 - self._discount_rate))`.
- Propriété en lecture seule `is_in_stock` (sans setter) :
  - Renvoie `True` si `self._quantity > 0`, sinon `False`.

## Exemples

```python
>>> item = ProductItem("Beignets de mil", 100, quantity=5, discount_rate=0.2)
>>> item.subtotal
400
>>> item.is_in_stock
True
>>> item.quantity = 0
>>> item.is_in_stock
False
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/71-panier-epicerie-property
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
