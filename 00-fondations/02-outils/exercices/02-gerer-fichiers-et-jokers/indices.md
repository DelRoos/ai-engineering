# Indices — Jokers du shell et gestion des fichiers

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Dans `expand_glob`, `fnmatch.fnmatch` ignore la casse sous Windows : utilise bien `fnmatch.fnmatchcase`.
2. Dans `apply_file_command`, sépare d'abord les options qui commencent par `"-"` des arguments (chemins).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `cp` et `mv`, si la destination existe déjà et est un dossier (`dst.is_dir()`), la cible finale est `dst / src.name`, sinon c'est `dst`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

- Pour `mkdir` : `(root / rel).mkdir(parents=parents, exist_ok=parents)` où `parents = "p" in flags`.
- Pour `cp` d'un dossier avec `-r` : `shutil.copytree(src, target)`.
- Pour `rm` d'un dossier avec `-r` : `shutil.rmtree(target)` ; pour un fichier : `target.unlink()`.

</details>

<details>
<summary>Une erreur IsADirectoryError ou PermissionError sous Windows ?</summary>

- Vérifie `if src.is_dir():` avant d'appeler `shutil.copy2` ou `target.unlink()`. Sans l'option `-r`, lève explicitement `IsADirectoryError(...)`.
- Pour `mv`, utilise `shutil.move(str(src), str(target))`.

</details>
