# Indices — Calculer des tarifs de livraison

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Une fonction renvoie sa valeur avec `return`. `print(...)` affiche à l'écran mais renvoie `None`, ce qui fait échouer les tests.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `calculate_delivery_fee`, utilise `round(distance_km * rate_per_km)` puis `max(500, ...)` pour garantir le plancher.
2. Dans `is_free_delivery`, l'expression `order_amount >= threshold` vaut déjà `True` ou `False` : tu peux la renvoyer directement.
3. Dans `format_receipt`, utilise une f-string : `f"Client : {client_name} | Total : {amount} FCFA"`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
brut = round(distance * tarif)
return max(500, brut)
```

</details>

<details>
<summary>La fonction renvoie None ou le seuil échoue ?</summary>

- Vérifie que tu as bien écrit `return` et non `print` dans `format_receipt`.
- Pour `is_free_delivery`, pense à utiliser `>=` (supérieur ou égal) et non `>` (strictement supérieur) : si la commande atteint exactement le seuil, la livraison est gratuite.

</details>
