# Indices — Trier et filtrer un catalogue avec lambda

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

La fonction `sorted(liste, key=..., reverse=...)` renvoie toujours une nouvelle liste sans modifier celle d'origine.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `sort_products` : `return sorted(products, key=key_fn, reverse=reverse)`.
2. `filter_products` : utilise une compréhension de liste `[p for p in products if predicate(p)]`.
3. `sort_by_stock_then_price` : pour trier par un critère décroissant puis un critère croissant, la `lambda` peut renvoyer un tuple `(-int(p["stock"]), int(p["price"]))`.
4. `transform_prices` : `[transform(price) for price in prices]`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
# Trier par stock décroissant puis prix croissant :
return sorted(products, key=lambda item: (-int(item["stock"]), int(item["price"])))
```

</details>

<details>
<summary>La liste d'origine est modifiée ou le tri est inversé ?</summary>

- N'utilise pas `products.sort(...)`, car `.sort()` modifie la liste sur place et renvoie `None`. Utilise `sorted(...)`.
- Dans `sort_by_stock_then_price`, vérifie le signe `-` devant `stock` (décroissant) et l'absence de `-` devant `price` (croissant).

</details>
