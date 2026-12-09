# Indices — Compréhensions imbriquées, dictionnaires et ensembles

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

- Dans une compréhension imbriquée, les clauses `for` s'écrivent dans le même ordre que deux boucles `for` classiques : d'abord la boucle externe (`for basket in baskets`), puis la boucle interne (`for item in basket`).
- Une compréhension de dictionnaire utilise `{cle: valeur for ...}` et une compréhension d'ensemble utilise `{valeur for ...}`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `flatten_and_filter_items` : vérifie `min_length < 1`, puis écris `[item.strip() for basket in baskets for item in basket if len(item.strip()) >= min_length]`.
2. `build_price_index` : vérifie chaque `(name, price)` dans une boucle `for` pour lever `ValueError` si besoin, puis retourne `{name.strip(): price for name, price in products}`.
3. `unique_categories` : utilise `item.get("category", "").strip()` dans le `if` pour éviter `KeyError` si la clé `"category"` manque.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
return [
    item.strip()
    for basket in baskets
    for item in basket
    if len(item.strip()) >= ...
]
```

</details>

<details>
<summary>Une erreur sur l'ordre des `for` ou sur `KeyError` ?</summary>

- Si tu écris `for item in basket for basket in baskets`, Python dira que `basket` n'est pas défini. La boucle externe vient toujours en premier.
- Dans `unique_categories`, ne fais pas `item["category"]` sans vérifier d'abord avec `item.get("category", "")` que la clé existe.

</details>
