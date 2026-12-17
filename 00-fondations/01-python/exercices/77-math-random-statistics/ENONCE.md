---
id: "0.1-ex77"
titre: "Entrepôt de mangues : math, random et statistics"
module: "0.1"
objectifs: [O6]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Entrepôt de mangues : `math`, `random` et `statistics`

**Objectif évalué** : O6 (utiliser les modules `math`, `random` et `statistics` de la bibliothèque standard).

## Contexte

À Abidjan, Koffi gère les expéditions d'une coopérative de mangues. Chaque soir, il calcule le nombre de caisses nécessaires pour les fruits récoltés, tire au sort des caisses à inspecter de façon reproductible, puis résume les montants de ventes de la journée.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `compute_crate_plan(total_kg: float, crate_capacity_kg: float) -> dict[str, int]` :
   - Lève `ValueError` si `total_kg < 0` ou si `crate_capacity_kg <= 0`.
   - Calcule `needed_crates` avec `math.ceil(total_kg / crate_capacity_kg)` et `full_crates` avec `math.floor(total_kg / crate_capacity_kg)`.
   - Renvoie `{"needed_crates": ..., "full_crates": ...}`.
2. `draw_inspection_sample(crates: list[str], sample_size: int, seed: int) -> list[str]` :
   - Lève `ValueError` si `sample_size < 0` ou si `sample_size > len(crates)`.
   - Fixe la graine avec `random.seed(seed)` puis renvoie une nouvelle liste de `sample_size` caisses tirées sans remise avec `random.sample(...)`.
3. `summarize_sales(amounts: list[int | float]) -> dict[str, object]` :
   - Lève `ValueError` si `amounts` est vide.
   - Renvoie un dictionnaire avec :
     - `"mean"` : moyenne arrondie à 2 décimales (`round(statistics.mean(amounts), 2)`),
     - `"median"` : médiane convertie en `float`,
     - `"modes"` : liste des modes via `statistics.multimode(amounts)`,
     - `"stdev"` : écart-type d'échantillon arrondi à 2 décimales si `len(amounts) >= 2`, sinon `None`,
     - `"pstdev"` : écart-type de population arrondi à 2 décimales.
4. `totals_match(computed: float, expected: float, abs_tol: float = 1e-09) -> bool` :
   - Compare `computed` et `expected` avec `math.isclose(computed, expected, abs_tol=abs_tol)`.

## Exemples

```python
>>> compute_crate_plan(53, 10)
{'needed_crates': 6, 'full_crates': 5}
>>> totals_match(0.1 + 0.2, 0.3)
True
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/77-math-random-statistics
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
