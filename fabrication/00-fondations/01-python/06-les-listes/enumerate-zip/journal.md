# Journal de production — 0.1/enumerate-zip

## Plan

- **Décisions** :
  - Regrouper `enumerate()` et `zip()` autour du fil rouge de Fatou et Ibrahima au marché de Sandaga (préparation d'un ticket numéroté et calcul des recettes par produit).
  - Introduire le paramètre `strict=True` de `zip()` dès ce module (Python 3.11+ est la cible de la formation).
  - Expliquer brièvement le déballage d'une paire (`for index, product in enumerate(...)`) car le chapitre 7 (`unpacking`) n'a pas encore été vu.
- **Écarté** :
  - `itertools.zip_longest()` (hors scope, vu au chapitre 9) et l'astuce de dézippage `zip(*pairs)` (trop avancée pour ce chapitre).
- **Doutes** :
  - Aucun : toutes les signatures et comportements (`start=0`, troncature par défaut, `strict=True`, `ValueError`, évaluation paresseuse) sont vérifiés dans la documentation officielle Python.

## Rédaction

- **Analogies** : cahier de caisse numéroté pour `enumerate()`, fermeture éclair pour `zip()` (avec limite sur la troncature silencieuse).
- **Schéma** : `assets/enumerate-zip-schema.svg` (`viewBox="0 0 360 270"`, police >= 14 px) comparant `enumerate(products)` et `zip(products, prices)` avec troncature.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La première ajoute un numéro de position à chaque élément d'une liste… » | f3 |
| « La seconde associe plusieurs listes élément par élément pour les parcourir en parallèle… » | f9 |
| « La fonction enumerate prend un objet parcourable (comme une liste) et associe un compteur à chacun de ses éléments… » | f1 |
| « Elle ne renvoie pas directement une liste, mais un objet spécial qui produit les paires au fil de la boucle… » | f1, f2 |
| « Chaque paire est un tuple, c'est-à-dire une suite de valeurs groupées entre parenthèses et non modifiable… » | f2 |
| « Par défaut, ce compteur démarre à 0, comme les indices d'une liste… » | f2 |
| « Heureusement, enumerate accepte un second paramètre nommé start… » | f2 |
| « Si tu passes start=1, la numérotation commence à 1 pour l'affichage… » | f2 |
| « En Python, enumerate calcule le numéro suivant uniquement au moment où la boucle le demande… » | f2 |
| « Elle prend deux listes (ou plus) et les parcourt en parallèle, élément par élément… » | f4 |
| « Comme enumerate, zip est paresseux : il ne fabrique pas toute une nouvelle liste d'un coup… » | f5 |
| « Il prépare chaque paire seulement quand la boucle for passe au tour suivant… » | f5 |
| « Si tu veux voir tout le contenu d'un coup pour vérifier, tu peux l'envelopper dans list(zip(...))… » | f5 |
| « En Python, par défaut, zip est silencieux : il s'arrête dès que la liste la plus courte est terminée et ignore le reste… » | f6 |
| « Depuis Python 3.10, zip possède un paramètre nommé strict… » | f8 |
| « Par défaut, il vaut False… » | f4, f6 |
| « Dès qu'une liste se termine avant une autre, Python lève une erreur ValueError… » | f7 |
