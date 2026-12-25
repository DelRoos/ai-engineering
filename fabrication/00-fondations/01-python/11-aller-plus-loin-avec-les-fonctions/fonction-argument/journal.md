# Journal — 0.1/fonction-argument

## Plan

- **Décisions** :
  - Fil rouge : Fatou au marché de Sandaga (Dakar) applique des règles de prix variables (remise 10 %, livraison 200 FCFA, taxe 5 %) sur ses commandes, puis classe et filtre ses ventes.
  - Progression : (1) fonction = objet en mémoire (`f = func`), (2) différence sans `()` vs avec `()`, (3) écrire sa propre fonction d'ordre supérieur (`apply_rule`), (4) fonctions intégrées avec `key=` (`sorted`, `min`, `max`), (5) `map()` et `filter()` vs compréhensions de liste.
  - Schéma SVG `fonction-argument-schema.svg` en 3 étapes pour montrer le passage sans `()` puis l'appel avec `()`.
- **Écarté** :
  - Les décorateurs (`@`) et les fermetures complexes : traités dans la leçon suivante (`0.1/decorateurs`).
  - `functools.partial` et `operator.itemgetter` : hors périmètre d'initiation pour garder un seul sujet clair.
- **Doutes** : aucun ; toutes les affirmations s'appuient sur la documentation officielle Python 3.

## Rédaction

- **Décisions** :
  - Analogie de la presse à huile au marché avec grilles interchangeables (et limite expliquée).
  - Trois exemples exécutables autonomes, commentaires en français, noms en anglais.
  - Deux erreurs fréquentes (oubli d'enlever `()` et affichage brut de `<map object>`).
  - Deux mini-exercices pratiques avec code complet et raisonnement dans `<Solution>`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Il attache ensuite le nom `apply_discount` à cet objet » | f1 |
| « Il fait simplement pointer la variable `promo` vers la même fonction » | f1 |
| « Elles possèdent toutes un paramètre nommé `key` » | f2 |
| « Par défaut, `key` vaut `None` et Python compare les éléments directement » | f4 |
| « Il appelle ta fonction exactement une fois sur chaque élément » | f3 |
| « De plus, `key=` doit toujours être passé par son nom » | f4 |
| « Si la liste est vide et que `default=` manque, Python lève une erreur `ValueError` » | f5 |
| « La fonction `map(func, iterable)` applique `func` à chaque élément d'un itérable » | f6 |
| « La fonction `filter(func, iterable)` trie les éléments selon un test » | f7 |
| « Une fonction d'un seul argument qui renvoie `True` ou `False` s'appelle un prédicat » | f8 |
| « Elles renvoient un itérateur, qui calcule chaque valeur au moment où tu la demandes » | f6, f7 |
| « Dans le code Python moderne, une compréhension de liste remplace souvent `map()` et `filter()` » | f8 |
