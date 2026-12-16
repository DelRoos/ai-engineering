---
id: "0.1-ex49"
titre: "Compter et valider des appels avec des décorateurs"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Compter et valider des appels avec des décorateurs

**Objectif évalué** : O4 (comprendre et écrire des décorateurs `@` avec `functools.wraps`).

## Contexte

À Yaoundé, Paul développe un module de transfert mobile money. Il souhaite compter combien de fois une fonction est appelée et vérifier que les montants sont strictement positifs, sans dupliquer ces vérifications dans chaque fonction.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux décorateurs et la fonction décorée :

### 1. `count_calls`

```python
def count_calls(func: Callable[..., object]) -> Callable[..., object]:
```

- Enveloppe `func` avec `@functools.wraps(func)`.
- Initialise `wrapper.calls = 0` avant de renvoyer `wrapper`.
- À chaque appel de `wrapper(*args, **kwargs)`, incrémente `wrapper.calls` de `1`, puis renvoie `func(*args, **kwargs)`.

### 2. `ensure_positive_amount`

```python
def ensure_positive_amount(func: Callable[..., float]) -> Callable[..., float]:
```

- Enveloppe `func` avec `@functools.wraps(func)`.
- Vérifie qu'au moins un argument positionnel est fourni (`args`) et que `args[0] > 0` (et numérique) ; sinon, lève `ValueError`.
- Sinon, renvoie `func(*args, **kwargs)`.

### 3. `apply_transfer_fee`

```python
def apply_transfer_fee(amount: float, rate: float = 0.02) -> float:
```

- Décore `apply_transfer_fee` avec `@count_calls` (au-dessus) puis `@ensure_positive_amount` (juste au-dessus de `def`).
- Renvoie `round(amount * (1 + rate), 2)`.

## Exemples

```python
>>> apply_transfer_fee(10000.0)
10200.0
>>> apply_transfer_fee.calls
1
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/49-decorateur-journal-appels
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
