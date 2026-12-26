# Indices — Remettre une branche à jour et reprendre un seul commit

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Fais d'abord les deux gestes à la main, dans ton dépôt d'essai `kara-rebase` ou `kara-cherry-pick`. Note chaque commande dans l'ordre, avec la branche où tu te trouves. Ta fonction lance les mêmes commandes, dans le même ordre, avec `_run_git`.

Pour le rebase, souviens-toi du sens : tu te places sur **ta** branche, puis tu nommes `main`. Pour le cherry-pick, tu te places sur la branche **qui reçoit**.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `rebase_on_main`, dans l'ordre :

1. Les trois refus : `branch` vaut `"main"` ; la branche n'existe pas ; `git status --porcelain` contient une ligne qui ne commence pas par `??`.
2. `git switch` vers la branche, puis le hash de `HEAD` (l'ancien bout).
3. `git rebase main`, dans un bloc `try`. Dans le `except ValueError`, `git rebase --abort`, puis `raise ValueError(...)`.
4. Le hash de `HEAD` (le nouveau bout), puis `git rev-list --count main..<branche>`, converti en `int`.

`pick_commit` suit le même plan. Seules la commande du milieu (`cherry-pick`) et son annulation (`cherry-pick --abort`) changent.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour la vérification du dossier de travail, découpe la sortie de `git status --porcelain` en lignes avec la méthode `.splitlines()`. Regarde le début de chaque ligne avec `.startswith("??")`. Une ligne qui commence par `??` est un fichier non suivi : elle ne bloque pas. Toute autre ligne bloque : lève `ValueError`.

Pour l'option `-x`, construis la liste des arguments en plusieurs fois : commence par `["cherry-pick"]`, ajoute `"-x"` seulement si `trace` est vrai, puis ajoute le commit.

Pour `"old_tip"`, lis le hash **avant** `git rebase main`, et pour `"new_tip"`, **après**. Si tu les lis au même moment, ils seront égaux.

</details>

<details>
<summary>Un test dit que main a bougé, ou que la branche n'a pas changé ?</summary>

Tu as sans doute lancé la commande depuis la mauvaise branche.

- Si `main` a changé de hash, tu as rebasé `main` sur la branche : c'est le sens inversé, vu dans la leçon. Place-toi sur `branch` avant `git rebase main`.
- Si la branche n'a pas bougé, tu as lancé `git rebase main` depuis `main` : il n'y avait rien à rejouer. Ajoute le `git switch` vers `branch`.

Même idée pour le cherry-pick : sans `git switch` vers `target_branch`, le commit est repris sur la mauvaise branche.

</details>
