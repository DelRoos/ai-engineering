# Indices — Calcul de remise et frais de livraison

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, `*` et `/` passent avant `+` et `-`. Si tu écris `subtotal * 1 - discount_percent / 100`, Python calcule d'abord `subtotal * 1`, puis soustrait `discount_percent / 100` : ce n'est pas du tout une remise !

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Calcule d'abord le sous-total des boîtes (`unit_price * quantity`).
2. Multiplie ce sous-total par le facteur de remise entre parenthèses : `(1 - discount_percent / 100)`.
3. Ajoute ensuite `delivery_fee` au résultat et renvoie la somme.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
gross_total = ... * quantity
discounted = gross_total * (1 - ...)
return discounted + ...
```

</details>

<details>
<summary>Le total est légèrement trop bas quand la remise est non nulle ?</summary>

Vérifie que tu n'as pas appliqué la remise aussi sur `delivery_fee`. Les frais de livraison s'ajoutent **après** la remise, pas dans les parenthèses du sous-total.

</details>
