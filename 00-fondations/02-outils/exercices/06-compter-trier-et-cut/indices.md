# Indices — Compter, trier et extraire des colonnes

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Pour `wc_stats`, `text.count("\n")` compte les sauts de ligne, `len(text.split())` compte les mots, et `len(text.encode("utf-8"))` donne le nombre d'octets.
2. Pour `cut_fields`, `sorted(set(fields))` garantit l'ordre d'origine sans doublon.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `sort_and_uniq`, écris une petite fonction `_sort_key(line)` qui renvoie `(float(cle), line)` si `numeric=True` et `(cle, line)` sinon. Ensuite, si `count_uniq=True`, parcours `sorted_lines` en comptant les lignes consécutives identiques.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `cut_fields`, vérifie d'abord `if delimiter not in line:`. Si `only_delimited` est faux, ajoute `line` telle quelle ; sinon passe à la ligne suivante avec `continue`. Quand le délimiteur est présent, découpe avec `parts = line.split(delimiter)` et extrais `[parts[col - 1] for col in selected if col - 1 < len(parts)]`.

</details>

<details>
<summary>Attention au piège du tri numérique et des octets UTF-8 !</summary>

- `wc -l` compte les caractères `\n`, pas `len(text.splitlines())` (une chaîne sans `\n` final a 0 saut de ligne pour `wc -l`).
- Sans `float(raw)`, `"120"` serait trié avant `"40"` en comparaison alphabétique.

</details>
