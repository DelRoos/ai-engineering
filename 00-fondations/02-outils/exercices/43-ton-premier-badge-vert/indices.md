# Indices — Ton premier badge vert

Lis un seul indice à la fois, puis réessaie. Ces indices concernent la partie 1. Pour la partie 2, lis « Si le badge n'est pas vert » dans l'énoncé.

<details>
<summary>Indice 1 — Une piste</summary>

Avant d'écrire du Python, écris le workflow à la main, pour un seul exercice. Pars du fichier `tests.yml` de la leçon « Lancer tes tests à chaque push ». Qu'est-ce qui change d'une liste d'exercices à l'autre ? Seulement les derniers steps.

Ta fonction a donc deux morceaux : un début toujours pareil, puis une boucle.

Pour `find_missing`, pose à la main les cinq questions du tableau, dans ton propre clone. Chaque question correspond à une ou deux commandes.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

`build_workflow` :

1. Refuse la liste vide.
2. Range le début du workflow dans un texte entre triples guillemets.
3. Pour chaque chemin : refuse-le s'il est mauvais, sinon ajoute son step à la fin du texte.
4. Renvoie le texte.

`build_badge` : deux refus, puis un seul f-string.

`find_missing` :

1. Fais les deux refus.
2. Pars d'une liste vide. Ajoute-lui le nom de chaque point qui manque, dans l'ordre du tableau.
3. Pour un remote, cherche son nom dans la sortie de `git remote`, découpée en lignes. Lis son adresse seulement s'il existe. Une petite fonction évite d'écrire deux fois la même chose.
4. Si la branche n'existe pas, ajoute les trois derniers points et renvoie la liste tout de suite.
5. Sinon, vérifie le workflow, puis le push.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Le retrait d'un step d'exercice doit être le même que celui des steps précédents. Dans `tests.yml`, le tiret est précédé de six espaces, et `run:` de huit. Chaque ligne ajoutée finit par `\n`. Un f-string y glisse le chemin.

Pour savoir si Git a trouvé quelque chose, compare sa sortie au texte vide `""`. `git branch --list` et `git ls-tree` n'affichent rien quand ils ne trouvent rien, et ne donnent pas d'erreur.

`git rev-parse`, lui, donne une erreur si la branche n'existe pas. Vérifie donc que `origin/mes-exercices` existe avant de demander son hash. Le point `"push"` manque dans deux cas : elle n'existe pas, ou les deux hash sont différents.

</details>

<details>
<summary>Un test dit que ton texte n'est pas du YAML valide ?</summary>

Affiche le texte avec `print(build_workflow(["templates/exercice"]))` et compare-le à `tests.yml`, ligne par ligne. Deux causes sont fréquentes :

- le texte entre triples guillemets a gardé le retrait de ta fonction Python : définis-le tout à gauche, hors de la fonction ;
- il manque un saut de ligne entre le début et le premier exercice.

</details>

<details>
<summary>Le point "workflow" est faux alors que le fichier existe ?</summary>

Tu regardes sans doute le fichier sur le disque, ou la staging area. GitHub ne reçoit que les commits. Demande à Git ce que contient le dernier commit de `mes-exercices`, avec `git ls-tree`. Le résultat ne dépend alors plus de la branche où tu te trouves.

</details>
