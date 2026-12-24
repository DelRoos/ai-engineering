# Indices — Analyser status, log, diff et show dans un dépôt Git

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `parse_git_status_porcelain`, découpe avec `splitlines()`, retire uniquement `\r\n` à droite (`rstrip("\r\n")`) pour préserver l'espace éventuel en colonne 0, puis vérifie `len(line) >= 4 and line[2] == " "`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour compter les additions et suppressions dans un diff unifié, parcours les lignes : compte `+` si `line.startswith("+") and not line.startswith("+++")`, et `-` si `line.startswith("-") and not line.startswith("---")`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `read_commit_history`, utilise `git show --no-patch --format=%H%n%an%n%s <commit_ref>` pour récupérer exactement trois lignes : le hash complet (`%H`), l'auteur (`%an`) et le sujet (`%s`).

</details>

<details>
<summary>Attention à bool en Python !</summary>

En Python, `isinstance(True, int)` vaut `True`. Vérifie explicitement `isinstance(limit, bool)` pour rejeter `limit=True` ou `limit=False` avec `ValueError`.

</details>
