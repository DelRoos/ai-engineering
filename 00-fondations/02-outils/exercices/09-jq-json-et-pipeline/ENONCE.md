---
id: "0.2-ex09"
titre: "Lire du JSON avec jq et enchaîner un pipeline"
module: "0.2"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Lire du JSON avec jq et enchaîner un pipeline

**Objectif évalué** : O2 (extraire et filtrer des données JSON comme `jq`, et enchaîner un pipeline complet combinant filtrage, tri, comptage et agrégation).

## Contexte

La coopérative de Kara exporte ses lots au format JSON (`lots.json`), parfois sur une seule ligne. Koffi et Aïcha veulent extraire les champs utiles, filtrer les lots d'une ville dépassant un poids minimal, trier les codes et compter les produits vendus.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `jq_extract(data, field, index=None, raw_output=False)`

Simule `jq '.[index] | .field'` (si `index` est donné) ou `jq '.[] | .field'` (sinon) :

- Si `index is not None` et que `data` n'est pas une liste, lève `ValueError`.
- Si l'indice est hors limites ou si la clé `field` est absente, la valeur vaut `None` (affichée `"null"`).
- Si `raw_output=True` (`jq -r`) et que la valeur est une chaîne (`str`), renvoie-la sans guillemets ; sinon utilise `json.dumps(val, ensure_ascii=False)`.
- Renvoie une `str` si `index is not None`, sinon une `list[str]`.

### 2. `jq_select(data, key, min_value=None, equals_value=None)`

Simule `jq '.[] | select(...)'` :

- Lève `ValueError` si `min_value` et `equals_value` sont tous les deux `None`.
- Garde les dictionnaires de `data` qui possèdent `key`, avec `val >= min_value` (si `min_value` est fourni, sur un nombre hors booléen) et `val == equals_value` (si `equals_value` est fourni).

### 3. `process_cooperative_pipeline(json_path, ville, min_poids)`

Simule un pipeline complet (`jq` + `sort` + `uniq -c` + somme) sur un fichier `lots.json` :

- Lit et parse `json_path` (lève `TypeError` si la racine n'est pas une liste).
- Filtre les lots où `ville` correspond et `poids_kg >= min_poids`.
- Renvoie un dictionnaire avec :
  - `"total_lots"` : nombre de lots retenus (`int`) ;
  - `"poids_total"` : somme des `"poids_kg"` (`float`) ;
  - `"codes"` : liste triée des `"lot"` ;
  - `"produits"` : dictionnaire `{produit: nombre}` trié par nom de produit.

## Exemples

```python
>>> jq_extract([{"lot": "KAR-01"}], "lot", raw_output=True)
['KAR-01']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/09-jq-json-et-pipeline
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
