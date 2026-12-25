# Journal de production — 0.1/resumer-liste

## Plan

- **Décisions** :
  - Fil rouge poursuivi à Dakar (marché de Sandaga) avec Fatou et Ibrahima, et un mini-exercice à Saint-Louis avec Moussa.
  - Aucune notion des chapitres suivants utilisée : pas de `def`, pas de `try/except`, pas de compréhension de liste, pas de `sorted(..., key=...)`.
  - Trois exemples progressifs : bilan hebdomadaire complet (`len`, `min`, `max`, `sum`, moyenne), gestion sécurisée d'une liste vide (`default=0`, `if count > 0:`, `start=cash_float`), et piège des types mélangés (`TypeError` + rappel de `"".join()`).
- **Écarté** :
  - L'argument `key=` de `min()` et `max()` (qui demande une fonction ou `lambda`, vus aux chapitres 10 et 11).
  - `statistics.mean()` (vu au chapitre 18 « La bibliothèque standard »).
- **Doutes** : aucun.

## Rédaction

- **Décisions** :
  - Analogie de la fiche récapitulative en bas du cahier de comptes d'Ibrahima, avec sa limite explicite (sur papier, une colonne vide reste blanche ; en Python, `min([])` et `max([])` lèvent `ValueError` sans `default=`).
  - Schéma SVG `assets/resumer-liste-schema.svg` (`viewBox="0 0 360 320"`, police >= 14 px, palette neutre/pastel à fort contraste).
  - Deux nouveaux termes introduits en catégorie B : `fonction intégrée` (*built-in function*) et `valeur par défaut` (*default value*).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La fonction len() (de l'anglais length, longueur) compte le nombre d'éléments d'une séquence ou d'une collection. » | f1 |
| « Elle accepte une liste, une chaîne de caractères, un range(), mais aussi d'autres conteneurs que tu verras bientôt. » | f1 |
| « La fonction min() parcourt un itérable et renvoie sa plus petite valeur. À l'inverse, max() renvoie sa plus grande valeur. » | f2, f3 |
| « Si plusieurs éléments sont ex aequo pour la plus petite ou la plus grande valeur, Python renvoie le premier rencontré. » | f5 |
| « Tu peux aussi passer plusieurs arguments séparés par des virgules, comme min(12000, 8500, 15000). » | f2 |
| « Il lève une erreur ValueError. » | f4 |
| « Pour éviter ce plantage, utilise l'argument nommé default. » | f4 |
| « La fonction sum() additionne les éléments d'un itérable de gauche à droite et renvoie le total. » | f6 |
| « Elle part d'une valeur initiale appelée start, qui vaut 0 par défaut. » | f6 |
| « Tu peux changer ce point de départ avec le second argument start. » | f6 |
| « Pour que min() et max() comparent deux éléments, la comparaison doit avoir un sens. » | f9 |
| « Il lève alors une exception TypeError. » | f9 |
| « De son côté, sum() est prévue pour des nombres. Elle refuse explicitement d'additionner des chaînes de caractères, et start ne peut pas non plus être une chaîne. » | f7 |
| « Pour coller plusieurs textes bout à bout, la méthode recommandée par Python est "".join(liste). » | f8 |
