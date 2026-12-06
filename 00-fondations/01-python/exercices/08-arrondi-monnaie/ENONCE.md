---
id: "0.1-ex08"
titre: "Écarts de caisse et arrondis"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-06
---

# Écarts de caisse et arrondis

**Objectif évalué** : O1 — comparer des nombres flottants avec `math.isclose()`, utiliser `abs()` et `round()`.

## Contexte

Certains clients de passage à Dakar paient en euros ou par virement avec des centimes. En fin de journée, Ibrahima compare le montant théorique du cahier au montant réel en caisse. Il veut mesurer l'écart sans signe négatif et vérifier si la caisse est juste, sans se faire piéger par les imprécisions des nombres flottants (`0.1 + 0.2`).

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `cash_gap`

```python
def cash_gap(expected_amount: float, actual_amount: float) -> float:
```

- `expected_amount` est le montant attendu.
- `actual_amount` est le montant réellement compté.
- La fonction renvoie l'écart **positif ou nul** entre les deux montants, arrondi à **2 décimales**.

### 2. `is_cash_balanced`

```python
def is_cash_balanced(expected_amount: float, actual_amount: float) -> bool:
```

- La fonction renvoie `True` si `expected_amount` et `actual_amount` sont égaux à la précision des flottants près (via `math.isclose()`), et `False` sinon.

## Exemples

```python
>>> cash_gap(20.0, 18.756)
1.24
>>> cash_gap(15.0, 16.5)
1.5
>>> is_cash_balanced(0.1 + 0.2, 0.3)
True
>>> is_cash_balanced(10.0, 10.5)
False
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/08-arrondi-monnaie
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
