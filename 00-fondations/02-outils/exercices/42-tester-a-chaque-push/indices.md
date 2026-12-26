# Indices — Contrôler un workflow de tests et un dependabot.yml

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

Commence par afficher ce que `read_yaml` renvoie : tu verras où se trouvent les steps.

Pour le workflow, tu poses plusieurs fois la même question : « À quelle position est le premier step dont telle clé contient tel texte ? » Écris une petite fonction d'aide pour y répondre. Elle servira pour `checkout`, `setup-python`, l'installation et les tests.

Pour `dependabot.yml`, les trois règles sont indépendantes. Traite-les l'une après l'autre, et ajoute chaque code à la même liste.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `find_workflow_defects` :

1. Lis le fichier. Prends le seul job avec `values()`, puis sa liste de steps.
2. Ta fonction d'aide reçoit les steps, une clé (`"uses"` ou `"run"`) et un texte. Elle parcourt les steps avec `enumerate()` et renvoie la première position qui convient. Si rien ne convient, elle renvoie `None`.
3. Cherche les positions de `checkout` et de l'installation. Si `checkout` manque, c'est le premier code. Sinon, compare les deux positions, seulement si l'installation existe.
4. Trouve le step `setup-python`, lis `with`, puis `python-version`, et teste le type.
5. Cherche la commande des tests, puis les deux events, `push` d'abord.

Pour `find_dependabot_defects` :

1. Compare la version à `2`.
2. Construis la liste des familles présentes dans `updates`. Parcours ensuite `ecosystems` et note les absentes.
3. Parcours `updates` et note chaque élément sans `interval`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Un step `run` n'a pas de clé `uses`. Dans ta fonction d'aide, lis donc la clé avec `get()` et un texte vide par défaut : la recherche avec `in` donne alors `False`, sans erreur.

Pour lire deux niveaux qui peuvent manquer, comme `with` puis `python-version`, donne un dictionnaire vide par défaut au premier `get()`. Le second `get()` renvoie alors `None`, qui n'est pas un texte. La même idée marche pour `schedule` puis `interval`. Pour `updates`, la valeur par défaut est une liste vide.

Pour les events, `in` suffit dans les trois écritures. Sur un dictionnaire, il cherche une clé. Sur une liste, il cherche un élément. Sur un texte, il cherche un morceau.

</details>

<details>
<summary>Le workflow correct reçoit quand même un défaut ?</summary>

Deux pièges sont probables.

- **`checkout-absent` alors qu'il est là.** Il est souvent à la position `0`. Or, dans un `if`, Python traite `0` comme faux. Ne teste pas la position toute seule : compare-la à `None`, avec `is None` ou `is not None`.
- **`push-absent` ou `pull-request-absent` alors que l'event est là.** Tu lis sans doute la valeur de l'event, qui est `None`. Cherche la clé avec `in`, pas sa valeur.

</details>
