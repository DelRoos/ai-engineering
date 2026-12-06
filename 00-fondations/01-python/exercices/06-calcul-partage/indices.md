# Indices — Partage des beignets et capacité du plateau

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

En Python, la division classique `/` renvoie un nombre à virgule. Pour compter des boîtes complètes et ce qu'il reste, il existe deux opérateurs dédiés aux entiers : la division entière et le modulo.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `split_into_boxes`, vérifie d'abord que `box_size` est strictement positif (`> 0`), sinon lève `ValueError`.
2. Utilise `//` pour obtenir le nombre de boîtes pleines, et `%` pour obtenir le reste.
3. Renvoie les deux valeurs séparées par une virgule : `return full_boxes, leftover`.
4. Dans `compute_tray_capacity`, utilise l'opérateur puissance `**` pour élever `side_count` à la puissance `2`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
# Vérifier d'abord que box_size est valide, puis :
full_boxes = total_beignets // ...
leftover = total_beignets % ...
```

Et pour le plateau : `side_count ** ...`.

</details>

<details>
<summary>Tu obtiens un nombre à virgule comme <code>3.0</code> au lieu de <code>3</code> ?</summary>

Tu as utilisé `/` au lieu de `//`. L'opérateur `/` fait une division décimale, alors que `//` fait une division entière.

</details>
