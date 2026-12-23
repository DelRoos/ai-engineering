---
id: "0.2-ex06"
titre: "Compter, trier et extraire des colonnes"
module: "0.2"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Compter, trier et extraire des colonnes

**Objectif évalué** : O2 (compter lignes, mots, caractères et octets avec `wc`, trier par colonne et compter les répétitions avec `sort` et `uniq`, extraire des colonnes avec `cut`).

## Contexte

Koffi et Aïcha préparent le suivi hebdomadaire des ventes de la coopérative de karité de Kara. Avant d'importer `ventes.csv` dans leur site, ils veulent mesurer la taille du fichier, trier les lots par poids ou par montant, compter les produits les plus vendus et n'extraire que les colonnes utiles.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `wc_stats(text)`

Simule `wc` sur une chaîne `text` et renvoie le tuple `(lignes, mots, caracteres, octets)` :

- `lignes` : nombre de sauts de ligne `\n` (`wc -l`).
- `mots` : nombre de mots séparés par des espaces blancs (`wc -w`).
- `caracteres` : nombre de caractères (`wc -m`).
- `octets` : taille en octets UTF-8 (`wc -c`).

### 2. `sort_and_uniq(lines, delimiter=None, key_col=None, numeric=False, reverse=False, count_uniq=False)`

Simule `sort` suivi éventuellement de `uniq -c` :

- Si `key_col` est fourni (1-indexé ; lève `ValueError` si `< 1`), extrait la colonne correspondante en découpant selon `delimiter` (ou sur les espaces blancs si `delimiter` est `None`).
- Si `numeric=True`, compare la clé en valeur numérique (`float` ; lève `ValueError` si non convertible).
- Trie avec `reverse=reverse`.
- Si `count_uniq=True`, regroupe les lignes identiques consécutives après tri et renvoie `f"{nombre} {ligne}"`.

### 3. `cut_fields(lines, delimiter="\t", fields=None, only_delimited=False)`

Simule `cut -d <delimiter> -f <fields>` (et `-s` si `only_delimited=True`) :

- Lève `ValueError` si `delimiter` ne fait pas exactement 1 caractère, si `fields` est vide ou `None`, ou si un numéro de champ est `< 1`.
- Comme `cut`, écrit toujours les colonnes demandées dans l'ordre d'origine et sans doublon (`sorted(set(fields))`).
- Si une ligne ne contient pas `delimiter`, l'ignore si `only_delimited=True`, sinon la garde telle quelle.

## Exemples

```python
>>> wc_stats("karité\n")
(1, 1, 7, 8)
>>> cut_fields(["a;b;c", "# note"], delimiter=";", fields=[3, 1], only_delimited=True)
['a;c']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/06-compter-trier-et-cut
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
