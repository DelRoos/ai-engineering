# Indices — Calculer sur des colonnes avec awk, tr, head et tail

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `tr_transform`, `set2[min(idx, len(set2) - 1)]` répète automatiquement le dernier caractère de `set2` si `set1` est plus long.
2. Dans `head_tail`, `lines[-0:]` en Python renvoie toute la liste, pas `[]` ! Traite donc `n == 0` séparément pour `"tail"` et `"head_drop_last"`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `awk_filter_and_sum`, parcours `enumerate(lines, start=1)`. Si `skip_header and nr == 1`, passe à la ligne suivante. Découpe avec `line.split(delimiter) if delimiter else line.split()`, puis compare `float(parts[amount_col - 1]) > min_amount`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `tr_transform`, applique d'abord `delete` ou le remplacement `set1 -> set2` pour obtenir `result`. Ensuite, si `squeeze=True`, parcours `result` caractère par caractère et n'ajoute `ch` que si `not (ch in target and compressed and compressed[-1] == ch)`.

</details>

<details>
<summary>Attention au piège du slice [-0:] en Python !</summary>

En Python, `lines[-0:]` équivaut à `lines[0:]` (toute la liste), et `lines[:-0]` équivaut à `lines[:0]` (liste vide). Vérifie explicitement `if n == 0:` dans `"tail"` et `"head_drop_last"`.

</details>
