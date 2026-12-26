# Indices — Vérifier ses messages de commit et ses noms de branche

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Les trois fonctions suivent le même schéma. Tu crées une liste vide `problems`. Tu fais chaque vérification dans l'ordre du tableau de l'énoncé. À chaque problème trouvé, tu ajoutes son code avec `append()`. À la fin, tu renvoies la liste.

Les cas « vides » (`"message-vide"`, `"nom-vide"`) se traitent tout au début, avec un `return` immédiat.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `check_commit_message` :

1. `lines = message.splitlines()` te donne la liste des lignes.
2. Tant que la première ligne est vide (`lines[0].strip() == ""`), retire-la avec `lines.pop(0)`. Fais de même pour la dernière, avec `lines.pop()`.
3. Le titre est `lines[0]` ; la suite est `lines[1:]`.
4. La ligne vide se vérifie sur le premier élément de la suite, s'il existe.

Pour `parse_conventional`, `title.split(": ", maxsplit=1)` coupe au premier `": "` seulement. Si la liste obtenue n'a qu'un élément, le séparateur manque.

Pour `check_branch_name`, un nom sans majuscule ne change pas quand tu le passes en minuscules avec `lower()`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour l'étendue, `head.find("(")` donne la position `p` de la première parenthèse, ou `-1` s'il n'y en a pas. Si elle existe et que l'en-tête finit par `")"` (`endswith()`), découpe avec des tranches : le type est `head[:p]`, l'étendue `head[p + 1 : -1]`. Sinon, le type est l'en-tête entier et l'étendue vaut `None`. Vérifie ensuite le type et l'étendue avec les mêmes règles : non vide, et ni `" "`, ni `"("`, ni `")"` dedans. Une petite fonction d'aide t'évite d'écrire deux fois le même code.

Pour les lignes trop longues du corps, une boucle `for` sur la suite suffit. Sors de la boucle avec `break` dès que tu as ajouté le code.

</details>

<details>
<summary>Ton test de limite échoue (50 ou 72 caractères) ?</summary>

La règle est « 50 caractères **au plus** » : 50 est permis, 51 est refusé. Le problème apparaît donc avec `len(title) > 50`, pas avec `>=`. Même chose pour 72 dans le corps.

Vérifie aussi que tu mesures le titre seul. La limite de 72 ne concerne que les lignes après le titre.

</details>
