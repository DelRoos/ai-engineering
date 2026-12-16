# Indices — Fonctions pures et portée pour gérer un stock

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pour ne pas modifier le dictionnaire `stock` passé en paramètre, commence par en créer une copie locale avec `updated = dict(stock)` (ou `stock.copy()`).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `apply_restock`, fais `updated = dict(stock)` puis `updated[product] = updated.get(product, 0) + quantity`.
2. Dans `filter_low_stock`, utilise une compréhension de dictionnaire : `{product: qty for product, qty in stock.items() if qty < threshold}`.
3. Dans `simulate_sales`, copie `stock`, puis pour chaque `(product, requested)` calcule `available = updated.get(product, 0)` et `sold = min(available, requested)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
copie = dict(stock)
cumul = 0
for article, demande in sales:
    dispo = copie.get(article, 0)
    vendu = min(dispo, demande)
    # Mettre à jour copie[article] si présent, puis ajouter vendu à cumul
```

</details>

<details>
<summary>Le dictionnaire d'origine est modifié ou un produit absent est ajouté ?</summary>

- Si tu écris `updated = stock`, `updated` et `stock` pointent vers le **même** dictionnaire en mémoire : utilise `dict(stock)`.
- Dans `simulate_sales`, ne mets à jour `updated[product]` que si `product in updated`, pour ne pas ajouter un produit absent avec la valeur `0`.

</details>
