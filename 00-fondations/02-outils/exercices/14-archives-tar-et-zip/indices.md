# Indices — Archives tar.gz, zip et extraction sécurisée

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise les modules standard de Python : `zipfile.ZipFile(archive_path, "r")` (méthode `.namelist()`) pour `.zip`, et `tarfile.open(archive_path, "r:gz")` (méthode `.getmembers()`, puis `m.name`) pour `.tar.gz`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `has_unsafe_paths`, normalise chaque chemin avec `normalized = member.replace("\\", "/")`. Vérifie ensuite `normalized.startswith("/")`, `len(normalized) >= 2 and normalized[1] == ":"`, et `".." in normalized.split("/")`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `safe_extract_archive`, appelle `members = list_archive_members(archive_path)` puis `unsafe = has_unsafe_paths(members)`. Si `unsafe` est non vide, lève `ValueError` immédiatement, avant même de créer `target_dir` ou d'ouvrir l'archive en extraction.

</details>

<details>
<summary>Attention au paramètre filter de tarfile.extractall !</summary>

Depuis Python 3.12, `tarfile.extractall(target_dir)` émet un avertissement si `filter` n'est pas précisé. Passe `filter="data"` pour une extraction propre et sans avertissement.

</details>
