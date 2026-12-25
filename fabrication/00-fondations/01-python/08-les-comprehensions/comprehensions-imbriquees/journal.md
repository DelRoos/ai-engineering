# Journal de production — 0.1/comprehensions-imbriquees

## Plan

- **Décisions** :
  - Séparer clairement les trois usages de la leçon : (1) filtrer avec `if` (et plusieurs `if`), (2) transformer avec une expression conditionnelle `x if cond else y` avant le `for`, (3) enchaîner plusieurs `for` de gauche à droite (aplatissement et produit cartésien) et imbriquer `[[...] for ...]` pour créer des listes de listes.
  - Conserver le fil rouge de Fatou et Ibrahima au marché de Sandaga (Dakar) et varier les villes africaines dans les mini-exercices (Abidjan, Cotonou).
  - Introduire 3 termes nouveaux (catégorie B) : `filtre`, `expression conditionnelle`, `aplatissement`.
- **Écarté** :
  - Les compréhensions de dictionnaire et d'ensemble (`{...}`) qui font l'objet de la leçon suivante (`comprehensions-dict`).
  - Les expressions génératrices (`(...)`), traitées au chapitre 12.
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Schéma SVG `assets/comprehensions-imbriquees-schema.svg` en `viewBox="0 0 380 280"` avec 5 blocs lisibles (polices 15-16 px) montrant l'ordre d'exécution : `for` externe -> `for` interne -> `if` -> résultat.
  - Exemples progressifs exécutés avec Python 3 : filtrage + expression conditionnelle, aplatissement + paires `(product, size)`, grille de tarifs imbriquée `[[... for ...] for ...]`.
  - Deux erreurs fréquentes avec exécution réelle : `SyntaxError` sur `if ... else` en fin de compréhension, et `NameError` sur l'inversion des deux `for`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour ne garder que certains éléments, tu ajoutes une clause `if` après la clause `for` » | f8 |
| « À chaque tour, Python teste cette condition avant d'ajouter l'élément » | f9 |
| « Si la condition est fausse, Python ignore cet élément et passe au suivant » | f9 |
| « La liste de départ reste intacte, car Python construit toujours une nouvelle liste » | f2 |
| « Tu peux aussi enchaîner plusieurs clauses `if` à la suite » | f1 |
| « Dans ce cas, tu places une **expression conditionnelle** (*conditional expression*) tout au début, avant le `for`. Elle s'écrit `valeur_si_vrai if condition else valeur_si_faux` » | f13 |
| « Python évalue d'abord la condition, puis choisit l'une des deux valeurs » | f13 |
| « Une compréhension accepte plusieurs clauses `for` à la suite, et même des `if` entre elles » | f10 |
| « Python les lit de gauche à droite, exactement dans le même ordre que des boucles `for` imbriquées » | f3, f11 |
| « À chaque fois que Python atteint le niveau le plus interne, il évalue l'expression du début » | f11 |
| « Si l'expression au début construit un tuple, entoure-le de parenthèses » | f4 |
| « Sans parenthèses, Python lève une `SyntaxError` » | f4 |
| « Par ailleurs, chaque clause `for` peut être suivie de son propre filtre `if` » | f10 |
| « À l'exception du premier itérable, la compréhension s'exécute dans une portée isolée » | f12 |
| « Les variables de boucle internes n'écrasent pas une variable du même nom située en dehors » | f12 |
| « L'expression initiale d'une compréhension peut être n'importe quelle expression Python, y compris une autre compréhension de liste » | f5 |
| « Avec des crochets imbriqués, la compréhension interne s'exécute en entier à chaque tour de la boucle externe » | f6 |
| « La compréhension interne lit alors le même indice dans chaque ligne du tableau » | f6 |
| « Pour transposer un tableau dans un vrai programme, la documentation Python conseille plutôt la fonction intégrée `zip()` » | f7 |
