# Indices — Préparer une contribution dans le clone d'un fork

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Relis l'exemple 2 de la leçon « Fork et pull request », celui qui va de `git switch main` à `git push -u`. Ta fonction lance les mêmes commandes, dans le même ordre, avec `_run_git`. Seul l'`echo` change : en Python, c'est `.write_text()` qui écrit le fichier.

Avant ces commandes, elle fait les trois vérifications. Après le push, elle construit le dictionnaire.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans l'ordre :

1. Le refus du nom `main`, par une simple comparaison, sans Git.
2. Le refus si `git status --porcelain` renvoie autre chose qu'un texte vide.
3. Le refus si `git branch --list` suivi du nom renvoie autre chose qu'un texte vide.
4. Le passage sur `main`, puis sa mise à jour.
5. La création de la branche, qui part donc du `main` à jour.
6. L'écriture du fichier, puis `add` et `commit`.
7. Le push vers `origin`, avec `-u` et le nom de la branche.

Un texte vide vaut `False` dans un `if`. Un texte non vide vaut `True`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour écrire le fichier, construis son chemin avec l'opérateur `/` : le dossier du dépôt, puis le nom du fichier. Appelle `.write_text()` sur ce chemin, avec `encoding="utf-8"`. Ne l'écris pas dans le dossier où tourne Python : le dépôt est ailleurs.

Pour le commit, la liste passée à `_run_git` contient trois éléments : `"commit"`, `"-m"`, puis le message entier. Ne découpe pas le message en mots.

Le dictionnaire final a trois clés. Seule la valeur de `"base"` ne dépend d'aucun argument.

N'entoure pas les appels à `_run_git` d'un `try` / `except` : quand Git refuse le push, la `ValueError` doit sortir de ta fonction.

</details>

<details>
<summary>Un test dit que le parent du commit n'est pas le bon, ou que le main du clone a bougé ?</summary>

Si le parent est le bout de `page-prix-du-marche`, ta branche est partie de la branche de départ. Place-toi sur `main` **avant** de créer la branche. C'est l'erreur « La pull request contient un commit de trop » de la leçon.

Si le parent est l'ancien `main`, sans le commit « Corrige l'adresse de la boutique », il manque `git pull` sur `main`. Si c'est le `main` du clone qui a reçu ton commit, tu as fait le commit avant `git switch -c`. Pour voir tes branches et leurs commits dans un dépôt d'essai, tape `git log --oneline --all --graph`.

</details>
