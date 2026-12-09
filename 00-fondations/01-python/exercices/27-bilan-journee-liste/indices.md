# Indices — Bilan de la journée et copie de prix

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Python fournit directement les fonctions `len()`, `min()`, `max()` et `sum()` pour résumer une liste de nombres. Pour dupliquer une liste avant de la modifier, utilise `.copy()`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `sales_summary`, vérifie `if not amounts:` avant d'appeler `min` et `max` (qui lèvent une erreur sur une liste vide).
2. Dans `apply_promo_copy`, vérifie `if discount < 0:`, puis crée `discounted = prices.copy()`.
3. Parcours les indices de `discounted` avec `range(len(discounted))` et soustrais `discount`, en ramenant à `0` si le résultat est négatif.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
copie = prices.copy()
for i in range(len(copie)):
    copie[i] = max(0, copie[i] - ...)
return copie
```

</details>

<details>
<summary>La liste d'origine est modifiée quand même ?</summary>

Si tu écris `discounted = prices`, les deux variables désignent la **même** liste en mémoire. Utilise `prices.copy()` ou `prices[:]` pour créer une vraie copie indépendante.

</details>
