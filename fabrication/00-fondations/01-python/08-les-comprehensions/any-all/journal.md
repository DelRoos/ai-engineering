# Journal de production — 0.1/any-all

## Recherche

- **Décisions** : Utilisation de la documentation officielle Python 3 (`functions.html`, `stdtypes.html`, `tutorial/classes.html`) pour couvrir `any()`, `all()`, la valeur de vérité (*truthiness*) et les expressions génératrices sans crochets.
- **Écarté** : Blogs tiers et forums non primaires. La version française `docs.python.org/fr/3/library/functions.html` a été consultée mais les sections `all()` et `any()` y sont encore en anglais ; la référence anglaise officielle a donc été retenue comme source principale.
- **Doutes** : Aucun.

## Extraction

- **Décisions** : 9 faits extraits (`f1` à `f9`) avec citations mot pour mot vérifiées dans le cache `pages/`.
- **Écarté** : Détails sur `aiter`/`anext` ou les méthodes spéciales `__bool__`/`__len__` en profondeur (hors portée du chapitre 8).
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge Fatou et Ibrahima au marché de Sandaga (gestion de stock et suivi des crédits clients). Analogie du panier de mangues avec sa limite explicite sur l'itérable vide. Introduction progressive : booléens simples -> expressions génératrices sans crochets + dictionnaire `.values()` -> piège des valeurs fausses et de `all([])`.
- **Écarté** : Utilisation d'expressions génératrices imbriquées complexes (réservées au chapitre 12).
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Rédaction en français B1, phrases courtes (<= 20 mots), commentaires Python en français (étape 0), variables en anglais.
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python propose deux fonctions intégrées qui font ce travail en une seule ligne : `any` et `all` » | f1, f3 |
| « Elle parcourt l'itérable élément par élément et renvoie `True` dès qu'un élément est vrai » | f1, f2 |
| « Si aucun élément n'est vrai, elle renvoie `False` » | f1 |
| « Elle parcourt l'itérable élément par élément et renvoie `True` si tous les éléments sont vrais » | f3 |
| « Dès qu'elle rencontre un seul élément faux, elle renvoie `False` » | f4 |
| « Un panier vide ne contient aucune mangue, pourtant `all([])` renvoie `True` en Python » | f3 |
| « `all([])` ne trouve aucun contre-exemple et renvoie `True` / `any([])` renvoie `False` » | f1, f3 |
| « Elles utilisent le mécanisme de court-circuit (*short-circuit*) » | f2, f4 |
| « En Python, n'importe quelle valeur peut être testée comme vraie ou fausse » | f5 |
| « Par défaut, tout objet est considéré comme vrai » | f5 |
| « Quelques valeurs précises font exception : `False`, `None`, `0`, `0.0`, `""`, `()`, `[]`, `{}`, `set()`, `range(0)` » | f6, f7 |
| « Cette syntaxe sans crochets s'appelle une expression génératrice (*generator expression*) » | f8 |
| « Elle utilise donc moins de mémoire qu'une compréhension de liste » | f8 |
| « Quand elle est le seul argument d'une fonction, Python n'exige pas de double parenthèse » | f9 |
| « Sur une liste vide `[]`, `any([])` vaut `False` et `all([])` vaut `True` » | f1, f3 |
