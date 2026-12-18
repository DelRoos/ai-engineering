---
id: "0.1-ex41"
titre: "Combiner des itinéraires avec itertools"
module: "0.1"
objectifs: [O3, O6]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Combiner des itinéraires avec itertools

**Objectifs évalués** : O6 (importer des outils depuis `itertools`) et O3 (enchaîner, combiner et découper des itérables).

## Contexte

Pour planifier les livraisons entre Ouagadougou, Bobo-Dioulasso et Koudougou, Idrissa doit fusionner plusieurs tournées, former des binômes de chauffeurs, associer chaque véhicule aux créneaux de la journée et extraire rapidement les premières livraisons à préparer.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les quatre fonctions suivantes à l'aide de `itertools` (`chain`, `combinations`, `islice`, `product` sont déjà importés) :

### 1. `merge_routes`

```python
def merge_routes(routes: list[list[str]]) -> list[str]:
```

- Enchaîne toutes les sous-listes de `routes` en une seule liste de villes dans l'ordre.

### 2. `driver_pairs`

```python
def driver_pairs(drivers: list[str]) -> list[tuple[str, str]]:
```

- Chaque chauffeur a un identifiant unique. Deux homonymes peuvent avoir les identifiants `Abi-1` et `Abi-2`.
- Si le même identifiant apparaît deux fois, le contrôle fourni lève une `ValueError`.
- Renvoie la liste de tous les binômes distincts de 2 chauffeurs (sans répétition et sans tenir compte de l'ordre).

### 3. `schedule_slots`

```python
def schedule_slots(vehicles: list[str], periods: list[str]) -> list[tuple[str, str]]:
```

- Renvoie la liste de toutes les paires `(vehicule, creneau)` obtenues par produit cartésien.

### 4. `first_n_deliveries`

```python
def first_n_deliveries(routes: list[list[str]], n: int) -> list[str]:
```

- Si `n < 0`, lève une `ValueError`.
- Renvoie la liste des `n` premières destinations en parcourant les tournées de `routes` à la suite.

## Exemples

```python
>>> merge_routes([["Ouaga", "Kaya"], ["Bobo"]])
['Ouaga', 'Kaya', 'Bobo']
>>> driver_pairs(["Issa", "Salif", "Mariam"])
[('Issa', 'Salif'), ('Issa', 'Mariam'), ('Salif', 'Mariam')]
>>> schedule_slots(["V1"], ["Matin", "Soir"])
[('V1', 'Matin'), ('V1', 'Soir')]
>>> first_n_deliveries([["Ouaga", "Kaya"], ["Bobo"]], 2)
['Ouaga', 'Kaya']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/41-combiner-itineraires-itertools
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
