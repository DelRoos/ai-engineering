# Indices — Grille de tarifs et combinaisons

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise une première boucle `for` sur les lignes (ou sur `beignets`), et à l'intérieur une deuxième boucle `for` sur les colonnes (ou sur `jus`). Pour éviter les espaces ou `\n` en trop, ajoute le séparateur **avant** chaque élément à partir du deuxième (`if col > 1:`).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

1. Dans `format_price_table`, teste d'abord `if rows <= 0 or cols <= 0: return ""`.
2. Parcours `for row in range(1, rows + 1):`. Si `row > 1`, ajoute `"\n"`.
3. Dedans, parcours `for col in range(1, cols + 1):`. Si `col > 1`, ajoute `" "`, puis `str(row * col * unit_price)`.
4. Dans `count_pair_combinations`, imbrique `range(1, max_beignets + 1)` et `range(1, max_jus + 1)` et incrémente `count` quand `beignets * 100 + jus * 250 == target_total`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

```python
nb_paires = 0
for b in range(1, max_beignets + 1):
    for j in range(1, max_jus + 1):
        if b * 100 + j * 250 == target_total:
            nb_paires += 1
return nb_paires
```

</details>

<details>
<summary>Tu as un espace en trop à la fin de chaque ligne ou un <code>\n</code> à la fin ?</summary>

Au lieu d'ajouter `" "` après chaque nombre, ajoute `" "` **avant** le nombre seulement lorsque `col > 1`. Fais de même avec `"\n"` lorsque `row > 1`.

</details>
