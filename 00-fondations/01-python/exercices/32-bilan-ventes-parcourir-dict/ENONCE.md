---
id: "0.1-ex32"
titre: "Bilan des ventes en parcourant un dictionnaire"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Bilan des ventes en parcourant un dictionnaire

**Objectif évalué** : O3 — parcourir un dictionnaire avec `.values()` et `.items()` pour agréger, chercher un maximum et filtrer.

## Contexte

À la fermeture de son étal à Sandaga, Fatou dispose d'un dictionnaire `sales` qui associe chaque produit à sa recette du jour en FCFA. Ibrahima doit calculer la recette totale, repérer le produit qui a rapporté le plus, et extraire les produits ayant dépassé un certain seuil de vente.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `total_revenue`

```python
def total_revenue(sales: dict[str, int]) -> int:
```

- Parcourt les montants de `sales` et renvoie la somme totale (ou `0` si `sales` est vide).

### 2. `best_selling_product`

```python
def best_selling_product(sales: dict[str, int]) -> str:
```

- Si `sales` est vide, lève une `ValueError`.
- Parcourt `sales.items()` et renvoie le nom du produit ayant le montant le plus élevé. En cas d'égalité, garde le premier rencontré.

### 3. `filter_above_threshold`

```python
def filter_above_threshold(sales: dict[str, int], min_amount: int) -> dict[str, int]:
```

- Si `min_amount < 0`, lève une `ValueError`.
- Renvoie un **nouveau** dictionnaire ne contenant que les produits dont le montant est supérieur ou égal à `min_amount`, sans modifier `sales`.

## Exemples

```python
>>> sales = {"Beignet": 4500, "Bissap": 3250, "Eau": 800}
>>> total_revenue(sales)
8550
>>> best_selling_product(sales)
'Beignet'
>>> filter_above_threshold(sales, 3000)
{'Beignet': 4500, 'Bissap': 3250}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/32-bilan-ventes-parcourir-dict
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
