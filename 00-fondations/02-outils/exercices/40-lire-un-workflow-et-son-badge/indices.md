# Indices — Lire un workflow et construire son badge

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Pour `summarize_workflow`, ne cherche pas dans le texte du fichier. Appelle d'abord `load_workflow`, puis travaille sur le dictionnaire. Affiche-le avec `print()` : où sont les events, les jobs, les steps ?

Un workflow contient des jobs, et chaque job contient des steps. Quelle boucle faut-il mettre dans quelle autre ?

Pour `build_badge`, pars de l'exemple 3 de la leçon. Quels morceaux de l'adresse changent d'un dépôt à l'autre ? Ce sont tes arguments.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `summarize_workflow` :

1. Lis le texte avec `load_workflow`.
2. Vérifie que `"on"` et `"jobs"` ont une valeur. Sinon, lève `ValueError`.
3. Prépare les events. Si la valeur de `"on"` est un texte, mets-le dans une liste. Sinon, `list()` convient à la fois pour une liste et pour un dictionnaire.
4. Prépare un dictionnaire vide pour les jobs, et une liste vide pour les actions.
5. Parcours les jobs avec `items()`. Pour chacun, note le nombre de ses steps.
6. Dans cette boucle, parcours les steps du job. Si un step a la clé `"uses"`, coupe sa valeur au `@`. Ajoute le tuple s'il n'est pas déjà dans la liste.

Pour `build_badge` :

1. Vérifie le nom du fichier : pas de `/`, et la bonne extension.
2. Construis l'adresse avec une f-string, jusqu'à `badge.svg`.
3. Ajoute la branche si elle est donnée.
4. Place l'adresse dans une image Markdown.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Une clé absente et une clé sans valeur donnent toutes les deux `None` avec `get()`. Une seule condition, avec `not`, couvre donc les deux cas. Tu peux la mettre dans une boucle sur les deux noms de clés.

`partition("@")` renvoie trois morceaux. Range le premier dans `name` et le troisième dans `version`. Si `version` est un texte vide, remplace-le par `None` avant de créer le tuple. Crée les listes **avant** la boucle sur les jobs : sinon, elles se vident à chaque job.

Pour le badge, la forme générale est `![texte](adresse)`. Garde l'adresse dans une variable `url`. Complète-la seulement si `branch` n'est pas `None`. Écris les crochets et les parenthèses à la toute fin.

</details>

<details>
<summary>Tes events ressemblent à ['p', 'u', 's', 'h'] ?</summary>

Tu as appelé `list()` sur un texte. Python découpe alors le texte lettre par lettre. Avec `on: push`, la valeur est le texte `"push"` : teste ce cas à part, avec `isinstance()`, et construis une liste d'un seul élément.

Tu obtiens plutôt un dictionnaire, comme `{'push': None}` ? Il te faut seulement ses clés.

</details>
