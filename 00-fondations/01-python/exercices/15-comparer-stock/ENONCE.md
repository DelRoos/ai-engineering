---
id: "0.1-ex15"
titre: "Comparer le stock et décider"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Comparer le stock et décider

**Objectif évalué** : O2 — utiliser les booléens, les comparaisons, l'indentation et les blocs `if`, `elif`, `else`.

## Contexte

Chaque matin au marché de Sandaga, Fatou vérifie ses plateaux de beignets avant l'arrivée des premiers clients. Elle veut savoir rapidement si son stock suffit pour la matinée et dans quelle catégorie il se situe.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `is_stock_sufficient`

```python
def is_stock_sufficient(quantity: int, minimum: int = 20) -> bool:
```

- Renvoie `True` si `quantity` est supérieur ou égal à `minimum`, et `False` sinon.

### 2. `classify_stock`

```python
def classify_stock(quantity: int) -> str:
```

- Si `quantity <= 0`, renvoie `"rupture"`.
- Sinon, si `quantity < 20`, renvoie `"faible"`.
- Sinon, si `quantity < 50`, renvoie `"normal"`.
- Sinon (`quantity >= 50`), renvoie `"abondant"`.

## Exemples

```python
>>> is_stock_sufficient(25)
True
>>> is_stock_sufficient(15, 20)
False
>>> classify_stock(0)
'rupture'
>>> classify_stock(12)
'faible'
>>> classify_stock(30)
'normal'
>>> classify_stock(75)
'abondant'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/15-comparer-stock
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
