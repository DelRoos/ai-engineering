# Journal de fabrication — `0.1/statistics`

## Plan

- **Décisions** : ancrer la leçon à Abidjan avec Aminata et Koffi (montants de commandes en FCFA, modes de paiement). Couvrir toutes les notions demandées par la fiche et le contexte : types supportés, `mean()` vs `median()` face aux valeurs extrêmes, `mode()` vs `multimode()` (y compris sur du texte et sur série vide), `stdev()` (échantillon `N - 1`) vs `pstdev()` (population `N`), `quantiles()` (`n=4` quartiles, `method='exclusive'` vs `'inclusive'`), et gestion de `StatisticsError` sur séries vides ou trop courtes.
- **Écarté** : `fmean()`, `geometric_mean()`, `harmonic_mean()`, `variance()`, `pvariance()`, `covariance()`, `correlation()`, `linear_regression()`, `kde()`, `NormalDist` (hors portée de cette leçon d'introduction en étape 0).
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur la documentation officielle Python 3 (`library/statistics.html`).

## Rédaction

- **Structure** : problème d'Aminata à Abidjan → données acceptées → `mean()` vs `median()` + analogie de la file triée → `mode()` et `multimode()` → schéma SVG → Exemple 1 → `stdev()` vs `pstdev()` → `quantiles()` → `StatisticsError` → Exemple 2 → 2 `<Erreur>` → 2 `<MiniExercice>` → À retenir.
- **Écarté** : calcul manuel de l'écart-type avec formules algébriques lourdes (l'objectif est de choisir et utiliser les fonctions de `statistics` et de comprendre la différence entre échantillon et population).
- **Doutes** : vérifier le nombre exact de mots de prose (1 200 à 2 000 mots), la longueur des phrases (<= 20 mots) et les sorties exactes avec `contenu.py --executer`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le module `statistics` calcule des indicateurs mathématiques sur des données numériques réelles. » | f1 |
| « Sauf mention contraire, ses fonctions acceptent les entiers (`int`), les nombres à virgule (`float`), les décimaux exacts (`Decimal`) et les fractions (`Fraction`). » | f2 |
| « Tu peux leur passer une liste, un tuple ou n'importe quel **itérable** (*iterable*), sans avoir besoin de trier les valeurs avant l'appel. » | f3 |
| « Évite cependant de mélanger des types différents dans une même liste, car le résultat n'est pas garanti. » | f2 |
| « En cas de données manquantes notées `NaN`, retire-les avant d'appeler les fonctions qui trient ou comptent les valeurs. » | f6 |
| « La fonction `mean(data)` calcule la moyenne arithmétique d'une série. » | f3 |
| « Elle additionne toutes les valeurs puis divise le total par le nombre d'éléments. » | f3 |
| « C'est l'indicateur le plus connu, mais il reste très sensible aux valeurs extrêmes. » | f5 |
| « Pour obtenir une valeur vraiment typique malgré des montants extrêmes, utilise la **médiane** (*median*), qui représente le centre d'une série triée. » | f6 |
| « Si la série contient un nombre impair de valeurs, `median()` renvoie exactement l'élément central. » | f7 |
| « Si le nombre de valeurs est pair, elle renvoie la moyenne des deux valeurs du milieu. » | f7 |
| « La fonction `mode(data)` renvoie la valeur la plus fréquente dans des données discrètes ou nominales. » | f8 |
| « C'est d'ailleurs la seule fonction du module `statistics` qui fonctionne aussi sur du texte ou d'autres données non numériques, tant qu'elles sont hachables. » | f10 |
| « Depuis Python 3.8, `mode()` renvoie simplement la première valeur rencontrée dans la liste. » | f9 |
| « Si tu veux obtenir toutes les valeurs ex aequo, appelle plutôt `multimode(data)`. » | f11 |
| « Cette fonction renvoie une liste contenant tous les modes dans leur ordre d'apparition. » | f11 |
| « Elle a un autre avantage pratique : sur une liste vide, `multimode()` renvoie une liste vide `[]` sans planter. » | f11 |
| « Pour mesurer à quel point les valeurs s'éloignent de la moyenne, on calcule l'**écart-type** (*standard deviation*). » | f12 |
| « Le module `statistics` propose deux fonctions proches pour ce calcul : `stdev(data)` et `pstdev(data)`. » | f12, f14 |
| « Utilise `stdev(data)` quand ta liste est un échantillon prélevé dans un ensemble plus grand… » | f12 |
| « Utilise `pstdev(data)` quand ta liste contient l'intégralité de la population étudiée… » | f14 |
| « Comme `stdev()` divise par `N - 1`, elle exige au moins deux valeurs et lève une erreur s'il n'y en a qu'une. » | f13 |
| « De son côté, `pstdev()` accepte une liste d'au moins un élément. » | f15 |
| « La fonction `quantiles(data, *, n=4, method="exclusive")` répond exactement à ce besoin. » | f16 |
| « La fonction renvoie une liste de `n - 1` points de coupure. » | f16 |
| « Par défaut, `n` vaut `4`, ce qui donne les trois quartiles (25 %, 50 % et 75 %). » | f17 |
| « Tu peux aussi passer `n=10` pour les déciles ou `n=100` pour les centiles. » | f17 |
| « `method="exclusive"` (par défaut) convient à un échantillon… » | f19 |
| « `method="inclusive"` convient à une population complète ou à un échantillon qui inclut déjà le minimum et le maximum possibles. » | f20 |
| « Presque toutes les fonctions du module (`mean()`, `median()`, `mode()`, `pstdev()`, `quantiles()`) lèvent alors l'exception `StatisticsError`. » | f4, f9, f15, f18 |
| « Pour `stdev()`, l'erreur survient dès qu'il y a moins de deux valeurs. » | f13 |
| « `StatisticsError` est une sous-classe de `ValueError` propre au module `statistics`. » | f21 |
| « Elle survient aussi si tu passes `n` inférieur à `1` dans `quantiles()`. » | f17 |
| « Depuis Python 3.13, `quantiles()` ne lève plus d'erreur pour une liste d'un seul élément, mais plante toujours sur une liste vide. » | f18 |
