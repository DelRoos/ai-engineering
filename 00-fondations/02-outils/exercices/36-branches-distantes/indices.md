# Indices — Avance, retard et branche d'un collègue

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Refais d'abord l'exemple de l'énoncé à la main, dans `kara-avance-retard/koffi`. Tape `git fetch`, puis `git log --oneline main..origin/main`, puis `git log --oneline origin/main..main`. Compte les lignes de chaque liste : ce sont le retard et l'avance.

Pour la branche d'Aïcha, refais l'exemple 2 de la leçon. Ta fonction lance les mêmes commandes, avec `_run_git`. Elle fait seulement ses vérifications avant.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `count_ahead_behind` :

1. Demande la branche amont avec `git rev-parse --abbrev-ref @{upstream}`. Si `_run_git` lève `ValueError`, lève ta propre `ValueError`, avec un message clair.
2. Lance le fetch, sans argument.
3. Lance deux fois `git rev-list --count`, avec deux plages. La première va de la branche amont vers `HEAD`, la seconde de `HEAD` vers la branche amont.
4. Renvoie les deux nombres, l'avance d'abord.

Pour `track_colleague_branch` :

1. Regarde si `git branch --list` suivi du nom renvoie un texte vide. Sinon, refuse.
2. Lance le fetch du seul remote `origin`.
3. Vérifie la branche de suivi à distance avec `git rev-parse --verify --quiet`, et son nom complet qui commence par `refs/remotes/origin/`. Si Git échoue, refuse.
4. Crée la branche avec `git switch --track`, puis renvoie le hash de `HEAD`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Dans une plage `A..B`, Git garde les commits de `B` qui ne sont pas dans `A`. Pour l'avance, tu veux les commits de `HEAD` absents de la branche amont : `B` est donc `HEAD`. Pour le retard, c'est l'inverse.

Dans les listes de `_run_git`, une plage est un seul élément, écrit comme dans le terminal. Pour former `origin/` suivi du nom de la branche reçue, utilise une f-string.

`_run_git` renvoie du texte, comme `"3"`. Pour un nombre, passe-le à `int()`. La fonction renvoie un tuple : deux valeurs séparées par une virgule après `return`.

</details>

<details>
<summary>Un test dit que l'avance et le retard sont inversés, ou que le retard reste à 0 ?</summary>

**Inversés** : tes deux plages sont échangées. Relis l'indice 3 : dans `A..B`, on compte ce qui est dans `B` seulement. L'avance, ce sont les commits que Koffi a et que la branche amont n'a pas.

**Retard à 0** : ta fonction compte avant le fetch, ou sans fetch. Elle compare alors à la vieille photo, comme le `git status` de Koffi au début de l'énoncé. Lance `git fetch` avant les deux comptes.

**Une branche locale a bougé** : tu as utilisé `git pull` ou `git merge`. Ta fonction doit seulement regarder, pas fusionner.

</details>
