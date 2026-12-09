# Indices — Filtrer et transformer avec des compréhensions

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Une compréhension de liste avec filtre s'écrit `[expression for element in liste if condition]`. Pour `discounted_prices`, vérifie d'abord les valeurs invalides avant de construire la nouvelle liste.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `clean_product_names`, filtre avec `if name.strip()` et transforme avec `name.strip().capitalize()`.
2. Dans `discounted_prices`, vérifie `discount_percent` et chaque `price` dans `prices` (avec une boucle `for`), puis retourne `[price * (100 - discount_percent) // 100 for price in prices]`.
3. Dans `affordable_products`, déballe chaque tuple directement dans la compréhension : `[name for name, price in items if price <= max_price]`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
return [nom.strip().capitalize() for nom in raw_names if nom.strip()]
```

</details>

<details>
<summary>Une erreur sur le calcul de réduction ou sur les chaînes blanches ?</summary>

- Une chaîne comme `"   "` n'est pas vide avant `.strip()`, mais elle l'est après : pense à tester `if name.strip()` plutôt que `if name`.
- En Python, `/` renvoie un flottant (`float`), alors que `//` renvoie un entier (`int`) comme attendu pour des prix en FCFA.

</details>
