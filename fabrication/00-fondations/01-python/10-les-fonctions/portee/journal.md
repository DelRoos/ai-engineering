# Journal de production — `0.1/portee`

## Plan

- **Décisions** :
  - Structurer la notion autour du fil rouge de Fatou et Ibrahima au marché de Sandaga (Dakar) : suivi du total des ventes et calcul de remise.
  - Expliquer d'abord l'isolation locale (espace de nommage temporaire créé à l'appel), puis la règle complète LEGB (Local, Enclosing, Global, Built-in) illustrée par le schéma SVG, puis le masquage (*shadowing*) et `UnboundLocalError`, et enfin `global` (pourquoi il existe et pourquoi on préfère paramètres + `return`).
  - Garder `nonlocal` en mention courte fidèle aux sources, sans en faire un sujet séparé (la leçon porte sur la portée locale vs globale, LEGB, `UnboundLocalError` et `global`).
- **Écarté** :
  - Les fermetures (*closures*) avancées et les décorateurs, qui appartiennent au chapitre 11.
  - Les détails d'implémentation CPython du compilateur (bytecode `LOAD_FAST` / `LOAD_GLOBAL`), hors niveau débutant.
- **Doutes** :
  - Aucun : tous les faits de `sources.yaml` proviennent directement de la documentation officielle Python (tutoriel 4.8, tutoriel 9.2, FAQ programmation).

## Rédaction

- **Décisions** :
  - Ajout d'une explication claire sur la lecture simple d'une variable globale (`DELIVERY_FEE = 500`) par opposition à la réaffectation (`=` ou `+=`).
  - Décomposition en 4 étapes numérotées de ce qui déclenche `UnboundLocalError` lors d'un `+=`.
  - Schéma SVG `assets/portee-schema.svg` en `viewBox="0 0 360 260"`, 4 rectangles imbriqués + 5 textes, polices 14–15 px.
  - Les 3 termes en gras absents du glossaire sont uniquement : `portée`, `règle LEGB`, `UnboundLocalError`.
- **Écarté** :
  - `python-doc-classes-fr` retiré de `sources.yaml` (resté dans `candidats.yaml`) car non cité directement dans `lecon.mdx`.
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour ranger les noms de variables et de fonctions, Python utilise un **espace de nommage**… » | f4 |
| « C'est un répertoire qui relie chaque nom à sa valeur en mémoire. » | f4 |
| « La zone du code où cet espace est directement accessible s'appelle la **portée**… » | f4 |
| « En dehors de toute fonction, la portée locale et la portée globale désignent le même espace. » | f7 |
| « C'est l'espace du fichier Python, appelé le module. » | f7 |
| « À chaque appel, il crée un nouvel espace de nommage local. » | f1 |
| « Cet espace est réservé aux paramètres et aux variables créées dans cette fonction. » | f1 |
| « Dès que la fonction se termine avec `return` ou lève une erreur non gérée, cet espace disparaît. » | f5 |
| « Il parcourt jusqu'à quatre portées imbriquées, toujours dans le même ordre. » | f6 |
| « 1. L — Local : Python regarde d'abord dans l'espace local… » | f2 |
| « 2. E — Enclosing (englobante) : s'il ne trouve pas le nom… » | f2 |
| « 3. G — Global : ensuite, il vérifie l'espace global… » | f2 |
| « 4. B — Built-in (intégré) : en dernier recours, il cherche… » | f2 |
| « Une fonction peut lire sans problème une variable globale qu'elle ne modifie pas. » | f8 |
| « Lire une variable globale depuis une fonction marche sans effort. » | f8 |
| « Si un nom reçoit une valeur n'importe où dans la fonction, Python le classe comme local. » | f8 |
| « Ce classement vaut pour tout le corps de la fonction. » | f10 |
| « Cette variable locale masque alors toute variable du même nom dans une portée extérieure. » | f9 |
| « Ce choix protège ton programme contre des modifications cachées… » | f11 |
| « Il décide donc que `daily_total` est une variable locale à cette fonction. » | f10 |
| « Comme `daily_total` est locale mais n'a encore reçu aucune valeur, la lecture échoue. » | f10 |
| « Python lève alors une **UnboundLocalError**… » | f10 |
| « Python propose le mot-clé `global` pour réaffecter une variable du module… » | f12 |
| « Il existe aussi `nonlocal` pour réaffecter une variable d'une fonction englobante. » | f12 |
| « Exiger `global` sert de garde-fou. » | f11 |
| « Tu signales ainsi clairement que la fonction modifie l'état du module. » | f11 |
| « Python la traite donc comme locale avant même qu'elle ait une valeur. » | f10 |
| « Son espace de nommage local a été supprimé à la fin de l'appel. » | f5 |
