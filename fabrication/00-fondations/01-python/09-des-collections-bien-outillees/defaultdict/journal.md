# Journal de production — 0.1/defaultdict

## Plan

- **Décisions** :
  - Utiliser uniquement des fabriques intégrées (`list`, `int`, `set`) puisque `def` et `lambda` ne sont vus qu'aux chapitres 10 et 11.
  - Insister sur le passage de la fabrique sans parenthèses (`defaultdict(list)` et non `defaultdict(list())`) et sur la différence entre `d[cle]` (qui crée la clé) et `d.get(cle)` (qui renvoie `None`).
  - Schéma SVG centré sur le flux de décision lors de l'accès `d[cle]` pour rendre visible l'appel à `default_factory()` et l'insertion en mémoire.
- **Écarté** :
  - Fonctions personnalisées et `lambda` comme `default_factory` (hors portée avant les chapitres 10–11).
  - Réécriture de `__missing__` dans une sous-classe (classes vues au chapitre 15).
- **Doutes** :
  - Aucun. Tous les faits proviennent de la documentation officielle `collections` lue et mise en cache dans `pages/`.

## Rédaction

- **Décisions** :
  - Fil rouge de Fatou et Ibrahima au marché de Sandaga (ventes de beignets par catégorie de client, livraisons par quartier, parfums).
  - Trois exemples progressifs : `defaultdict(list)` pour grouper, `defaultdict(int)` + `defaultdict(set)` pour compter et dédupliquer, puis `get()` vs `[]` et `|=` pour montrer le piège de l'insertion à la lecture.
  - Commentaires Python en français (étape 0), noms de variables en anglais.
- **Écarté** :
  - `Counter` (déjà traité dans la leçon précédente `0.1/counter`) ; on reste centré sur `defaultdict`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le type **defaultdict** est une variante du dictionnaire classique `dict` » | f1 |
| « Sa particularité tient à un seul réglage appelé **default_factory** » | f2 |
| « Lorsque tu crées un `defaultdict`, tu lui donnes cette recette en premier argument » | f2 |
| « Si tu ne donnes rien, `default_factory` vaut `None` » | f2 |
| « Dans ce cas précis, lire une clé absente par crochets lève toujours une erreur `KeyError` » | f3 |
| « Il appelle `default_factory()` sans aucun argument pour fabriquer une valeur neuve » | f4 |
| « Ensuite, il range cette valeur dans le dictionnaire sous la clé `key`, puis il la renvoie » | f4 |
| « C'est l'outil idéal pour regrouper plusieurs valeurs sous une même clé » | f6 |
| « Python recommande cette approche car elle est plus simple et plus rapide que `dict.setdefault()` » | f7 |
| « C'est pratique pour compter des éléments, car chaque nouvelle clé démarre à zéro » | f8 |
| « Cela permet de collecter des éléments uniques par clé sans jamais garder de doublons » | f9 |
| « Tu peux aussi vérifier l'état de la fabrique à tout moment avec l'attribut `d.default_factory` » | f2 |
| « Enfin, depuis Python 3.9, `defaultdict` accepte les opérateurs de fusion `|` et de mise à jour `|=` » | f10 |
| « Le mécanisme automatique de `defaultdict` ne s'active que lors d'un accès par crochets `d[key]` » | f5 |
| « Pour une clé absente, `d.get(key)` renvoie `None` et n'appelle pas `default_factory` » | f5 |
