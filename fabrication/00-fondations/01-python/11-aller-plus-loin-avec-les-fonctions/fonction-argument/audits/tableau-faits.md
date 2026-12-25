# Tableau des faits — fonction-argument

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il attache ensuite le nom à cet objet. | `python-doc-controlflow-en` | f1 | A function definition associates the function name with the function object in the current symbol table. The interpreter recognizes the object pointed to by that name as a user-defined function. Other names can also poi… | 40% |
| 2 | Il fait simplement pointer la variable vers la même fonction. | `python-doc-controlflow-en` | f1 | A function definition associates the function name with the function object in the current symbol table. The interpreter recognizes the object pointed to by that name as a user-defined function. Other names can also poi… | 57% |
| 3 | Elles possèdent toutes un paramètre nommé . | `python-doc-sorting-en` | f2 | The list.sort() method and the functions sorted(), min(), max(), heapq.nsmallest(), and heapq.nlargest() have a key parameter to specify a function (or other callable) to be called on each list element prior to making c… | 25% |
| | |  | f3 | The value of the key parameter should be a function (or other callable) that takes a single argument and returns a key to use for sorting purposes. This technique is fast because the key function is called exactly once … | 25% |
| 4 | Par défaut, vaut et Python compare les éléments directement. | `python-doc-builtins-en` | f4 | Has two optional arguments which must be specified as keyword arguments. key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The … | 83% |
| | |  | f7 | Construct an iterator from those elements of iterable for which function is true. | 17% |
| 5 | Il appelle ta fonction *exactement une fois* sur chaque élément pour obtenir sa clé de comparaison. | `python-doc-sorting-en` | f3 | The value of the key parameter should be a function (or other callable) that takes a single argument and returns a key to use for sorting purposes. This technique is fast because the key function is called exactly once … | 67% |
| | |  | f2 | The list.sort() method and the functions sorted(), min(), max(), heapq.nsmallest(), and heapq.nlargest() have a key parameter to specify a function (or other callable) to be called on each list element prior to making c… | 44% |
| 6 | Ensuite, le paramètre doit toujours être passé par son nom. | `python-doc-builtins-en` | f4 | Has two optional arguments which must be specified as keyword arguments. key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The … | 71% |
| | |  | f5 | There are two optional keyword-only arguments. The key argument specifies a one-argument ordering function like that used for list.sort(). The default argument specifies an object to return if the provided iterable is e… | 14% |
| 7 | Si la liste passée est vide et que manque, Python lève une erreur . | `python-doc-builtins-en` | f5 | There are two optional keyword-only arguments. The key argument specifies a one-argument ordering function like that used for list.sort(). The default argument specifies an object to return if the provided iterable is e… | 14% |
| | |  | f6 | Return an iterator that applies function to every item of iterable, yielding the results. | 14% |
| 8 | La fonction applique à chaque élément d'un itérable. | `python-doc-builtins-en` | f6 | Return an iterator that applies function to every item of iterable, yielding the results. | 67% |
| | |  | f5 | There are two optional keyword-only arguments. The key argument specifies a one-argument ordering function like that used for list.sort(). The default argument specifies an object to return if the provided iterable is e… | 50% |
| 9 | La fonction sélectionne les éléments qui réussissent un test. | `python-doc-builtins-en` | f7 | Construct an iterator from those elements of iterable for which function is true. | 60% |
| | |  | f4 | Has two optional arguments which must be specified as keyword arguments. key specifies a function of one argument that is used to extract a comparison key from each element in iterable (for example, key=str.lower). The … | 20% |
| 10 | Une fonction d'un seul argument qui renvoie ou s'appelle un **prédicat** (*predicate*). | `python-doc-functional-en` | f8 | filter(predicate, iter) returns an iterator over all the sequence elements that meet a certain condition, and is similarly duplicated by list comprehensions. A predicate is a function that returns the truth value of som… | 88% |
| | |  | f9 | Two of Python’s built-in functions, map() and filter() duplicate the features of generator expressions: | 0% |
| 11 | Elles renvoient un itérateur, qui calcule chaque valeur au moment où tu la demandes. | `python-doc-builtins-en` | f6 | Return an iterator that applies function to every item of iterable, yielding the results. | 29% |
| | |  | f7 | Construct an iterator from those elements of iterable for which function is true. | 14% |
| 12 | En Python, une compréhension de liste reproduit le même effet que et . | `python-doc-functional-en` | f8 | filter(predicate, iter) returns an iterator over all the sequence elements that meet a certain condition, and is similarly duplicated by list comprehensions. A predicate is a function that returns the truth value of som… | 50% |
| | |  | f9 | Two of Python’s built-in functions, map() and filter() duplicate the features of generator expressions: | 0% |
| 13 | **Cause :** et renvoient un itérateur paresseux, pas une liste construite en mémoire. | `python-doc-builtins-en` | f6 | Return an iterator that applies function to every item of iterable, yielding the results. | 14% |
| | |  | f7 | Construct an iterator from those elements of iterable for which function is true. | 14% |

## Termes en gras absents du glossaire

- fonction d'ordre supérieur
- callback
- prédicat

## Sorties de commande sans date de relevé

- aucune
