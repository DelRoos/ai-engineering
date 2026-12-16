# Indices — Itérateurs et générateurs au marché de Sandaga

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. `take_first_items` : crée d'abord l'itérateur avec `it = iter(iterable)`, puis appelle `next(it)` dans un bloc `try ... except StopIteration`.
2. `stream_valid_sales` : une boucle `for` avec `if amount > min_amount: yield amount`.
3. `sum_discounted_sales` : passe directement `(expr for ... if ...)` à `sum(...)`, sans crochets.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `take_first_items`, tant que `len(result) < count`, essaie d'ajouter `next(it)` à `result`. Si `StopIteration` est levée, sors de la boucle avec `break`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
return sum(
    round(montant * (1 - discount_rate))
    for montant in amounts
    if montant >= 100
)
```

</details>

<details>
<summary>Les tests disent que stream_valid_sales n'est pas un générateur ?</summary>

Assure-toi d'utiliser le mot-clé `yield` dans `stream_valid_sales` au lieu de construire une liste et de faire `return`.

</details>
