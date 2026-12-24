# Indices — Revenir en arrière avec restore et revert

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pour vérifier qu'un fichier est suivi avant `git restore`, lance `git ls-files --error-unmatch -- <file_path>` : cette commande échoue si le fichier est non suivi (`untracked`).

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `unstage_preserving_worktree`, `git restore --staged -- <file_path>` retire le fichier de la staging area sans toucher au disque. Ensuite, `git status --porcelain -- <file_path>` renvoie une ligne dont les 2 premiers caractères sont le `status_code` (`"??"` ou `" M"`).

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans `revert_commit_safely`, vérifie `git status --porcelain --untracked-files=no` : s'il n'est pas vide, lève `ValueError`. Passe `--no-edit` à `git revert` pour éviter qu'il ouvre un éditeur de texte interactif.

</details>

<details>
<summary>Attention à git revert sans --no-edit !</summary>

Si tu oublies `--no-edit` dans `git revert`, Git essaie d'ouvrir `nano` ou `vi` pour éditer le message de commit, ce qui bloque l'exécution automatique sous `subprocess`.

</details>
