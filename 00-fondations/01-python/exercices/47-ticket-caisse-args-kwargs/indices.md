# Indices — Ticket de caisse avec *args, **kwargs et paramètres spéciaux

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans une fonction, `*prices` et `*items` se parcourent comme des tuples, et `**metadata` est déjà un dictionnaire.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. `sum_items` : `prices` est un tuple de nombres, donc `sum(prices)` fonctionne directement.
2. `apply_checkout_options` : les séparateurs `/` et `*` sont déjà dans la signature ; il suffit de calculer `round(subtotal - discount + delivery_fee, 2)`.
3. `format_receipt` : parcours `for _label, price in items:` pour vérifier `price < 0` et additionner `price` dans `total`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
montant_total = 0.0
for _, prix in items:
    if prix < 0:
        raise ValueError("Prix négatif interdit.")
    montant_total += prix
# Renvoie ensuite le dictionnaire avec customer, item_count, total et metadata
```

</details>

<details>
<summary>Tu obtiens TypeError lors de l'appel à apply_checkout_options ?</summary>

- Tout paramètre placé avant `/` doit être passé **sans nom** : `apply_checkout_options(1000.0, ...)`.
- Tout paramètre placé après `*` doit être passé **avec son nom** : `discount=100.0, delivery_fee=500.0`.

</details>
