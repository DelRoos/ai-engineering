# Indices — Lire et filtrer des fichiers avec cat et grep

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Utilise `re.compile(pattern, re.IGNORECASE if ignore_case else 0)` pour compiler ton motif une seule fois.
2. `enumerate(lines, start=1)` te donne le numéro de ligne à partir de `1`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `grep_lines`, calcule d'abord `found = compiled.search(line) is not None`, puis `keep = (not found) if invert else found`. Si `keep` est vrai, ajoute la ligne (avec ou sans `f"{idx}:"`). Vérifie `count_only` à la fin pour renvoyer `len(matched)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `grep_directory`, trie les fichiers avec `sorted(p for p in root.rglob("*") if p.is_file())`, lis les lignes avec `path.read_text(encoding="utf-8").splitlines()`, appelle `grep_lines(..., line_numbers=True)` et préfixe chaque résultat avec `path.relative_to(root).as_posix() + ":"`.

</details>

<details>
<summary>Attention au format des deux-points !</summary>

- `number_lines` (`cat -n`) utilise `f"{idx}: {line}"` (avec un espace après `:`).
- `grep_lines(..., line_numbers=True)` (`grep -n`) utilise `f"{idx}:{line}"` (sans espace après `:`).

</details>
