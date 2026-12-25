# Tableau des faits — enumerate-zip

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | La première ajoute un numéro de position à chaque élément d'une liste. | `python-tutorial-datastructures` | f3 | When looping through a sequence, the position index and corresponding value can be retrieved at the same time using the enumerate() function. | 25% |
| | |  | f9 | To loop over two or more sequences at the same time, the entries can be paired with the zip() function. | 0% |
| 2 | La seconde associe plusieurs listes élément par élément pour les parcourir en parallèle. | `python-tutorial-datastructures` | f9 | To loop over two or more sequences at the same time, the entries can be paired with the zip() function. | 29% |
| | |  | f3 | When looping through a sequence, the position index and corresponding value can be retrieved at the same time using the enumerate() function. | 0% |
| 3 | ### Numéroter chaque élément avec enumerate La fonction **enumerate** prend un objet parcourable (comme une liste) et associe un compteur à chacun de ses éléments. | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 21% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 21% |
| 4 | Elle ne renvoie pas directement une liste, mais un objet spécial qui produit les paires au fil de la boucle. | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 20% |
| | |  | f4 | Iterate over several iterables in parallel, producing tuples with an item from each one. | 10% |
| 5 | Chaque paire est un **tuple**, c'est-à-dire une suite de valeurs groupées entre parenthèses et non modifiable. | `python-functions` | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 25% |
| | |  | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 0% |
| 6 | Par défaut, ce compteur démarre à , comme les indices d'une liste. | `python-functions` | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 29% |
| | |  | f6 | By default, zip() stops when the shortest iterable is exhausted. It will ignore the remaining items in the longer iterables, cutting off the result to the length of the shortest iterable: | 14% |
| 7 | La fonction accepte n'importe quel objet parcourable : une liste, une chaîne de caractères ou un . | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 22% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 0% |
| 8 | Elle calcule la paire suivante uniquement au moment où la boucle la demande. | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 14% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 14% |
| 9 | Heureusement, accepte un second paramètre nommé . | `python-functions` | f8 | Changed in version 3.10: Added the strict argument. | 20% |
| | |  | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 0% |
| 10 | Si tu passes , la numérotation commence à pour l'affichage. | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 0% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 0% |
| 11 | En Python, génère chaque numéro à la volée, un tour après l'autre. | `python-functions` | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 25% |
| | |  | f7 | Unlike the default behavior, it raises a ValueError if one iterable is exhausted before the others: | 12% |
| 12 | Elle prend deux listes (ou plus) et les parcourt en parallèle, élément par élément. | `python-functions` | f4 | Iterate over several iterables in parallel, producing tuples with an item from each one. | 50% |
| | |  | f5 | zip() is lazy: The elements won’t be processed until the iterable is iterated on, e.g. by a for loop or by wrapping in a list. | 17% |
| 13 | Au deuxième tour, elle prend le deuxième élément de chaque liste, et ainsi de suite. | `python-functions` | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 25% |
| | |  | f4 | Iterate over several iterables in parallel, producing tuples with an item from each one. | 12% |
| 14 | Comme , est paresseux : il ne fabrique pas toute une nouvelle liste d'un coup. | `python-functions` | f5 | zip() is lazy: The elements won’t be processed until the iterable is iterated on, e.g. by a for loop or by wrapping in a list. | 12% |
| | |  | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 0% |
| 15 | Il prépare chaque tuple seulement quand la boucle passe au tour suivant. | `python-functions` | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 33% |
| | |  | f5 | zip() is lazy: The elements won’t be processed until the iterable is iterated on, e.g. by a for loop or by wrapping in a list. | 11% |
| 16 | Si tu veux voir tout le contenu d'un coup, tu peux l'envelopper dans . | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 0% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 0% |
| 17 | La boucle s'arrête aussitôt et n'affiche rien, car la liste la plus courte contient zéro élément. | `python-functions` | f4 | Iterate over several iterables in parallel, producing tuples with an item from each one. | 9% |
| | |  | f5 | zip() is lazy: The elements won’t be processed until the iterable is iterated on, e.g. by a for loop or by wrapping in a list. | 9% |
| 18 | Il s'arrête dès que la liste la plus courte est terminée et ignore le reste. | `python-functions` | f6 | By default, zip() stops when the shortest iterable is exhausted. It will ignore the remaining items in the longer iterables, cutting off the result to the length of the shortest iterable: | 43% |
| | |  | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 0% |
| 19 | Depuis Python 3.10, possède un paramètre nommé . | `python-functions` | f8 | Changed in version 3.10: Added the strict argument. | 40% |
| | |  | f7 | Unlike the default behavior, it raises a ValueError if one iterable is exhausted before the others: | 20% |
| 20 | Par défaut, il vaut . | `python-functions` | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 50% |
| | |  | f6 | By default, zip() stops when the shortest iterable is exhausted. It will ignore the remaining items in the longer iterables, cutting off the result to the length of the shortest iterable: | 50% |
| 21 | Dès qu'une liste se termine avant une autre, Python lève une erreur . | `python-functions` | f7 | Unlike the default behavior, it raises a ValueError if one iterable is exhausted before the others: | 44% |
| | |  | f6 | By default, zip() stops when the shortest iterable is exhausted. It will ignore the remaining items in the longer iterables, cutting off the result to the length of the shortest iterable: | 11% |
| 22 | Par défaut, s'arrête dès qu'il atteint la fin de la liste la plus courte et ignore le surplus. | `python-functions` | f6 | By default, zip() stops when the shortest iterable is exhausted. It will ignore the remaining items in the longer iterables, cutting off the result to the length of the shortest iterable: | 40% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 10% |
| 23 | **Cause :** et préparent les paires à la demande. | `python-functions` | f1 | Return an enumerate object. iterable must be a sequence, an iterator, or some other object which supports iteration. | 25% |
| | |  | f2 | The __next__() method of the iterator returned by enumerate() returns a tuple containing a count (from start which defaults to 0) and the values obtained from iterating over iterable. | 0% |

## Termes en gras absents du glossaire

- enumerate
- tuple

## Sorties de commande sans date de relevé

- aucune
