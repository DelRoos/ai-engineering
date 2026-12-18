---
id: "0.1-ex34"
titre: "Clients et stocks avec des ensembles"
module: "0.1"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Clients et stocks avec des ensembles

**Objectif évalué** : O3 — supprimer les doublons avec `set` et combiner des ensembles (intersection, différence, union).

## Contexte

Fatou note les prénoms de ses clients du lundi et du mardi au marché de Sandaga, ainsi que les produits disponibles sur son étal et sur celui de sa sœur au marché de Tilène. Avec les **ensembles** (`set`), Ibrahima veut éliminer les doublons, repérer les clients fidèles, identifier les nouveaux venus du mardi et dresser la liste complète et triée des produits disponibles.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `unique_items`

```python
def unique_items(items: list[str]) -> set[str]:
```

- Nettoie chaque chaîne de `items` avec `.strip()`.
- Ignore les chaînes vides et renvoie un ensemble (`set`) des éléments uniques.

### 2. `loyal_and_new_clients`

```python
def loyal_and_new_clients(day1: list[str], day2: list[str]) -> tuple[set[str], set[str]]:
```

- Convertit `day1` et `day2` en ensembles.
- Renvoie un tuple `(fideles, nouveaux_jour_2)` :
  - `fideles` : les clients présents à la fois dans `day1` et dans `day2` (intersection `&`) ;
  - `nouveaux_jour_2` : les clients présents dans `day2` mais absents de `day1` (différence `-`).

### 3. `combined_catalog`

```python
def combined_catalog(market_a: set[str], market_b: set[str]) -> list[str]:
```

- Calcule l'union des deux ensembles (`|`) et renvoie une **liste triée** par ordre alphabétique (`sorted(...)`).

## Exemples

```python
>>> unique_items(["Beignet", "  Beignet ", "", "Bissap"])
{'Beignet', 'Bissap'}
>>> loyal_and_new_clients(["Awa", "Moussa"], ["Moussa", "Oumar"])
({'Moussa'}, {'Oumar'})
>>> combined_catalog({"Beignet", "Bissap"}, {"Bissap", "Ataya"})
['Ataya', 'Beignet', 'Bissap']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/34-clients-et-stocks-ensembles
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
