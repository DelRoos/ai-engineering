---
id: "0.1-ex39"
titre: "Grouper des colis avec defaultdict"
module: "0.1"
objectifs: [O3, O6]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Grouper des colis avec defaultdict

**Objectifs évalués** : O6 (importer `defaultdict` depuis `collections`) et O3 (regrouper, cumuler et dédupliquer sans `KeyError`).

## Contexte

Entre Bamako, Sikasso et Ségou, Moussa prépare les manifestes d'expédition de sa coopérative de transport. Il doit regrouper les colis par ville, additionner les poids par catégorie de marchandise et lister les expéditeurs uniques de chaque destination.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes à l'aide de `defaultdict` (déjà importé depuis `collections`) :

### 1. `group_parcels_by_city`

```python
def group_parcels_by_city(parcels: list[tuple[str, str]]) -> dict[str, list[str]]:
```

- Chaque élément de `parcels` est un tuple `(ville, id_colis)`.
- Renvoie un dictionnaire associant chaque ville à la liste ordonnée de ses identifiants de colis.

### 2. `sum_weights_by_category`

```python
def sum_weights_by_category(items: list[tuple[str, int]]) -> dict[str, int]:
```

- Chaque élément de `items` est un tuple `(categorie, poids)` en kilogrammes.
- Si un poids est strictement négatif (`weight < 0`), lève une `ValueError`.
- Renvoie un dictionnaire associant chaque catégorie au total de ses poids.

### 3. `unique_senders_by_city`

```python
def unique_senders_by_city(records: list[tuple[str, str]]) -> dict[str, set[str]]:
```

- Chaque élément de `records` est un tuple `(ville, expediteur)`.
- Renvoie un dictionnaire associant chaque ville à l'ensemble (`set`) de ses expéditeurs uniques.

## Exemples

```python
>>> group_parcels_by_city([("Bamako", "P1"), ("Ségou", "P2"), ("Bamako", "P3")])
{'Bamako': ['P1', 'P3'], 'Ségou': ['P2']}
>>> sum_weights_by_category([("Mil", 12), ("Mil", 8)])
{'Mil': 20}
>>> unique_senders_by_city([("Bamako", "Awa"), ("Bamako", "Awa")])
{'Bamako': {'Awa'}}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/39-grouper-colis-defaultdict
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
