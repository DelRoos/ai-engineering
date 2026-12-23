# Indices — Alias et fichier ~/.bashrc

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `parse_alias_definition`, après avoir vérifié `"alias "` et découpé sur le premier `"="` avec `body.split("=", 1)`, vérifie `name.endswith(" ") or raw_value.startswith(" ")` pour attraper les espaces interdits autour de `=`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `expand_alias_command`, utilise `stripped.split(maxsplit=1)` pour séparer le premier mot (`parts[0]`) du reste de la ligne (`parts[1]` s'il existe).

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `upsert_bashrc_alias`, lis les lignes avec `bashrc_path.read_text(encoding="utf-8").splitlines()` si le fichier existe. Parcours les lignes : si `line.lstrip().startswith(f"alias {name}=")`, remplace-la ; sinon garde-la. Si aucune ligne n'a été remplacée, ajoute `new_line` à la fin, puis écris `"\n".join(result_lines) + "\n"`.

</details>

<details>
<summary>Attention à l'échappement avec \ en Python !</summary>

En Python, `"\\ls"` représente la chaîne de 3 caractères `\`, `l`, `s` (un seul antislash suivi de `ls`). Utilise `first.startswith("\\")` pour détecter le contournement d'alias.

</details>
