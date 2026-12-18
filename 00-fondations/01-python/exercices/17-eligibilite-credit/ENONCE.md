---
id: "0.1-ex17"
titre: "Décider l'éligibilité au crédit"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Décider l'éligibilité au crédit

**Objectif évalué** : O2 — combiner des conditions booléennes avec `and`, `or`, `not` et des parenthèses.

## Contexte

Au marché de Sandaga, Fatou accorde parfois un petit crédit jusqu'au lendemain à ses clients habitués, mais elle suit des règles strictes pour ne pas déséquilibrer sa caisse. Pour les grosses commandes, Ibrahima doit aussi savoir quand demander l'accord de Fatou.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `can_buy_on_credit`

```python
def can_buy_on_credit(is_regular: bool, has_unpaid_debt: bool, amount: int) -> bool:
```

Renvoie `True` si toutes ces conditions sont réunies, et `False` sinon :
- le client est un habitué (`is_regular` vaut `True`) ;
- il n'a pas de dette impayée (`not has_unpaid_debt`) ;
- `amount` est strictement supérieur à `0` et inférieur ou égal à `5000`.

### 2. `needs_manager_approval`

```python
def needs_manager_approval(amount: int, is_weekend: bool, is_vip: bool) -> bool:
```

Renvoie `True` si le client n'est pas VIP (`not is_vip`) **et** qu'au moins une de ces deux situations se produit :
- `amount` dépasse strictement `20000` FCFA (`amount > 20000`) ;
- c'est le week-end (`is_weekend` vaut `True`) **et** `amount` est d'au moins `10000` FCFA (`amount >= 10000`).

## Exemples

```python
>>> can_buy_on_credit(True, False, 3000)
True
>>> can_buy_on_credit(True, True, 3000)
False
>>> can_buy_on_credit(True, False, 6000)
False
>>> needs_manager_approval(25000, False, False)
True
>>> needs_manager_approval(12000, True, False)
True
>>> needs_manager_approval(25000, True, True)
False
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/17-eligibilite-credit
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
