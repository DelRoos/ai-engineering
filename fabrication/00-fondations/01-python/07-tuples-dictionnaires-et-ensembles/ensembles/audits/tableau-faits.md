# Tableau des faits — ensembles

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour éliminer les répétitions et tester une présence rapidement, Python propose un autre conteneur : un **ensemble** (*set*). | `python-tutorial-datastructures` | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 27% |
| | |  | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 18% |
| 2 | ### Créer un ensemble et éviter le piège du vide Tu peux créer un ensemble de deux façons. | `python-tutorial-datastructures` | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 38% |
| | |  | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 12% |
| 3 | Quand tu connais déjà les valeurs, tu les places entre accolades, séparées par des virgules : . | `python-tutorial-datastructures` | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 11% |
| | |  | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 0% |
| 4 | Quand tu pars d'une collection existante, tu appelles avec un itérable. | `python-stdtypes` | f5 | Like other collections, sets support x in set, len(set), and for x in set. Being an unordered collection, sets do not record element position or order of insertion. Accordingly, sets do not support indexing, slicing, or… | 14% |
| | |  | f7 | Return a new set or frozenset object whose elements are taken from iterable. The elements of a set must be hashable. To represent sets of sets, the inner sets must be frozenset objects. If iterable is not specified, a n… | 14% |
| 5 | Pour créer un ensemble vide, tu dois écrire . | `python-tutorial-datastructures` | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 60% |
| | |  | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 20% |
| 6 | Si tu écris avec des accolades vides, Python crée un dictionnaire vide, jamais un ensemble. | `python-tutorial-datastructures` | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 56% |
| | |  | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 11% |
| 7 | Il calcule d'abord une empreinte numérique fixe à partir de cet élément : sa **valeur de hachage** (*hash value*). | `python-glossary` | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 42% |
| | |  | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 33% |
| 8 | Cette empreinte sert d'adresse interne pour ranger l'élément. | `python-glossary` | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 17% |
| | |  | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 0% |
| 9 | Python voit que la case est déjà occupée et ignore le doublon. | `python-tutorial-datastructures` | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 0% |
| | |  | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 0% |
| 10 | Comme les éléments sont rangés d'après leur empreinte, l'ensemble ne mémorise ni leur position ni leur ordre d'arrivée. | `python-stdtypes` | f5 | Like other collections, sets support x in set, len(set), and for x in set. Being an unordered collection, sets do not record element position or order of insertion. Accordingly, sets do not support indexing, slicing, or… | 18% |
| | |  | f11 | Remove all elements from the set. | 18% |
| 11 | Dans un ensemble Python, l'ordre d'affichage diffère souvent de l'ordre attendu. | `python-tutorial-datastructures` | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 14% |
| | |  | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 14% |
| 12 | Par conséquent, tu ne peux pas lire un élément par sa position avec ni découper avec un slicing. | `python-stdtypes` | f5 | Like other collections, sets support x in set, len(set), and for x in set. Being an unordered collection, sets do not record element position or order of insertion. Accordingly, sets do not support indexing, slicing, or… | 29% |
| | |  | f8 | Add element elem to the set. | 14% |
| 13 | En revanche, tu peux compter les éléments avec et parcourir l'ensemble avec une boucle . | `python-stdtypes` | f11 | Remove all elements from the set. | 29% |
| | |  | f7 | Return a new set or frozenset object whose elements are taken from iterable. The elements of a set must be hashable. To represent sets of sets, the inner sets must be frozenset objects. If iterable is not specified, a n… | 14% |
| 14 | Sur un ensemble, le test fonctionne autrement grâce à la valeur de hachage. | `python-glossary` | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 43% |
| | |  | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 29% |
| 15 | Python calcule l'empreinte de la valeur cherchée, puis regarde directement à la case correspondante. | `python-glossary` | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 10% |
| | |  | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 10% |
| 16 | Que l'ensemble contienne dix éléments ou dix mille, la réponse arrive très vite. | `python-tutorial-datastructures` | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 11% |
| | |  | f3 | Because sets are unordered, iterating over them or printing them can produce the elements in a different order than you expect. | 11% |
| 17 | ### Ajouter et retirer des éléments Un ensemble est un objet modifiable : tu peux ajouter ou retirer des valeurs après sa création. | `python-stdtypes` | f7 | Return a new set or frozenset object whose elements are taken from iterable. The elements of a set must be hashable. To represent sets of sets, the inner sets must be frozenset objects. If iterable is not specified, a n… | 20% |
| | |  | f6 | The set type is mutable — the contents can be changed using methods like add() and remove(). | 10% |
| 18 | Pour ajouter un élément, tu utilises la méthode . | `python-stdtypes` | f8 | Add element elem to the set. | 50% |
| | |  | f9 | Remove element elem from the set. Raises KeyError if elem is not contained in the set. | 50% |
| 19 | Pour retirer un élément précis, Python offre deux méthodes proches : et . | `python-stdtypes` | f6 | The set type is mutable — the contents can be changed using methods like add() and remove(). | 12% |
| | |  | f8 | Add element elem to the set. | 12% |
| 20 | La méthode supprime l'élément, mais lève une s'il n'existe pas dans l'ensemble. | `python-stdtypes` | f9 | Remove element elem from the set. Raises KeyError if elem is not contained in the set. | 50% |
| | |  | f10 | Remove element elem from the set if it is present. | 38% |
| 21 | La méthode supprime l'élément s'il est là, et ne fait rien s'il est absent. | `python-stdtypes` | f9 | Remove element elem from the set. Raises KeyError if elem is not contained in the set. | 43% |
| | |  | f10 | Remove element elem from the set if it is present. | 43% |
| 22 | Enfin, la méthode vide entièrement l'ensemble. | `python-stdtypes` | f8 | Add element elem to the set. | 40% |
| | |  | f9 | Remove element elem from the set. Raises KeyError if elem is not contained in the set. | 40% |
| 23 | ### Ce qui peut entrer dans un ensemble : la hachabilité Pour ranger un élément par son empreinte, Python exige que cette empreinte ne change jamais tant que l'objet existe. | `python-glossary` | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 21% |
| | |  | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 21% |
| 24 | Un objet qui respecte cette règle et qui sait se comparer à d'autres est dit **hachable** (*hashable*). | `python-glossary` | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 44% |
| | |  | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 11% |
| 25 | Les types immuables courants ( , , , ) sont hachables. | `python-glossary` | f14 | Most of Python’s immutable built-in objects are hashable; mutable containers (such as lists or dictionaries) are not; immutable containers (such as tuples and frozensets) are only hashable if their elements are hashable. | 75% |
| | |  | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 0% |
| 26 | En revanche, une liste ou un dictionnaire peuvent être modifiés sur place. | `python-glossary` | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 14% |
| | |  | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 14% |
| 27 | Comme leur contenu peut changer à tout moment, ils ne sont pas hachables. | `python-glossary` | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 12% |
| | |  | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 12% |
| 28 | Un tuple est immuable, mais il n'est hachable que si tous ses propres éléments sont hachables. | `python-glossary` | f14 | Most of Python’s immutable built-in objects are hashable; mutable containers (such as lists or dictionaries) are not; immutable containers (such as tuples and frozensets) are only hashable if their elements are hashable. | 33% |
| | |  | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 11% |
| 29 | Cette même règle s'applique aux clés d'un dictionnaire. | `python-glossary` | f13 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 33% |
| | |  | f12 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 0% |
| 30 | **Cause :** Un ensemble ne garde pas l'ordre des éléments et ne possède pas d'indices numériques. | `python-stdtypes` | f7 | Return a new set or frozenset object whose elements are taken from iterable. The elements of a set must be hashable. To represent sets of sets, the inner sets must be frozenset objects. If iterable is not specified, a n… | 25% |
| | |  | f11 | Remove all elements from the set. | 12% |
| 31 | **Cause :** Les accolades vides créent un dictionnaire vide, qui ne possède pas de méthode . | `python-tutorial-datastructures` | f2 | Curly braces or the set() function can be used to create sets. Note: to create an empty set you have to use set(), not {}; the latter creates an empty dictionary, a data structure that we discuss in the next section. | 38% |
| | |  | f1 | A set is an unordered collection with no duplicate elements. Basic uses include membership testing and eliminating duplicate entries. | 0% |
| 32 | **Cause :** La méthode lève une erreur dès que l'élément demandé est absent de l'ensemble. | `python-stdtypes` | f9 | Remove element elem from the set. Raises KeyError if elem is not contained in the set. | 44% |
| | |  | f10 | Remove element elem from the set if it is present. | 33% |

## Termes en gras absents du glossaire

- ensemble
- valeur de hachage

## Sorties de commande sans date de relevé

- aucune
