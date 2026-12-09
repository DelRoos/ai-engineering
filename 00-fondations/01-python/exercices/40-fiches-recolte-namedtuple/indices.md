# Indices — Fiches de récolte avec namedtuple et comparaison de séquences

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Un `namedtuple` s'instancie comme une fonction (`Harvest(product, kg, price_per_kg)`) et ses champs se lisent par leur nom (`h.kg`). En Python, on ne peut pas comparer directement une `list` et un `tuple` avec `<` : il faut les convertir dans le même type.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `create_harvest`, teste `if not product:` et `if kg < 0 or price_per_kg < 0:` avant de renvoyer `Harvest(product, kg, price_per_kg)`.
2. Dans `total_harvest_value`, utilise `sum(item.kg * item.price_per_kg for item in harvests)`.
3. Dans `compare_batches`, convertis `seq_a = tuple(batch_a)` et `seq_b = tuple(batch_b)`, puis compare avec `<` et `>`.
4. Dans `best_ranked_team`, `max(teams)` compare automatiquement les tuples élément par élément (d'abord `points`, puis `goal_diff`, puis `name`).

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
a = tuple(batch_a)
b = tuple(batch_b)
if a < b:
    return -1
# idem pour > et ==
```

</details>

<details>
<summary>Une TypeError lors de la comparaison entre une liste et un tuple ?</summary>

En Python, `[1, 2] < (1, 3)` lève une `TypeError` car on compare deux types différents (`list` et `tuple`). En convertissant les deux séquences avec `tuple(...)`, la comparaison fonctionne dans tous les cas.

</details>
