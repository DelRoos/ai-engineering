# Indices — Garder son fork à jour avec le dépôt d'origine

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Relis l'exemple 2 de la leçon « Garder ton fork à jour » et la solution du mini-exercice `upstream-2`. Ta fonction lance les mêmes commandes, dans le même ordre, avec `_run_git`.

Il y a seulement trois ajouts. Avant les gestes, elle prépare le remote. Entre la fusion et le push, elle vérifie que `main` n'a rien à lui. À la fin, elle revient sur la branche de départ, dans tous les cas.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans l'ordre :

1. Découpe la sortie de `git remote` en lignes, puis regarde si `"upstream"` est dans cette liste. S'il n'y est pas, ajoute le remote. S'il y est, lis son URL et compare-la à celle reçue.
2. Récupère les commits avec `fetch`, puis garde dans une variable le nom de la branche courante.
3. Place-toi sur `main`, puis ouvre un bloc `try`.
4. Dans le `try` : le premier comptage, la fusion avec `--ff-only`, le second comptage dans l'autre sens, puis le push.
5. Dans le `finally` : le retour sur la branche gardée à l'étape 2. Pas de bloc `except` : l'erreur doit remonter.
6. Après le `finally`, renvoie le premier comptage.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

`git rev-list --count` affiche un nombre, mais `_run_git` le renvoie sous forme de texte, comme `"3"`. Convertis-le avec `int()` avant de le comparer ou de le renvoyer.

Les deux comptages utilisent les mêmes deux noms, `main` et `upstream/main`, dans un ordre différent. `A..B` compte ce que `B` a en plus de `A`. Ce que `main` va recevoir, c'est donc ce que `upstream/main` a en plus de `main`. Fais ce comptage **avant** la fusion : après, il vaudrait toujours `0`.

Le second comptage, ce que `main` a en plus de `upstream/main`, doit valoir `0`. Sinon, lève `ValueError` avant le push.

</details>

<details>
<summary>Un test dit que le fork ou main a bougé alors que la fonction a refusé ?</summary>

Regarde l'ordre de tes étapes. Si le push arrive avant la vérification de l'étape 6, ton commit part sur le fork avant le refus. Si tu as écrit `git merge` sans `--ff-only`, Git crée un merge commit au lieu de refuser : `main` a déjà bougé quand ta fonction lève l'erreur.

Pour voir l'état de ton dépôt d'essai, tape `git log --oneline --graph --all` dans `aicha` : un merge commit se voit comme une bifurcation qui se referme.

</details>
