# Indices — Redirections et pipes du terminal

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Écris une petite fonction d'aide `_write_or_append(path, text, append)` qui lit l'existant avant d'écrire quand `append` est `True` et que le fichier existe déjà.
2. Vérifie `target != "/dev/null"` avant de tester si `workdir is None`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `run_pipeline`, pars d'une copie `current = list(lines)` et remplace `current` à chaque étape de la boucle `for op, arg in commands:`. C'est le principe même du pipe : la sortie de l'étape précédente devient l'entrée de la suivante.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `tee_file` à la fin de `run_pipeline` :
- construis `payload = "\n".join(current) + ("\n" if current else "")` ;
- écris ou ajoute `payload` dans `tee_file`, puis renvoie `current`.

</details>

<details>
<summary>Un problème avec combine=True ou >> sur un nouveau fichier ?</summary>

- Si `append=True` mais que le fichier n'existe pas encore (`not path.exists()`), crée-le simplement avec `path.write_text(text, encoding="utf-8")`.
- Avec `combine=True`, si `stdout_target` est `None`, renvoie `(stdout_text, stderr_text)` sans rien écrire.

</details>
