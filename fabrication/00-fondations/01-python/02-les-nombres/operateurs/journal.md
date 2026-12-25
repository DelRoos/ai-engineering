# Journal de production — 0.1 / operateurs

## Plan

- **Décisions** : centrer la leçon sur les trois opérateurs `//`, `%` et `**` (avec `/` en contraste pour montrer pourquoi `//` existe). Fil rouge : Moussa à Abidjan qui emballe des bouteilles de jus de gingembre par cartons de 6.
- **Écarté** : `divmod()` et `pow()` (qui introduisent les tuples ou des appels de fonction supplémentaires alors que les tuples ne sont vus qu'au chapitre 7) ; la priorité complète des opérateurs (traitée dans la leçon suivante `priorite-operateurs`).
- **Doutes** : aucun.

## Rédaction

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, la division classique `/` renvoie toujours un nombre à virgule flottante (`float`). » | f1 |
| « Elle calcule le quotient entier d'une division. » | f2 |
| « Si les deux opérandes sont des entiers (`int`), le résultat est un `int`. » | f4 |
| « Si les opérandes sont des flottants (`float`), le résultat reste un `float`. » | f4 |
| « Python convertit d'abord l'entier en `float` avant de faire le calcul. » | f8 |
| « En Python, le résultat de `//` est toujours arrondi vers moins l'infini. » | f5 |
| « Ainsi, `(-1) // 2` donne `-1`, et non `0`. » | f5 |
| « De même, `1 // (-2)` donne `-1`, et `(-1) // (-2)` donne `0`. » | f5 |
| « L'opérateur `%`, appelé **modulo** (*modulo*), calcule le reste de la division entière. » | f2 |
| « Comme pour `//`, la présence d'un `float` produit un résultat de type `float`. » | f8 |
| « En Python, on utilise deux étoiles collées : l'opérateur `**`. » | f3 |
| « Enfin, par convention, Python définit `0 ** 0` égal à `1`. » | f6 |
| « Sinon, Python s'arrête aussitôt et lève une exception **ZeroDivisionError**. » | f7 |
| « C'est un opérateur bit à bit (OU exclusif) qui compare les bits de deux entiers. » | f9 |
