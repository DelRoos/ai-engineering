# Indices — Compter les ventes avec Counter

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`Counter(liste)` compte directement chaque élément d'une liste. On peut ensuite appeler `.most_common(n)`, additionner deux `Counter` avec `+` ou les soustraire avec `-`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `dict(Counter(articles))` transforme un `Counter` en dictionnaire standard.
2. Dans `top_articles`, vérifie `if n < 0: raise ValueError(...)`, puis renvoie `Counter(articles).most_common(n)`.
3. Pour `merge_daily_sales`, fais `dict(Counter(day1) + Counter(day2))`.
4. Pour `missing_from_delivery`, l'opérateur `-` entre deux `Counter` supprime automatiquement les comptes négatifs ou nuls.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
if n < 0:
    raise ValueError("n doit être positif ou nul.")
return Counter(...).most_common(...)
```

</details>

<details>
<summary>Un surplus apparaît ou n=0 pose problème ?</summary>

- N'utilise pas `Counter.subtract()` si tu ne veux pas garder les nombres négatifs ou nuls : préfère l'opérateur `-` (`Counter(ordered) - Counter(delivered)`).
- Pour `n == 0`, `most_common(0)` renvoie déjà `[]`.

</details>
