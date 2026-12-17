---
id: "0.1-ex60"
titre: "Lecture et saisies sécurisées au marché"
module: "0.1"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Lecture et saisies sécurisées au marché

**Objectif évalué** : O5 (attraper et gérer une ou plusieurs exceptions avec `try` / `except`).

## Contexte

Au marché de Sandaga à Dakar, Ibrahima saisit les ventes de beignets de Fatou à partir de fiches remplies à la main. Certaines lignes contiennent des fautes de frappe (`"cinq"` au lieu de `"5"`), des champs manquants ou une quantité égale à `0`. Ton programme doit éviter le plantage et renvoyer des résultats propres.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_int_or_default(text, default=0)`

- Nettoie les espaces si `text` est une chaîne (`str`), puis convertis en `int`.
- Si la conversion lève `ValueError` ou `TypeError` (par exemple `"cinq"` ou `None`), renvoie `default`.

### 2. `safe_unit_price(total_amount, quantity)`

- Convertis `total_amount` et `quantity` en `float`.
- Calcule `round(total / qty, 2)`.
- Si `ValueError`, `TypeError` ou `ZeroDivisionError` survient, renvoie `None`.

### 3. `sum_valid_amounts(entries, key)`

- Parcours la liste de dictionnaires `entries`.
- Pour chaque dictionnaire, lis `entry[key]` et convertis-le en `int` (en nettoyant les espaces si c'est une chaîne).
- Additionne tous les montants valides en ignorant les entrées qui provoquent `KeyError`, `ValueError` ou `TypeError`.

## Exemples

```python
>>> parse_int_or_default(" 500 ")
500
>>> parse_int_or_default("cinq", default=-1)
-1
>>> safe_unit_price("1000", "4")
250.0
>>> safe_unit_price(1000, 0) is None
True
>>> sum_valid_amounts([{"prix": "500"}, {"prix": "err"}, {"autre": "100"}], "prix")
500
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/60-lecture-saisie-securisee
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
