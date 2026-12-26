# Indices — Trouver le commit fautif avec git bisect run

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Refais d'abord l'exemple 2 de la leçon, à la main, dans `kara-bisect`. Note les trois commandes de la session, dans l'ordre : l'ouverture, la recherche automatique, la fermeture. Ta fonction lance les mêmes, avec `_run_git`.

Avant l'ouverture, elle fait les vérifications. Après la recherche, elle lit le résultat. La fermeture, elle, doit arriver dans tous les cas.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans l'ordre :

1. Le chemin complet du script, puis le refus s'il ne désigne pas un fichier.
2. Une vérification par commit avec `git rev-parse --verify`, en ajoutant `^{commit}` au nom reçu.
3. Le refus si `git status --porcelain` renvoie autre chose qu'un texte vide.
4. Un bloc `try` qui contient l'ouverture (`bisect start`, le mauvais d'abord) et la recherche (`bisect run`). Garde la sortie de la recherche dans une variable.
5. Le bloc `finally` qui suit contient la fermeture (`bisect reset`). Pas de bloc `except` : l'erreur doit remonter.
6. Après le `finally`, la lecture du résultat.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour lire le résultat, découpe la sortie de `git bisect run` en lignes avec la méthode `.splitlines()`. Parcours ces lignes avec une boucle. Pour chaque ligne, teste sa fin avec la méthode `.endswith()` et le texte `" is the first bad commit"`. Fais de même pour l'autre forme, avec `'bad'` entre guillemets.

Sur la bonne ligne, la méthode `.split()` donne la liste des mots : le hash est le premier. Si la boucle se termine sans rien trouver, lève `ValueError` après elle.

Les arguments de `_run_git` sont une liste. Le chemin du script doit y entrer comme texte : convertis-le avec `str()`.

</details>

<details>
<summary>Un test dit que la session est restée ouverte, ou que HEAD est détaché ?</summary>

Ta fonction ne lance pas `git bisect reset` quand quelque chose échoue. Par exemple, `git bisect run` lève `ValueError` : les lignes qui suivent ne sont jamais lues. Seul un bloc `finally` est lancé même en cas d'erreur.

Vérifie aussi que le `reset` est dans le `finally`, et pas après lui. Pour voir l'état de ton dépôt d'essai, tape `git status` : la ligne `You are currently bisecting` ne doit plus apparaître.

</details>
