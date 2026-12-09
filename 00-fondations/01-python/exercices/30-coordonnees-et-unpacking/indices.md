# Indices — Fiches de livraison avec des tuples et unpacking

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Un tuple s'écrit entre parenthèses : `(a, b, c)`. On peut le déballer d'un seul coup avec `a, b, c = mon_tuple`, y compris directement dans une boucle `for a, b, c in liste:`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `create_lot`, fais `cleaned = product.strip()` et vérifie `if not cleaned:`, `if quantity <= 0:`, `if unit_price < 0:` avant de renvoyer `(cleaned, quantity, unit_price)`.
2. Dans `lot_total`, écris `product, quantity, unit_price = lot` puis renvoie `(product, quantity * unit_price)`.
3. Dans `unpack_summary`, initialise deux accumulateurs à `0`, puis parcours `for _, quantity, unit_price in lots:` en additionnant `quantity` et `quantity * unit_price`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
nom, qte, prix = lot
return (nom, qte * prix)
```

Et pour `unpack_summary` :

```python
qte_totale = 0
recette_totale = 0
for _, qte, prix in lots:
    qte_totale += ...
    recette_totale += ...
return (qte_totale, recette_totale)
```

</details>

<details>
<summary>Une erreur sur les bornes ou le type renvoyé ?</summary>

- `quantity` doit être strictement positif (`<= 0` lève `ValueError`), alors que `unit_price` peut être nul (`< 0` seulement lève `ValueError`).
- Vérifie que tu renvoies bien un **tuple** `(..., ...)` et non une liste `[..., ...]`.

</details>
