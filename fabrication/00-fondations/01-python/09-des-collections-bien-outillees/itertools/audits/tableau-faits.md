# Tableau des faits — itertools

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Une boîte à outils d'itérateurs Python propose le module dans sa bibliothèque standard. | `python-itertools-doc` | f1 | The module standardizes a core set of fast, memory efficient tools that are useful by themselves or in combination. | 25% |
| | |  | f2 | The following functions all construct and return iterators. | 12% |
| 2 | Elles renvoient un **itérateur** (*iterator*), un objet qui produit les éléments un par un à la demande. | `python-itertools-doc` | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 43% |
| | |  | f7 | If the input is an iterator, then fully consuming the islice advances the input iterator by max(start, stop) steps regardless of the step value. | 29% |
| 3 | Elle parcourt d'abord le premier jusqu'à épuisement. | `python-itertools-doc` | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 60% |
| | |  | f13 | If stop is None, iteration continues until the input is exhausted, if at all. Otherwise, it stops at the specified position. | 40% |
| 4 | Cette variante attend un seul argument contenant les sous-listes. | `python-itertools-doc` | f4 | Alternate constructor for chain(). Gets chained inputs from a single iterable argument that is evaluated lazily. | 29% |
| | |  | f10 | To compute the product of an iterable with itself, specify the number of repetitions with the optional repeat keyword argument. | 14% |
| 5 | La fonction prend le relais pour extraire une tranche d'un itérable ou d'un itérateur. | `python-itertools-doc` | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 25% |
| | |  | f10 | To compute the product of an iterable with itself, specify the number of repetitions with the optional repeat keyword argument. | 25% |
| 6 | Si vaut ou , le parcours commence au tout début. | `python-itertools-doc` | f6 | If start is zero or None, iteration starts at zero. Otherwise, elements from the iterable are skipped until start is reached. | 60% |
| | |  | f13 | If stop is None, iteration continues until the input is exhausted, if at all. Otherwise, it stops at the specified position. | 20% |
| 7 | Si vaut , la lecture continue jusqu'à épuiser l'itérable. | `python-itertools-doc` | f13 | If stop is None, iteration continues until the input is exhausted, if at all. Otherwise, it stops at the specified position. | 50% |
| | |  | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 33% |
| 8 | La fonction refuse les nombres négatifs pour , ou . | `python-itertools-doc` | f1 | The module standardizes a core set of fast, memory efficient tools that are useful by themselves or in combination. | 0% |
| | |  | f2 | The following functions all construct and return iterators. | 0% |
| 9 | De plus, si tu consommes entièrement sur un itérateur, celui-ci avance de pas. | `python-itertools-doc` | f7 | If the input is an iterator, then fully consuming the islice advances the input iterator by max(start, stop) steps regardless of the step value. | 40% |
| | |  | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 20% |
| 10 | La fonction remplace avantageusement deux boucles imbriquées. | `python-itertools-doc` | f8 | Roughly equivalent to nested for-loops in a generator expression. | 33% |
| | |  | f14 | The nested loops cycle like an odometer with the rightmost element advancing on every iteration. | 33% |
| 11 | L'élément le plus à droite avance en premier, comme les chiffres d'un compteur kilométrique. | `python-itertools-doc` | f14 | The nested loops cycle like an odometer with the rightmost element advancing on every iteration. | 67% |
| | |  | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 11% |
| 12 | Tu peux aussi passer une seule liste avec pour la croiser avec elle-même. | `python-itertools-doc` | f10 | To compute the product of an iterable with itself, specify the number of repetitions with the optional repeat keyword argument. | 14% |
| | |  | f1 | The module standardizes a core set of fast, memory efficient tools that are useful by themselves or in combination. | 0% |
| 13 | Elle consomme donc entièrement les itérables d'entrée et les garde en mémoire avant de démarrer. | `python-itertools-doc` | f9 | Before product() runs, it completely consumes the input iterables, keeping pools of values in memory to generate the products. Accordingly, it is only useful with finite inputs. | 78% |
| | |  | f7 | If the input is an iterator, then fully consuming the islice advances the input iterator by max(start, stop) steps regardless of the step value. | 22% |
| 14 | C'est le rôle de . | `python-itertools-doc` | f1 | The module standardizes a core set of fast, memory efficient tools that are useful by themselves or in combination. | 0% |
| | |  | f2 | The following functions all construct and return iterators. | 0% |
| 15 | Les combinaisons sortent dans l'ordre d'origine de la liste d'entrée. | `python-itertools-doc` | f15 | The combination tuples are emitted in lexicographic order according to the order of the input iterable. | 33% |
| | |  | f7 | If the input is an iterator, then fully consuming the islice advances the input iterator by max(start, stop) steps regardless of the step value. | 17% |
| 16 | Note qu'elle distingue les éléments par leur position dans la liste, pas par leur valeur. | `python-itertools-doc` | f12 | Elements are treated as unique based on their position, not on their value. If the input elements are unique, there will be no repeated values within each combination. | 50% |
| | |  | f3 | Make an iterator that returns elements from the first iterable until it is exhausted, then proceeds to the next iterable, until all of the iterables are exhausted. | 12% |
| 17 | **Cause :** Contrairement au slicing sur une liste, ne permet pas de compter depuis la fin avec un nombre négatif. | `python-itertools-doc` | f4 | Alternate constructor for chain(). Gets chained inputs from a single iterable argument that is evaluated lazily. | 10% |
| | |  | f5 | Works like sequence slicing but does not support negative values for start, stop, or step. | 10% |

## Termes en gras absents du glossaire

- itérateur
- évaluation paresseuse
- produit cartésien

## Sorties de commande sans date de relevé

- aucune
