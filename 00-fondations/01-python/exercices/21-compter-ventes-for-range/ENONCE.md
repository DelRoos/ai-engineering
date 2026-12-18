---
id: "0.1-ex21"
titre: "Compter les ventes avec for et range"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Compter les ventes avec for et range

**Objectif évalué** : O2 — parcourir une séquence ou une suite de nombres avec `for`, `range` et des accumulateurs.

## Contexte

Pour sa tombola du vendredi au marché de Sandaga, Ibrahima additionne les numéros des tickets pairs et vérifie combien de chiffres apparaissent sur chaque ligne du cahier de caisse.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `sum_even_tickets`

```python
def sum_even_tickets(max_ticket: int) -> int:
```

- Additionne tous les entiers pairs de `2` jusqu'à `max_ticket` inclus, à l'aide de `for` et `range`.
- Si `max_ticket < 2`, renvoie `0`.

### 2. `count_digits_in_receipt`

```python
def count_digits_in_receipt(receipt_line: str) -> int:
```

- Parcourt chaque caractère de `receipt_line` avec une boucle `for`.
- Compte combien de caractères sont des chiffres (avec `.isdigit()`) et renvoie ce total.

## Exemples

```python
>>> sum_even_tickets(6)
12
>>> sum_even_tickets(5)
6
>>> sum_even_tickets(1)
0
>>> count_digits_in_receipt("Vente 3 : 1500 FCFA")
5
>>> count_digits_in_receipt("Beignets chauds")
0
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/21-compter-ventes-for-range
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
