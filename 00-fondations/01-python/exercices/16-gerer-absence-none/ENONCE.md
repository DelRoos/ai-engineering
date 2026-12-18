---
id: "0.1-ex16"
titre: "Gérer l'absence de valeur avec None"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Gérer l'absence de valeur avec None

**Objectif évalué** : O2 — distinguer `None` d'une valeur comme `0` avec `is None`, et laisser un bloc vide avec `pass`.

## Contexte

Dans le cahier de Fatou, certaines informations manquent au moment de la saisie : le prix d'un nouveau jus de bissap n'est pas encore fixé (`None`), ou aucune remise n'est prévue pour une commande (`None`). Ibrahima doit gérer ces absences sans planter et sans confondre « rien » (`None`) avec un prix gratuit (`0` FCFA).

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `format_price`

```python
def format_price(amount: int | None) -> str:
```

- Si `amount is None`, renvoie `"Prix non fixé"`.
- Sinon, renvoie `f"{amount} FCFA"` (y compris lorsque `amount` vaut `0`).

### 2. `apply_discount`

```python
def apply_discount(price: int, discount: int | None) -> int:
```

- Si `discount is None`, ne modifie pas `price` (tu peux utiliser `pass` dans la branche `if`).
- Sinon, soustrais `discount` à `price` sans descendre en dessous de `0` (utilise `max(0, price - discount)`).
- Renvoie le prix final.

## Exemples

```python
>>> format_price(None)
'Prix non fixé'
>>> format_price(0)
'0 FCFA'
>>> format_price(500)
'500 FCFA'
>>> apply_discount(1000, None)
1000
>>> apply_discount(1000, 250)
750
>>> apply_discount(400, 600)
0
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/16-gerer-absence-none
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
