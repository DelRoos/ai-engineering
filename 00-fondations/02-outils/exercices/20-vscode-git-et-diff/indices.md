# Indices — Git dans VS Code et Source Control

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `parse_source_control_status`, découpe la sortie avec `splitlines()`. Pour chaque ligne non vide, `raw_line[0]` est l'état dans l'index (`Staged Changes`), `raw_line[1]` est l'état dans le dossier de travail (`Changes`), `raw_line[2]` doit être une espace, et `raw_line[3:].strip()` est le chemin du fichier.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Attention à `?? chemin` : les deux caractères sont `?`, mais le fichier doit apparaître **uniquement** dans `changes` avec le badge `"U"` (pas dans `staged_changes`). Pour `MM chemin`, les deux colonnes valent `"M"`, donc le fichier est ajouté aux deux listes et apparaît dans `both_sections`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `prepare_commit_plan`, convertis `status_data["changes"]` et `status_data["staged_changes"]` en dictionnaires `{path: badge}` pour déplacer ou supprimer facilement les fichiers, puis trie les clés avec `sorted(...)` pour construire le résultat.

</details>

<details>
<summary>Attention aux espaces au début des lignes git status -s !</summary>

Ne fais jamais `.strip()` sur toute la ligne avant de lire `raw_line[0]` et `raw_line[1]` ! Une ligne comme `" M README.md"` commence volontairement par un espace en colonne 0 pour indiquer que le fichier n'est pas stagé.

</details>
