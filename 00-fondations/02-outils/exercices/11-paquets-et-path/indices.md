# Indices — Paquets apt/pip et variable $PATH

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Dans `resolve_command_in_path`, utilise `command.rsplit("/", 1)` quand `"/" in command` pour séparer le dossier parent du nom de l'exécutable. Si `dir_part == ""` (ex. `"/bin"`), le dossier vaut `"/"`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `prepend_to_path`, filtre les segments de `current_path.split(":")` avec `[p for p in current_path.split(":") if p and p != cleaned_dir]`, puis assemble `[cleaned_dir, *existing]` avec `":".join(...)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `diagnose_apt_command`, découpe `tokens = command_line.strip().split()`, vérifie `uses_sudo = tokens[0] == "sudo"`, puis extrais `cmd = tokens[1:] if uses_sudo else tokens`. Tu peux ensuite traiter séparément `cmd[0] == "pip"` et `cmd[0] in {"apt", "apt-get"}`.

</details>

<details>
<summary>Attention aux segments vides dans $PATH !</summary>

En Bash, un `:` en début ou en fin de `PATH` (segment vide `""`) signifie le dossier courant `"."`. Dans `resolve_command_in_path`, remplace `raw_dir == ""` par `"."` avant de chercher dans `executables_by_dir`.

</details>
