---
id: "0.1-ex27"
titre: "Bilan de la journée et copie de prix"
module: "0.1"
objectifs: [O3]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Bilan de la journée et copie de prix

**Objectif évalué** : O3 — résumer une liste avec `len`, `min`, `max`, `sum` et copier une liste sans modifier l'originale.

## Contexte

En fin de journée au marché de Sandaga, Fatou veut dresser le bilan de ses ventes (nombre de ventes, plus petite vente, plus grosse vente, recette totale). Elle souhaite aussi simuler une promotion sur sa grille de prix sans écraser les tarifs normaux.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `sales_summary`

```python
def sales_summary(amounts: list[int]) -> list[int]:
```

- Si `amounts` est vide, lève une `ValueError`.
- Renvoie une liste de 4 entiers : `[len(amounts), min(amounts), max(amounts), sum(amounts)]`.

### 2. `apply_promo_copy`

```python
def apply_promo_copy(prices: list[int], discount: int) -> list[int]:
```

- Si `discount < 0`, lève une `ValueError`.
- Crée une copie de `prices` pour ne **pas** modifier la liste d'origine.
- Retire `discount` à chaque prix de la copie, sans jamais descendre en dessous de `0`.
- Renvoie la nouvelle liste.

## Exemples

```python
>>> sales_summary([500, 1500, 1000])
[3, 500, 1500, 3000]
>>> grille = [1000, 600, 300]
>>> apply_promo_copy(grille, 400)
[600, 200, 0]
>>> grille
[1000, 600, 300]
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/27-bilan-journee-liste
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
