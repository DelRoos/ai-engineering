# Indices — Publier un site et protéger ses secrets

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pour `build_pages_url`, fabrique d'abord le nom du serveur : le compte en minuscules, suivi de `.github.io`. Ce nom sert deux fois : dans l'adresse, et pour reconnaître le cas spécial.

Pour `has_entry_page`, ne cherche pas à découper les chemins. Demande-toi plutôt : quels chemins exacts seraient bons ? Il n'y en a que trois pour chaque source.

Pour `find_plain_secrets`, tu as trois boucles, l'une dans l'autre : les jobs, les steps du job, les variables du step. Écris deux petites fonctions d'aide. La première dit si un nom est sensible. La seconde dit si une valeur lit un secret.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `has_entry_page` :

1. Refuse d'abord une source inconnue, avec `raise ValueError(...)`.
2. Choisis le début du chemin : un texte vide pour `"/"`, et `"docs/"` pour `"/docs"`.
3. Pour chaque page de `ENTRY_PAGES`, colle ce début et le nom. Cherche le résultat dans `files` avec `in`.

Pour `find_plain_secrets` :

1. Appelle `load_workflow`, puis prends la valeur de la clé `"jobs"`. Parcours-la avec `items()`.
2. Lis les steps avec `get()` et une liste vide par défaut. `enumerate()` avec `start=1` te donne leur position.
3. Lis `env` avec `get()`. Si tu obtiens `None`, remplace-le par un dictionnaire vide.
4. Pour chaque variable, pose trois questions. Le nom est-il sensible ? La valeur est-elle non vide ? Est-elle autre chose qu'une lecture de secret ? Trois « oui » : ajoute le tuple.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour le nom sensible, passe-le en majuscules avec `upper()`, puis découpe-le avec `split("_")`. Il suffit qu'un seul des mots soit dans `SENSITIVE_WORDS`.

Pour la valeur, commence par la transformer en texte : `None` devient un texte vide, le reste passe par `str()`. Retire ensuite toutes les espaces avec `replace()`. Une lecture de secret commence alors par `${{secrets.` et finit par `}}`. Vérifie les deux, avec `startswith()` et `endswith()`.

Pour le nom du step, `get()` accepte une valeur par défaut : donne-lui le texte `step` suivi de la position.

</details>

<details>
<summary>Un test échoue avec « NoneType » ou « int » dans le message ?</summary>

`'NoneType' object has no attribute 'items'` : un step a un `env:` vide. La clé existe, donc `get("env", {})` renvoie quand même `None`. La valeur par défaut ne sert que si la clé manque. Il faut tester le résultat après le `get()`.

`'int' object has no attribute 'replace'` : la valeur est un nombre, comme `123456`. Passe-la par `str()` avant de l'examiner. Attention, `str(None)` donne le texte `"None"`, qui n'est pas vide : traite `None` avant.

</details>
