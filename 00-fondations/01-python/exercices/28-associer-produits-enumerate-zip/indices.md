# Indices — Numéroter le menu et calculer un panier

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

`enumerate(liste, start=1)` te donne directement `(1, premier_element)`, `(2, deuxieme_element)`, etc. `zip(liste_a, liste_b)` associe les paires d'éléments au même indice.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `format_menu`, crée une liste vide `lines = []`, fais `for index, name in enumerate(products, start=1):` et ajoute `f"{index}. {name}"`.
2. Dans `cart_total`, commence par `if len(quantities) != len(unit_prices): raise ValueError(...)`.
3. Initialise `total = 0`, boucle avec `for qty, price in zip(quantities, unit_prices):`, vérifie `if qty < 0 or price < 0:` puis ajoute `qty * price` à `total`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
somme = 0
for qte, prix in zip(quantities, unit_prices):
    if qte < 0 or prix < 0:
        raise ValueError("...")
    somme += ...
return somme
```

</details>

<details>
<summary>La numérotation commence à 0 au lieu de 1 ?</summary>

Par défaut, `enumerate(products)` démarre à `0`. Passe l'argument nommé `start=1` : `enumerate(products, start=1)`.

</details>
