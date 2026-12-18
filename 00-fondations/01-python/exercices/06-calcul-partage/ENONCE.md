---
id: "0.1-ex06"
titre: "Partage des beignets et capacité du plateau"
module: "0.1"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Partage des beignets et capacité du plateau

**Objectif évalué** : O1 — manipuler des nombres entiers avec `//`, `%` et `**`.

## Contexte

Chaque matin au marché de Sandaga, Fatou prépare ses beignets. Elle les range dans des boîtes de taille fixe pour les clients qui commandent en gros, et dispose le reste à l'unité sur un grand plateau carré. Ibrahima veut automatiser ces deux calculs.

## Ce que tu dois faire

Le cadre `def` fournit les variables. Remplace chaque ligne `raise NotImplementedError(...)` par ton travail, avec la même indentation. Pour transmettre une réponse au test, écris `return` suivi de la valeur, par exemple `return size` pour une taille. Les contrôles des entrées sont fournis. Conserve-les. Tu apprendras à lever une erreur au chapitre 14.

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `split_into_boxes`

```python
def split_into_boxes(total_beignets: int, box_size: int) -> tuple[int, int]:
```

- `total_beignets` est le nombre total de beignets préparés (entier positif ou nul).
- `box_size` est la capacité d'une boîte (entier strictement positif). Si `box_size <= 0`, la fonction doit lever une `ValueError`.
- La fonction renvoie deux entiers : `(full_boxes, leftover)`, soit le nombre de boîtes pleines et le nombre de beignets restants.

### 2. `compute_tray_capacity`

```python
def compute_tray_capacity(side_count: int) -> int:
```

- `side_count` est le nombre de beignets alignés sur un côté du plateau carré (entier positif ou nul).
- La fonction renvoie le nombre total de beignets que le plateau peut contenir (`side_count` au carré).

Pour transmettre deux valeurs ensemble, écris par exemple `return rows, columns` avec tes propres variables.

## Exemples

```python
>>> split_into_boxes(25, 6)
(4, 1)
>>> split_into_boxes(18, 6)
(3, 0)
>>> compute_tray_capacity(4)
16
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/06-calcul-partage
```

Tous les tests doivent passer. Si un test échoue, lis son message : il te dit ce qui était attendu et ce que ta fonction a renvoyé.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
