---
id: "0.1-ex52"
titre: "Itérateurs et générateurs au marché de Sandaga"
module: "0.1"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Itérateurs et générateurs au marché de Sandaga

**Objectif évalué** : O4 (utiliser `iter` et `next`, écrire une fonction génératrice avec `yield` et utiliser une expression génératrice).

## Contexte

Au marché de Sandaga à Dakar, Fatou et son neveu Ibrahima enregistrent des centaines de ventes de beignets par jour. Pour éviter de tout copier en mémoire à chaque calcul, ils veulent traiter les montants au fil de l'eau grâce aux itérateurs et aux générateurs.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `take_first_items(iterable, count)`

- Si `count < 0`, lève une `ValueError`.
- Utilise `iter(iterable)` et `next(...)` pour récupérer au plus `count` éléments et les renvoyer dans une liste.
- Si `iterable` contient moins de `count` éléments, arrête-toi proprement (en gérant `StopIteration`) et renvoie les éléments disponibles.
- Ne convertis pas tout `iterable` en liste : si l'appelant te passe un générateur, seuls les `count` premiers éléments doivent être consommés.

### 2. `stream_valid_sales(amounts, min_amount=0)`

- Écris une **fonction génératrice** (utilisant `yield`) qui parcourt `amounts`.
- Produit uniquement les montants strictement supérieurs à `min_amount` (`amount > min_amount`).

### 3. `sum_discounted_sales(amounts, discount_rate)`

- Si `discount_rate < 0` ou `discount_rate >= 1`, lève une `ValueError`.
- Utilise `sum(...)` avec une **expression génératrice** pour additionner les montants d'au moins 100 FCFA (`amount >= 100`) après remise : `round(amount * (1 - discount_rate))`.

## Exemples

```python
>>> take_first_items([800, 1500, 2200, 900], 2)
[800, 1500]
>>> list(stream_valid_sales([0, -100, 950, 300, 1800], min_amount=400))
[950, 1800]
>>> sum_discounted_sales([2000, -300, 3000], 0.2)
4000
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/52-generateur-ventes-sandaga
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
