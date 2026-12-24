# Indices — Initialiser un dépôt Git, le configurer et créer le premier commit

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Utilise `subprocess.run(["git", ...], cwd=repo_path, capture_output=True, text=True, encoding="utf-8")` pour exécuter chaque commande Git dans le dossier `repo_dir` sans changer le répertoire courant de Python.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `stage_and_commit`, passe `git rev-parse HEAD` et `git rev-parse --short HEAD` pour récupérer les empreintes complète et abrégée. Pour la liste des fichiers du commit, `git show --name-only --format= HEAD` renvoie uniquement les noms de fichiers modifiés par `HEAD`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `inspect_repo_zones`, chaque ligne non vide de `git status --porcelain -uall` a deux caractères d'état (`line[:2]`), une espace, puis le chemin (`line[3:]`). Si `code == "??"`, le fichier est `untracked` ; sinon, `code[0] != " "` signifie `staged` et `code[1] != " "` signifie `unstaged`.

</details>

<details>
<summary>Attention à .strip() sur git status --porcelain !</summary>

Ne fais jamais `line.strip()` sur une ligne de `git status --porcelain` avant de lire `line[:2]` : si un fichier est modifié uniquement dans le working tree (`" M tarifs.py"`), `.strip()` supprimerait l'espace de la première colonne et décalerait `M` en colonne 0 ! Utilise `rstrip("\r\n")` sur la sortie globale.

</details>
