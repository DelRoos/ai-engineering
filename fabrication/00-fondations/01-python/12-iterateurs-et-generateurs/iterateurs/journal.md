# Journal de production — `0.1/iterateurs`

## Plan

- **Décisions** :
  - Centrer la leçon sur la distinction itérable vs itérateur, le duo `iter()` / `next()` (avec `default`), `StopIteration`, le fonctionnement interne de `for`, et l'épuisement en un seul passage.
  - Fil rouge : Ibrahima qui traite les relevés de ventes de Fatou au marché de Sandaga (en-tête à lire à part, puis boucle sur le reste sans `slicing`).
  - Analogie du cahier de comptes (itérable) et du marque-page qui n'avance que dans un sens (itérateur).
- **Écarté** :
  - La création de générateurs avec `yield` (leçon `generateurs`).
  - L'écriture de classes implémentant `__iter__` et `__next__` (leçon `protocole-iteration`, après le chapitre sur les classes).
- **Doutes** :
  - Aucun : tous les faits sont vérifiés dans la documentation officielle Python (tutoriel 9.8, glossaire, fonctions intégrées, exceptions).

## Rédaction

- **Décisions** :
  - Trois exemples progressifs et exécutables : parcours manuel avec `next(it, default)`, lecture d'en-tête suivie d'une boucle `for` sur le même itérateur, et démonstration de l'épuisement sur `zip()`.
  - Deux encadrés `<Erreur>` couvrant `StopIteration`, `TypeError` sur un non-itérable et la deuxième boucle vide.
  - Schéma SVG sobre (`360 × 230`, 6 éléments principaux, texte >= 14 px).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La première est un itérable (iterable) : c'est un objet capable de fournir ses éléments un par un » | f5 |
| « les listes (list), les chaînes de caractères (str), les tuples (tuple), les dictionnaires (dict)... » | f5 |
| « Python commence par demander un outil de suivi à cette liste en appelant la fonction intégrée iter() » | f1 |
| « Cet appel crée un nouvel objet appelé un itérateur (iterator) » | f6 |
| « L'itérateur représente un flux de données avec une position courante » | f8 |
| « Si tu passes à iter() un objet qui ne sait pas être parcouru, comme un nombre entier (int), Python lève une exception TypeError » | f11 |
| « tu peux lui demander le prochain élément grâce à la fonction intégrée next() » | f4 |
| « next(it) appelle en interne la méthode spéciale __next__() de l'itérateur » | f2, f12 |
| « Il lève alors une exception nommée StopIteration pour signaler la fin du flux » | f13 |
| « tout nouvel appel à next() lèvera de nouveau StopIteration » | f8 |
| « la fonction next() accepte un deuxième argument optionnel : une valeur par défaut » | f12 |
| « Python appelle iter() sur ton itérable et range l'itérateur obtenu dans une variable interne cachée » | f7 |
| « À chaque tour, il appelle next() sur cet itérateur... » | f1, f4 |
| « Dès que next() lève StopIteration, la boucle for attrape le signal et se termine proprement » | f3 |
| « Un conteneur comme une liste fabrique un itérateur tout neuf à chaque appel à iter() ou à chaque boucle for » | f10 |
| « un itérateur est prévu pour un seul parcours » | f6 |
| « Tout itérateur possède aussi une méthode __iter__() qui le renvoie lui-même » | f9 |
| « si tu parcours deux fois le même itérateur, la seconde boucle for appelle iter(it), récupère le même itérateur déjà vidé... » | f10 |
