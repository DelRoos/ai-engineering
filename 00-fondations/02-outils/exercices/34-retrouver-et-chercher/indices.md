# Indices — Retrouver un commit perdu et chercher dans une version passée

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Fais d'abord les deux gestes à la main, dans tes dépôts d'essai `kara-reflog` et `kara-git-grep`. Tape `git reflog --format="%H %s"`, puis `git grep -n 800 v1.0`, et regarde chaque ligne. Après chaque commande, tape `echo $?` : tu vois son code de sortie. Essaie aussi un motif absent, et un tag qui n'existe pas.

Ta fonction lance les mêmes commandes avec `_run_git`. Elle lit `stdout` ligne par ligne, et `returncode` pour savoir comment Git s'est terminé.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `recover_commit`, dans l'ordre :

1. Le refus : si `git branch --list <nom>` affiche quelque chose, la branche existe déjà.
2. Le reflog, ligne par ligne. Chaque ligne se coupe en deux à la première espace : le hash à gauche, le titre à droite.
3. Dès qu'un titre est égal au message, garde son hash et arrête la boucle.
4. Rien trouvé : `ValueError`. Sinon, `git branch <nom> <hash>`, puis regarde son `returncode`.

Pour `grep_in_version`, dans l'ordre : la vérification du commit, puis `git grep -n`, puis trois cas selon le code de sortie. Le découpage des lignes ne vient qu'à la fin, dans le cas `0`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour couper une ligne du reflog en deux, utilise `split` avec un séparateur espace et `maxsplit=1`. Le titre peut contenir des espaces : il doit rester entier.

Pour retirer le début `<commit>:`, construis d'abord ce texte avec une f-string. Vérifie avec `startswith()` que la ligne commence bien par lui. Puis garde la suite de la ligne avec une tranche, à partir de la longueur de ce début.

Pour le reste, `split` sur les deux-points avec `maxsplit=2` donne trois morceaux. Le texte, avec ses propres deux-points, reste entier dans le troisième. N'oublie pas `int()` sur le numéro de ligne.

</details>

<details>
<summary>Un test dit que tu as pris HEAD@{0}, ou la plus ancienne entrée ?</summary>

Le reflog commence par la position actuelle de `HEAD`. Après un reset ou un changement de branche, cette ligne ne parle pas du commit perdu. Ne prends donc pas la première ligne : prends la première **dont le titre correspond**.

Si le test parle de la plus ancienne entrée, ta boucle continue après avoir trouvé le titre. La dernière ligne trouvée écrase alors la bonne. Arrête la boucle dès la première ligne qui convient, avec `break` (chapitre 5 « Répéter » du module 0.1).

</details>
