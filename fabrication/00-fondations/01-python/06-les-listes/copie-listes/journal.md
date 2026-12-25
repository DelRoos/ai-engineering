# Journal de production — 0.1/copie-listes

## Plan

- **Décisions** :
  - Fil rouge poursuivi depuis les leçons précédentes du chapitre 6 : Fatou et son neveu Ibrahima au marché de Sandaga à Dakar.
  - Accent mis sur la distinction entre nom (référence) et objet en mémoire, puis sur `==` vs `is` et `id()`, puis sur les trois façons équivalentes de faire une copie superficielle (`.copy()`, `[:]`, `list()`), et enfin sur la limite de la copie superficielle face aux listes imbriquées (`copy.deepcopy()`).
  - Trois nouveaux termes techniques seulement (`référence`, `copie superficielle`, `copie profonde`), tous de catégorie B. Le terme `immuable` est déjà au glossaire.
- **Écarté** :
  - La fonction `copy.replace()` (ajoutée en Python 3.13 pour les dataclasses et namedtuples), hors sujet pour les listes à ce stade.
  - Les dictionnaires et ensembles (`dict.copy()`, `set.copy()`), enseignés au chapitre 7.
- **Doutes** :
  - Aucun : tous les comportements sont sourcés dans la documentation officielle Python (`faq/programming.html`, `library/copy.html`, `library/stdtypes.html`, `library/functions.html`).

## Rédaction

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, une affectation avec `=` ne copie jamais un objet... » | f9 |
| « Une variable est simplement un nom... » | f1 |
| « Comme une liste est modifiable — on dit qu'elle est mutable... » | f2 |
| « Tant que deux noms pointent vers le même objet... » | f3 |
| « Les nombres entiers, tout comme les chaînes de caractères, sont immuables... » | f4 |
| « L'opérateur `is` vérifie l'identité de l'objet... » | f7 |
| « Tu peux aussi observer cette identité avec la fonction intégrée `id()`... » | f8 |
| « La méthode `.copy()` crée une copie superficielle de la liste, exactement comme `prices[:]`... » | f5, f12 |
| « Tu peux aussi écrire `list(prices)`... » | f6 |
| « Une copie superficielle fabrique bien une nouvelle liste externe, mais elle y place des références... » | f10 |
| « Cette fonction construit une nouvelle liste et recopie aussi... » | f11 |
| Contexte Dakar, marché de Sandaga, Fatou, Ibrahima, montants en FCFA | règle de la formation |
