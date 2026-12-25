# Tableau des faits — operations-ensembles

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | L'**union** (*union*) se calcule avec l'opérateur ou la méthode . | `python-stdtypes` | f7 | Test whether every element in the set is in other. | 50% |
| | |  | f9 | Test whether every element in other is in the set. | 50% |
| 2 | Le résultat est un nouvel ensemble qui contient chaque élément présent dans au moins un des deux ensembles. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 40% |
| | |  | f6 | Return True if the set has no elements in common with other. Sets are disjoint if and only if their intersection is the empty set. | 30% |
| 3 | L'**intersection** (*intersection*) s'obtient avec l'opérateur ou la méthode . | `python-stdtypes` | f6 | Return True if the set has no elements in common with other. Sets are disjoint if and only if their intersection is the empty set. | 50% |
| | |  | f7 | Test whether every element in the set is in other. | 50% |
| 4 | Seuls les éléments présents dans les deux ensembles à la fois sont conservés. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 57% |
| | |  | f3 | Return a new set with elements in the set that are not in the others. | 29% |
| 5 | La différence se calcule avec l'opérateur ou la méthode . | `python-stdtypes` | f7 | Test whether every element in the set is in other. | 50% |
| | |  | f9 | Test whether every element in other is in the set. | 50% |
| 6 | L'ordre compte ici : garde ce qui est dans et absent de . | `python-stdtypes` | f13 | A set object is an unordered collection of distinct hashable objects. | 20% |
| | |  | f1 | Return a new set with elements from the set and all others. | 0% |
| 7 | La **différence symétrique** (*symmetric difference*) utilise ou . | `python-stdtypes` | f3 | Return a new set with elements in the set that are not in the others. | 40% |
| | |  | f4 | Return a new set with elements in either the set or other but not both. | 40% |
| 8 | Elle garde les saveurs vendues dans un seul stand, mais pas dans les deux. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 29% |
| | |  | f3 | Return a new set with elements in the set that are not in the others. | 14% |
| 9 | En Python, un ensemble supprime tout doublon et ne garde aucun ordre garanti à l'affichage. | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 10% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 10% |
| 10 | En Python, un ensemble supprime tout doublon et ne garde aucun ordre garanti à l'affichage. | `python-tutorial-datastructures` | f14 | Because sets are unordered, iterating over them or printing them can produce the elements in a different order than you expect. | 10% |
| 11 | Les méthodes , et combinent aussi plus de deux ensembles à la fois. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 33% |
| | |  | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 33% |
| 12 | Il en va de même pour les opérateurs , et . | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 50% |
| | |  | f1 | Return a new set with elements from the set and all others. | 0% |
| 13 | Les opérateurs ( , , , ) exigent que les deux côtés soient des ensembles ( ). | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 50% |
| | |  | f4 | Return a new set with elements in either the set or other but not both. | 33% |
| 14 | Cette règle évite des erreurs silencieuses, par exemple croiser par inadvertance un ensemble avec une chaîne de caractères. | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 10% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 10% |
| 15 | Elles acceptent n'importe quel **itérable** (*iterable*, comme une liste, un tuple ou une chaîne) en argument. | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 70% |
| | |  | f12 | Note, the non-operator versions of the update(), intersection_update(), difference_update(), and symmetric_difference_update() methods will accept any iterable as an argument. | 60% |
| 16 | Python parcourt alors cet argument automatiquement pour calculer un nouvel ensemble. | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 22% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 22% |
| 17 | Pour vérifier si chaque élément de appartient à , utilise ou . | `python-stdtypes` | f7 | Test whether every element in the set is in other. | 60% |
| | |  | f9 | Test whether every element in other is in the set. | 60% |
| 18 | L'opérateur strict vérifie en plus que est différent de : possède au moins un élément de plus. | `python-stdtypes` | f8 | Test whether the set is a proper subset of other, that is, set <= other and set != other. | 43% |
| | |  | f10 | Test whether the set is a proper superset of other, that is, set >= other and set != other. | 43% |
| 19 | Dans l'autre sens, ou teste si contient tous les éléments de . | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 33% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 33% |
| 20 | L'opérateur strict vérifie que contient avec au moins un élément de plus. | `python-stdtypes` | f10 | Test whether the set is a proper superset of other, that is, set >= other and set != other. | 50% |
| | |  | f7 | Test whether every element in the set is in other. | 33% |
| 21 | Les méthodes et acceptent tout itérable. | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 75% |
| | |  | f12 | Note, the non-operator versions of the update(), intersection_update(), difference_update(), and symmetric_difference_update() methods will accept any iterable as an argument. | 75% |
| 22 | Au contraire, , , et exigent deux ensembles. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 50% |
| | |  | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 50% |
| 23 | Pour savoir si deux ensembles n'ont aucun élément en commun, utilise . | `python-stdtypes` | f6 | Return True if the set has no elements in common with other. Sets are disjoint if and only if their intersection is the empty set. | 75% |
| | |  | f4 | Return a new set with elements in either the set or other but not both. | 25% |
| 24 | Cette méthode renvoie uniquement si leur intersection est vide. | `python-stdtypes` | f6 | Return True if the set has no elements in common with other. Sets are disjoint if and only if their intersection is the empty set. | 67% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 50% |
| 25 | Attention à un piège classique : comparer des ensembles avec et ne fonctionne pas comme comparer des nombres. | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 25% |
| | |  | f4 | Return a new set with elements in either the set or other but not both. | 12% |
| 26 | Dans ce cas, , et renvoient tous . | `python-stdtypes` | f11 | The subset and equality comparisons do not generalize to a total ordering function. For example, any two nonempty disjoint sets are not equal and are not subsets of each other, so all of the following return False: a<b,… | 67% |
| | |  | f1 | Return a new set with elements from the set and all others. | 33% |
| 27 | Python propose quatre opérateurs d'affectation augmentée qui modifient l'ensemble directement en mémoire : - (ou ) ajoute tous les éléments de dans . | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 23% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 23% |
| 28 | - (ou ) ne garde dans que les éléments communs avec . | `python-stdtypes` | f2 | Return a new set with elements common to the set and all others. | 67% |
| | |  | f1 | Return a new set with elements from the set and all others. | 33% |
| 29 | - (ou ) retire de tous les éléments présents dans . | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 50% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 50% |
| 30 | - (ou ) garde dans uniquement les éléments présents dans un seul des deux ensembles. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 57% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 29% |
| 31 | Comme pour les méthodes précédentes, , , et acceptent n'importe quel itérable en argument. | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 88% |
| | |  | f12 | Note, the non-operator versions of the update(), intersection_update(), difference_update(), and symmetric_difference_update() methods will accept any iterable as an argument. | 75% |
| 32 | Les opérateurs , , et s'utilisent avec un ensemble à droite. | `python-stdtypes` | f1 | Return a new set with elements from the set and all others. | 25% |
| | |  | f2 | Return a new set with elements common to the set and all others. | 25% |
| 33 | Les opérateurs exigent des ensembles des deux côtés. | `python-stdtypes` | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 60% |
| | |  | f4 | Return a new set with elements in either the set or other but not both. | 40% |
| 34 | De plus, et testent l'inclusion stricte, jamais la taille des ensembles. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 17% |
| | |  | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 17% |
| 35 | Deux ensembles séparés comme et ne sont ni inférieurs ni supérieurs l'un à l'autre. | `python-stdtypes` | f4 | Return a new set with elements in either the set or other but not both. | 50% |
| | |  | f5 | Note, the non-operator versions of union(), intersection(), difference(), symmetric_difference(), issubset(), and issuperset() methods will accept any iterable as an argument. In contrast, their operator based counterpa… | 25% |

## Termes en gras absents du glossaire

- union
- intersection
- différence symétrique

## Sorties de commande sans date de relevé

- aucune
