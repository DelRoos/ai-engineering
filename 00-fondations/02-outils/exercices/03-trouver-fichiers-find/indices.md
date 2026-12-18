# Indices — Retrouver des fichiers avec find

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `find_files`, calcule `rel = path.relative_to(root)` pour obtenir à la fois la profondeur (`len(rel.parts)`) et le chemin POSIX (`rel.as_posix()`).
2. Un KiB vaut `1024` octets, et `-size +Nk` signifie strictement supérieur (`>`).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `find_files`, enchaîne les filtres avec `continue` si un critère n'est pas rempli :
- si `maxdepth is not None` et `len(rel.parts) > maxdepth` : passe ;
- si `ignore_case` est `True`, compare `path.name.lower()` et `name_pattern.lower()` avec `fnmatch.fnmatchcase`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `format_find_command`, construis une liste `parts = ["find", start_dir]`, ajoute chaque option dans l'ordre (`-maxdepth`, `-type`, `-name`/`-iname`, `-exec`), puis termine par `" ".join(parts)`.

</details>

<details>
<summary>Un problème avec les antislashs dans `\;` ?</summary>

En Python, utilise une chaîne brute `r"\;"` (ou `"\\;"`) pour obtenir exactement les deux caractères `\` et `;` dans la commande finale.

</details>
