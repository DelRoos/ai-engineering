---
id: "0.1-ex25"
titre: "Gérer les commandes avec des listes et du slicing"
module: "0.1"
objectifs: [O3]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Gérer les commandes avec des listes et du slicing

**Objectif évalué** : O3 — stocker une suite de valeurs dans une liste, lire ses extrémités et extraire des tranches avec le slicing.

## Contexte

Au marché de Sandaga, Fatou note les montants des commandes du matin (en FCFA) dans une liste. Elle veut afficher rapidement le premier et le dernier montant, isoler une tranche de la matinée, ou prélever un lot sur deux pour contrôler la cuisson.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `first_and_last`

```python
def first_and_last(orders: list[int]) -> list[int]:
```

- Si `orders` est vide, lève une `ValueError`.
- Renvoie une nouvelle liste à deux éléments : `[premier_montant, dernier_montant]`.

### 2. `slice_orders`

```python
def slice_orders(orders: list[int], start: int, end: int) -> list[int]:
```

- Si `start < 0` ou `end < 0`, lève une `ValueError`.
- Renvoie la tranche `orders[start:end]`.

### 3. `every_second_from`

```python
def every_second_from(items: list[str], start: int) -> list[str]:
```

- Si `start < 0`, lève une `ValueError`.
- Renvoie un élément sur deux de `items` à partir de l'indice `start`.

## Exemples

```python
>>> first_and_last([1000, 2500, 800])
[1000, 800]
>>> slice_orders([1000, 2500, 800, 1200], 1, 3)
[2500, 800]
>>> every_second_from(["lot1", "lot2", "lot3", "lot4"], 0)
['lot1', 'lot3']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/25-gerer-commandes-listes
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
