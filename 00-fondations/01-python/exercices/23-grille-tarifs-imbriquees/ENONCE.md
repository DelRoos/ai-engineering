---
id: "0.1-ex23"
titre: "Grille de tarifs et combinaisons"
module: "0.1"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Grille de tarifs et combinaisons

**Objectif évalué** : O2 — utiliser des boucles imbriquées pour construire un tableau ou explorer des paires de valeurs.

## Contexte

Fatou veut afficher sur son étal une grille des prix selon le nombre de lots et la taille du sachet. Elle souhaite aussi savoir combien de combinaisons exactes de beignets (100 FCFA) et de jus de bissap (250 FCFA) permettent d'atteindre un montant précis.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `format_price_table`

```python
def format_price_table(rows: int, cols: int, unit_price: int = 100) -> str:
```

- Si `rows <= 0` ou `cols <= 0`, renvoie `""`.
- Construis une grille texte de `rows` lignes (`1` à `rows`) et `cols` colonnes (`1` à `cols`).
- À la ligne `i` et à la colonne `j`, la valeur vaut `i * j * unit_price`.
- Sépare les valeurs d'une même ligne par un espace `" "` (sans espace en fin de ligne), et sépare les lignes par `"\n"` (sans saut de ligne final).

### 2. `count_pair_combinations`

```python
def count_pair_combinations(max_beignets: int, max_jus: int, target_total: int) -> int:
```

- Si `max_beignets <= 0` ou `max_jus <= 0`, renvoie `0`.
- Parcourt toutes les paires `(b, j)` avec `1 <= b <= max_beignets` et `1 <= j <= max_jus`.
- Compte combien de paires vérifient `b * 100 + j * 250 == target_total`.

## Exemples

```python
>>> format_price_table(2, 2, 100)
'100 200\n200 400'
>>> count_pair_combinations(5, 3, 700)
1
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/23-grille-tarifs-imbriquees
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
