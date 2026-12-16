---
id: "0.1-ex53"
titre: "Protocole d'itération pour les colis à Bobo-Dioulasso"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Protocole d'itération pour les colis à Bobo-Dioulasso

**Objectif évalué** : O4 (implémenter le protocole d'itération avec `__iter__` et `__next__`).

## Contexte

À Bobo-Dioulasso, Salif gère les expéditions de sacs de céréales et de beurre de karité. Il veut créer deux objets Python directement utilisables dans une boucle `for` : un itérateur de numéros de colis (`ParcelIterator`) et un carnet de commandes réutilisable (`OrderBook`).

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux classes suivantes :

### 1. `ParcelIterator(start, end)`

- `__init__(self, start, end)` : mémorise le numéro courant (`start`) et la borne de fin (`end`).
- `__iter__(self)` : renvoie `self` (car `ParcelIterator` est un itérateur).
- `__next__(self)` : si le numéro courant dépasse `end`, lève `StopIteration`. Sinon, renvoie le numéro courant et l'incrémente de `1`. Si `start > end`, le premier appel à `next(...)` doit lever `StopIteration`.

### 2. `OrderBook(orders)`

- `__init__(self, orders)` : conserve une **copie** de la liste `orders` pour ne pas être affecté si l'appelant modifie sa liste ensuite.
- `__iter__(self)` : renvoie un nouvel itérateur (par exemple avec `yield`) qui produit chaque commande nettoyée avec `.strip()`, en ignorant les chaînes vides. Un `OrderBook` doit pouvoir être parcouru **plusieurs fois** avec `for` ou `list(...)`.

## Exemples

```python
>>> list(ParcelIterator(10, 12))
[10, 11, 12]
>>> book = OrderBook(["  Mil ", "", "Riz  "])
>>> list(book)
['Mil', 'Riz']
>>> list(book)
['Mil', 'Riz']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/53-protocole-iteration-colis
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
