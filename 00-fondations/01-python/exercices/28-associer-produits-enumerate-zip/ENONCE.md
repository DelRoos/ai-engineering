---
id: "0.1-ex28"
titre: "Numéroter le menu et calculer un panier"
module: "0.1"
objectifs: [O3]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Numéroter le menu et calculer un panier

**Objectif évalué** : O3 — parcourir une liste avec son indice grâce à `enumerate` et parcourir deux listes en parallèle grâce à `zip`.

## Contexte

Pour afficher la carte du jour à l'étal de Sandaga, Ibrahima doit numéroter chaque produit à partir de `1`. Au moment de l'encaissement, il multiplie chaque quantité commandée par le prix unitaire correspondant.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `format_menu`

```python
def format_menu(products: list[str]) -> list[str]:
```

- Parcoure `products` avec `enumerate(..., start=1)`.
- Renvoie une liste de chaînes au format `f"{index}. {name}"`.

### 2. `cart_total`

```python
def cart_total(quantities: list[int], unit_prices: list[int]) -> int:
```

- Si `len(quantities) != len(unit_prices)`, lève une `ValueError`.
- Parcoure les deux listes ensemble avec `zip(quantities, unit_prices)`.
- Si une quantité ou un prix est strictement négatif (`< 0`), lève une `ValueError`.
- Renvoie la somme des `qty * price`.

## Exemples

```python
>>> format_menu(["Beignet", "Gnamakoudji"])
['1. Beignet', '2. Gnamakoudji']
>>> cart_total([2, 3], [200, 150])
850
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/28-associer-produits-enumerate-zip
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
