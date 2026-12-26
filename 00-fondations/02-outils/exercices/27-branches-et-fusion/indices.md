# Indices — Une branche pour la page, puis retour dans main

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Les trois fonctions ont besoin de la liste des branches. Écris d'abord une petite fonction d'aide qui lance `git branch`. Elle renvoie les noms, sans l'étoile ni les espaces du début. Teste-la seule avant d'aller plus loin.

Pour `merge_into_main`, relis l'erreur « Already up to date » de la leçon « Fusionner deux branches ». La fusion modifie la branche **où tu es**, pas celle que tu nommes.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `merge_into_main` :

1. Fais toutes les vérifications avant de toucher au dépôt.
2. Compte les commits de `branch` absents de `main` (`main..branch`). Zéro : rien à ramener.
3. Bascule sur `main`.
4. Construis la liste des arguments de `git merge` : ajoute `--no-ff` seulement si `no_ff` est vrai, puis la branche, puis `-m` et le message.
5. Lis le bout de `main` avec `git log -1 --format=...` : son hash et ses parents.
6. Compte les parents pour choisir entre `"fast-forward"` et `"merge-commit"`.

Pour `delete_merged_branch`, la vérification `main..branch` est la même. Range-la dans une fonction d'aide.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

La sortie de `git log -1 --format="%H %P" main` ressemble à ceci, sur une seule ligne :

```text
<hash-du-bout> <hash-parent-1> <hash-parent-2>
```

Découpe-la avec `.split()`. Le premier élément est `main_hash`. Le nombre d'éléments qui restent est `parent_count`.

Pour les arguments de la fusion, pars de `["merge"]`. Ajoute les éléments un par un avec `append` ou `+=`, selon `no_ff`.

</details>

<details>
<summary>Le test dit que main n'a pas bougé, ou que la branche a bougé ?</summary>

Tu as sans doute fusionné dans le mauvais sens : depuis la branche d'Aïcha, tu y as ramené `main`. Avant `git merge`, lance `git switch main` avec `_run_git`. La branche qui reçoit, c'est toujours la branche courante.

</details>

<details>
<summary>Le test de suppression dit qu'une branche a disparu alors qu'elle devait rester ?</summary>

Tu as utilisé `git branch -D`, qui force la suppression. Utilise `-d` : Git refuse alors de lui-même quand le travail n'est pas intégré. Ajoute aussi ta propre vérification `main..branch`, car `-d` compare avec la branche courante, pas toujours avec `main`.

</details>
