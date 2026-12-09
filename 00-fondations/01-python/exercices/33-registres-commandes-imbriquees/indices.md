# Indices — Registre de commandes avec des données imbriquées

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans une boucle `for order in orders:`, `order` est un dictionnaire. Tu accèdes à ses champs avec `order["product"]`, `order["quantity"]`, etc.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `compute_orders_total`, vérifie `if order["quantity"] < 0 or order["unit_price"] < 0:` avant d'ajouter `order["quantity"] * order["unit_price"]` à ton accumulateur.
2. Dans `aggregate_quantities_by_product`, utilise `totals[product] = totals.get(product, 0) + order["quantity"]` pour cumuler sans `KeyError` au premier passage.
3. Dans `orders_for_client`, ajoute `order.copy()` à une nouvelle liste si `order["client"] == client`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
cumul = {}
for cmd in orders:
    prod = cmd["product"]
    cumul[prod] = cumul.get(prod, 0) + cmd["quantity"]
return cumul
```

</details>

<details>
<summary>Un test échoue sur la modification de l'original ?</summary>

Dans `orders_for_client`, si tu ajoutes directement `order` au lieu de `order.copy()`, modifier un dictionnaire dans le résultat modifie aussi la liste `orders` d'origine.

</details>
