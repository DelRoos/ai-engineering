---
id: "0.1-ex68"
titre: "Colis de gare et méthodes spéciales"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Colis de gare et méthodes spéciales

**Objectif évalué** : O6 (personnaliser `__repr__`, `__str__`, `__eq__` avec `NotImplemented`, et `__len__`).

## Contexte

À la gare routière d'Adjamé à Abidjan, Kouassi gère les colis expédiés vers Bouaké, Korhogo ou Yamoussoukro. Il veut que ses objets `Parcel` et `ParcelBatch` s'affichent proprement avec `print()`, se comparent par valeur avec `==`, et répondent à `len()`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux classes `Parcel` et `ParcelBatch` :

### 1. Classe `Parcel(city, fee)`

- `__init__` : nettoie `city` avec `.strip()` (lève `ValueError` si vide), lève `ValueError` si `fee <= 0`.
- `__repr__` : renvoie `"Parcel(<city!r>, <fee!r>)"` (ex. `"Parcel('Bouaké', 2500)"`).
- `__str__` : renvoie `"Colis vers <city> (<fee> FCFA)"`.
- `__eq__(self, other)` : si `not isinstance(other, Parcel)`, renvoie `NotImplemented` ; sinon renvoie `(self.city, self.fee) == (other.city, other.fee)`.

### 2. Classe `ParcelBatch(driver, parcels=None)`

- `__init__` : nettoie `driver` avec `.strip()` (lève `ValueError` si vide) ; initialise `self.parcels` à `[]` si `parcels is None`, sinon à une copie `list(parcels)`.
- `add(self, parcel)` : si `not isinstance(parcel, Parcel)`, lève `TypeError` ; sinon ajoute `parcel` à `self.parcels`.
- `__len__(self)` : renvoie le nombre de colis dans `self.parcels`.
- `total_fees(self)` : renvoie la somme des tarifs (`fee`) des colis du lot.
- `__str__(self)` : renvoie `"Lot de <driver> : <nb> colis (<total> FCFA)"`.

## Exemples

```python
>>> p1 = Parcel("Bouaké", 2500)
>>> str(p1)
'Colis vers Bouaké (2500 FCFA)'
>>> repr(p1)
"Parcel('Bouaké', 2500)"
>>> p1 == Parcel("Bouaké", 2500)
True
>>> lot = ParcelBatch("Kouassi", [p1])
>>> len(lot)
1
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/68-colis-gare-methodes-speciales
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
