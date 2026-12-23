# Indices — Nettoyer et transformer du texte avec sed

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `re.compile(pattern, flags).sub(replacement, line, count=count)`, `count=1` remplace seulement la première occurrence et `count=0` les remplace toutes.
2. Utilise `enumerate(lines, start=1)` pour numéroter les lignes à partir de `1`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `sed_delete`, commence par valider les arguments (`pattern is None and line_range is None`, puis `start < 1 or end < start`). Ensuite, pour chaque `(idx, line)`, vérifie si le motif matche ou si `start <= idx <= end`. Ne garde la ligne que si aucune des deux conditions n'est vraie.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `sed_in_place_backup`, lis `original = file_path.read_text(encoding="utf-8")`, crée `backup_path = file_path.with_name(file_path.name + backup_ext)` et écris `original` dedans. Transforme `original.splitlines()` avec `sed_substitute(..., global_replace=True)`, puis réécris `file_path` en ajoutant `"\n"` si `original.endswith("\n")`.

</details>

<details>
<summary>Attention au count de re.sub et au retour à la ligne final !</summary>

- Dans `re.sub`, `count=0` signifie « illimité » (comme le flag `g`), alors que `count=1` s'arrête à la première occurrence.
- `file_path.with_name(file_path.name + backup_ext)` transforme `page.md` en `page.md.bak` (contrairement à `with_suffix` qui remplacerait `.md` par `.bak`).

</details>
