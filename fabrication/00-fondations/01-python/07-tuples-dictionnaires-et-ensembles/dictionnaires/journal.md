# Journal de production — 0.1/dictionnaires

## Plan

- **Décisions** :
  - Rester concentré sur la création (`{cle: valeur}`, `{}`, `dict()`), l'accès `d[cle]` (`KeyError`), l'ajout/modification, la suppression (`del` et `pop()`), le test d'appartenance `in` sur les clés, l'ordre d'insertion et la hachabilité des clés.
  - Fil rouge : les tarifs et le stock de beignets de Fatou au marché de Sandaga (Dakar), avec extension à Thiès et au kiosque de jus d'Ibrahima à Abidjan.
  - Schéma SVG : correspondance directe entre clés uniques (`"mil"`, `"niebe"`, `"banane"`) et valeurs (`100`, `150`, `200`) sans indice numérique.
- **Écarté** :
  - `get()`, `setdefault()` et `update()` (leçon suivante `methodes-dict`).
  - Le parcours avec `keys()`, `values()` et `items()` (leçon `parcourir-dict`).
  - Les dictionnaires imbriqués dans des listes (leçon `donnees-imbriquees`).
- **Doutes** :
  - Aucun. Tous les comportements sont vérifiés dans la documentation officielle Python 3.15.

## Rédaction

- **Décisions** :
  - Analogie du répertoire téléphonique, en précisant la limite (unicité stricte des clés en Python vs homonymes possibles dans un répertoire).
  - Deux `<Erreur>` couvrant `KeyError` sur clé absente et `TypeError: unhashable type: 'list'`.
  - Deux `<MiniExercice>` : création/modification/`len()` sur un kiosque à Abidjan, puis test avec `in` et suppression avec `pop()`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un dictionnaire associe chaque étiquette unique, appelée clé, à une valeur quelconque » | f3 |
| « Pour créer un dictionnaire, tu places des paires cle: valeur séparées par des virgules entre accolades {} » | f4 |
| « Une paire d'accolades vides {} crée un dictionnaire vide » | f4 |
| « Tu peux aussi appeler le constructeur dict() sans argument ou avec des arguments nommés... » | f15 |
| « La fonction len() te donne le nombre de paires contenues dans le dictionnaire » | f14 |
| « ...alors qu'en Python chaque clé est unique dans un même dictionnaire » | f3 |
| « Pour lire une valeur, tu écris le nom du dictionnaire suivi de la clé entre crochets... » | f1 |
| « Si la clé n'existe pas dans le dictionnaire, Python interrompt le programme et lève une KeyError... » | f6 |
| « Pour ajouter une nouvelle paire ou modifier une valeur existante, tu utilises la même syntaxe avec le signe = » | f5 |
| « Si la clé existe déjà, Python oublie l'ancienne valeur et la remplace par la nouvelle » | f5 |
| « Depuis Python 3.7, les dictionnaires conservent l'ordre d'insertion des clés » | f11 |
| « Modifier la valeur d'une clé déjà présente ne change pas sa place dans cet ordre » | f11 |
| « En revanche, si tu supprimes une clé puis que tu l'ajoutes après, elle se place tout à la fin » | f11 |
| « Deux dictionnaires sont égaux avec == s'ils ont exactement les mêmes paires clé-valeur... » | f18 |
| « En revanche, les comparaisons d'ordre comme < ou > provoquent une TypeError » | f18 |
| « Avant de lire une clé incertaine, tu peux vérifier sa présence avec le mot-clé in » | f7 |
| « L'expression cle in d renvoie True si cle existe dans le dictionnaire d, et False sinon » | f7 |
| « L'instruction del d[cle] supprime la paire correspondante sans rien renvoyer, mais lève une KeyError... » | f12 |
| « La méthode d.pop(cle) supprime aussi la paire, mais elle renvoie la valeur retirée... » | f13 |
| « Tu peux même lui passer une valeur de secours en second argument... » | f13 |
| « En interne, Python transforme chaque clé en un nombre entier fixe appelé valeur de hachage... » | f17 |
| « Pour que ce raccourci fonctionne, la clé doit être hachable (hashable) » | f8 |
| « Un objet est hachable si sa valeur de hachage reste identique durant toute sa vie... » | f16 |
| « C'est pourquoi les types immuables courants — chaînes str, entiers int, flottants float et booléens bool... » | f1 |
| « Un tuple est aussi hachable s'il ne contient que des éléments eux-mêmes hachables... » | f2 |
| « En revanche, une liste, un dictionnaire ou un tuple qui contient une liste sont modifiables... » | f9 |
| « Ainsi, 1, 1.0 et True ont la même valeur de hachage et pointent vers la même case » | f10 |
| « Les valeurs associées aux clés, elles, n'ont aucune contrainte... » | f8 |
