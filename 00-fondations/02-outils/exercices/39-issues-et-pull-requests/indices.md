# Indices — Lire une pull request et vérifier un rapport de bug

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pour `find_closed_issues`, tu travailles sur une liste de mots. À chaque position, tu poses deux questions. Ce mot est-il un mot-clé ? Si oui, le mot suivant est-il un renvoi `#` suivi de chiffres ?

Pour `find_missing_sections`, tu lis les lignes une par une, du haut vers le bas. Tu retiens dans une variable le titre de la rubrique où tu te trouves. Quand une ligne non vide arrive, la rubrique en cours a du contenu.

Deux petites fonctions d'aide rendent le code plus clair. La première dit si un mot est un mot-clé. La seconde renvoie le numéro d'un mot, ou `None`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `find_closed_issues` :

1. Découpe la description avec `split()`.
2. Parcours les positions avec `range()`. Arrête-toi avant le dernier mot : un mot-clé en dernière position n'a pas de mot après lui.
3. Pour tester un mot-clé, retire d'abord le `:` final avec `removesuffix()`, puis passe en minuscules avec `lower()`. Cherche le résultat dans `CLOSING_KEYWORDS` avec `in`.
4. Pour le numéro, vérifie que le mot commence par `#`. Puis lis les caractères après `#`, un par un, tant que ce sont des chiffres.
5. Range les numéros trouvés dans un `set` : les doublons disparaissent tout seuls. Renvoie-les avec `sorted()`.

Pour `find_missing_sections` :

1. Découpe le rapport avec `splitlines()`.
2. Découpe chaque ligne en mots avec `split()`. Si le premier mot vaut `"##"`, la ligne est un titre : recolle les autres mots avec `" ".join()`, en minuscules.
3. Garde dans un `set` les titres des rubriques qui ont reçu une ligne non vide.
4. À la fin, parcours `BUG_REPORT_SECTIONS` dans l'ordre. Ajoute à la liste chaque rubrique absente du `set`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour le numéro, construis une chaîne `digits`, vide au départ. Pour chaque caractère après le `#`, ajoute-le à `digits` s'il est un chiffre (`isdigit()`). Au premier caractère qui n'en est pas un, sors de la boucle avec `break`. Si `digits` est encore vide, il n'y a pas de numéro : renvoie `None`. Sinon, renvoie `int(digits)`.

Pour le rapport, ta variable `current` vaut `None` au début, avant le premier titre. Chaque ligne de titre la remplace, même un titre inconnu comme `## Contexte`. Une ligne qui n'est pas un titre, et dont `strip()` n'est pas vide, ajoute `current` au `set`. Compare ensuite chaque rubrique en minuscules, avec `lower()`, et renvoie-la écrite comme dans la liste.

</details>

<details>
<summary>Un test échoue avec « hotfix », « Corrige » ou « Fixing » ?</summary>

Tu as sans doute testé une partie du mot, avec `endswith()`, `startswith()` ou `in` sur le mot lui-même. Par exemple, `"fix" in "hotfix"` vaut `True`. Compare le **mot entier**, sans le `:` final et en minuscules, à la liste : `in` doit porter sur `CLOSING_KEYWORDS`, pas sur le mot.

Si c'est le test `Closes: #22, #23` qui échoue, tu regardes peut-être tous les `#` de la ligne. Seul le mot qui suit **directement** le mot-clé compte.

</details>
