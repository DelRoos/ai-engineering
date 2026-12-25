# Journal de production — `0.1/defaut-modifiable`

## Plan

### Décisions
- La leçon s'appuie directement sur le fait vu dans `0.1/arguments` (évaluation unique au moment du `def`) pour montrer sa conséquence la plus piégeuse : le partage d'un objet modifiable entre appels.
- Le fil rouge reste la gestion des ventes de Fatou et Ibrahima au marché de Sandaga (Dakar).
- On montre `list` (`[]`) dans les exemples 1 et 2, puis `dict` (`{}`) dans l'exemple 3 pour généraliser sans alourdir.
- On mentionne brièvement la mise en cache (*memoizing*) comme nuance tirée de la FAQ Python, tout en restant focalisé sur la règle pratique `=None` + `if param is None:`.

### Écarté
- Les classes personnalisées comme valeurs par défaut (mentionnées dans la FAQ) : les classes ne sont enseignées qu'au chapitre 15.
- Les décorateurs `@lru_cache` ou `functools` : hors sujet pour ce chapitre.

### Doutes
- Aucun : tous les faits techniques sont couverts mot pour mot par la documentation officielle Python (tutoriel 4.9.1, référence 8.7, Programming FAQ).

## Rédaction

### Décisions
- Fil rouge Sandaga conservé sur les 3 exemples (`add_sale`, `register_stock_bad`/`good`) et les 2 mini-exercices (`add_tag`, `record_expense`).
- Chaque bloc `python` tourne seul et sa sortie est vérifiée par `contenu.py --executer`.
- Schéma SVG mis à jour avec `font-size="16"` sur `viewBox="0 0 400 264"` pour garantir une taille >= 14 px sur un écran de 360 px.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python évalue les valeurs par défaut au moment du `def`… » | f1 |
| « Beaucoup de programmeurs pensent que Python fabrique… » | f2 |
| « Quand il exécute la ligne `def`, Python crée… » | f5 |
| « Chaque appel qui omet le deuxième argument reçoit… » | f3 |
| « Si la fonction appelle `.append()`, elle modifie… » | f5 |
| « Ce piège touche uniquement tout objet modifiable… » | f4 |
| « À l'inverse, un objet immuable… » | f4 |
| « Tous les objets modifiables (`list`, `dict`, `set`, ou instances de classes)… » | f4 |
| « Python propose pour cela un patron standard… » | f7 |
| « La bonne pratique consiste à mettre `None` comme valeur par défaut » | f6 |
| « L'objet `None` est toujours sûr comme valeur par défaut » | f4 |
| « Au début de la fonction, tu testes donc `if order is None:` » | f7 |
| « La documentation explique que cela vient directement… » | f8 |
| « Cette technique s'appelle la mise en cache (*memoizing*) » | f8 |
| « **Cause :** tous les conteneurs modifiables suivent la même règle… » | f4 |
