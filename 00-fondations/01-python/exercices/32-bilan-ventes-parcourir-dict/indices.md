# Indices — Bilan des ventes en parcourant un dictionnaire

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`for amount in sales.values():` parcourt uniquement les valeurs. `for product, amount in sales.items():` donne à la fois la clé et la valeur à chaque tour de boucle.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `total_revenue`, additionne les valeurs de `sales.values()` (ou utilise `sum(sales.values())`).
2. Dans `best_selling_product`, vérifie `if not sales:` pour lever `ValueError`, puis parcours `sales.items()` en mettant à jour `best_product` et `best_amount` seulement si `amount > best_amount` (strictement).
3. Dans `filter_above_threshold`, crée un dictionnaire vide `filtered = {}`, et pour chaque `product, amount` de `sales.items()`, ajoute `filtered[product] = amount` si `amount >= min_amount`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
resultat = {}
for nom, montant in sales.items():
    if montant >= min_amount:
        resultat[nom] = montant
return resultat
```

</details>

<details>
<summary>Un problème en cas d'égalité ou avec un montant égal au seuil ?</summary>

- Pour garder le premier produit en cas d'égalité dans `best_selling_product`, utilise `>` (strict) et non `>=`.
- À l'inverse, dans `filter_above_threshold`, la borne `min_amount` est **incluse** : utilise `>=`.

</details>
