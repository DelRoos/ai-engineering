# Tableau des faits — types-avances

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Depuis Python 3.9, les collections intégrées acceptent des crochets pour décrire le type de leurs éléments. | `pep-585` | f4 | This PEP proposes to enable support for the generics syntax in all standard collections currently available in the typing module. | 20% |
| 2 | On appelle cette forme un **alias générique** (*generic alias*). | `python-doc-stdtypes-en` | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 40% |
| | |  | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 0% |
| 3 | Pour une liste de prix entiers en FCFA, tu écris . | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 0% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 0% |
| 4 | Pour un ensemble de noms de produits sans doublon, tu écris . | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 0% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 0% |
| 5 | Il peut alors te proposer les bonnes opérations et repérer une erreur avant même le lancement du script. | `python-doc-typing-en` | f6 | To denote a tuple which could be of any length, and in which all elements are of the same type T, use the literal ellipsis ...: tuple[T, ...]. To denote an empty tuple, use tuple[()]. | 9% |
| | |  | f9 | Optional[X] is equivalent to X \| None (or Union[X, None]). | 9% |
| 6 | La règle pour et est simple : ils n'acceptent qu'un seul type entre crochets. | `python-doc-typing-en` | f2 | list only accepts one type argument, so a type checker would emit an error on the y assignment above. | 50% |
| | |  | f5 | tuple accepts any number of type arguments: | 12% |
| 7 | Python suppose que tous les éléments d'une même liste partagent ce type. | `python-doc-typing-en` | f6 | To denote a tuple which could be of any length, and in which all elements are of the same type T, use the literal ellipsis ...: tuple[T, ...]. To denote an empty tuple, use tuple[()]. | 44% |
| | |  | f5 | tuple accepts any number of type arguments: | 22% |
| 8 | Si tu essaies d'écrire , un outil d'analyse statique signale une erreur. | `python-doc-typing-en` | f12 | The Python runtime does not enforce function and variable type annotations. They can be used by third party tools such as type checkers, IDEs, linters, etc. | 29% |
| | |  | f2 | list only accepts one type argument, so a type checker would emit an error on the y assignment above. | 0% |
| 9 | En Python, c'est pareil : l'interpréteur n'impose pas les annotations de type pendant l'exécution. | `python-doc-typing-en` | f12 | The Python runtime does not enforce function and variable type annotations. They can be used by third party tools such as type checkers, IDEs, linters, etc. | 67% |
| | |  | f8 | Changed in version 3.10: Unions can now be written as X \| Y. See union type expressions. | 22% |
| 10 | L'objet créé reste une simple ordinaire, sans vérification sur ses éléments. | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 14% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 0% |
| 11 | Ces annotations servent d'abord aux développeurs, aux éditeurs de code et aux vérificateurs de types. | `python-doc-typing-en` | f12 | The Python runtime does not enforce function and variable type annotations. They can be used by third party tools such as type checkers, IDEs, linters, etc. | 75% |
| | |  | f15 | Deprecated since version 3.9: builtins.tuple now supports subscripting ([]). See PEP 585 and Generic Alias Type. | 12% |
| 12 | Dans du vieux code écrit avant Python 3.9, tu verras parfois ou importés depuis . | `python-doc-typing-en` | f15 | Deprecated since version 3.9: builtins.tuple now supports subscripting ([]). See PEP 585 and Generic Alias Type. | 56% |
| | |  | f12 | The Python runtime does not enforce function and variable type annotations. They can be used by third party tools such as type checkers, IDEs, linters, etc. | 22% |
| 13 | Ces alias en majuscules sont aujourd'hui dépréciés, mais ils restent équivalents aux formes modernes en minuscules. | `python-doc-typing-en` | f15 | Deprecated since version 3.9: builtins.tuple now supports subscripting ([]). See PEP 585 and Generic Alias Type. | 60% |
| | |  | f2 | list only accepts one type argument, so a type checker would emit an error on the y assignment above. | 0% |
| 14 | Le type attend donc deux types entre crochets : celui des clés, puis celui des valeurs. | `python-doc-stdtypes-en` | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 73% |
| | |  | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 27% |
| 15 | Par exemple, décrit un catalogue où chaque clé est un nom de produit et chaque valeur un prix entier. | `python-doc-stdtypes-en` | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 10% |
| | |  | f14 | Calls to isinstance() and issubclass() are also supported with a union object: | 10% |
| 16 | Pour un tuple de taille fixe, tu listes chaque type dans l'ordre entre crochets. | `python-doc-typing-en` | f5 | tuple accepts any number of type arguments: | 44% |
| | |  | f2 | list only accepts one type argument, so a type checker would emit an error on the y assignment above. | 22% |
| 17 | Par exemple, décrit une paire avec d'abord un nom de produit, puis son prix. | `python-doc-typing-en` | f5 | tuple accepts any number of type arguments: | 12% |
| | |  | f10 | An optional argument with a default does not require the Optional qualifier on its type annotation just because it is optional. | 12% |
| 18 | Tu ajoutes trois points ( ) après le type : . | `python-doc-typing-en` | f2 | list only accepts one type argument, so a type checker would emit an error on the y assignment above. | 20% |
| | |  | f5 | tuple accepts any number of type arguments: | 20% |
| 19 | Cette syntaxe indique un tuple d'entiers de n'importe quelle longueur, même vide. | `python-doc-typing-en` | f6 | To denote a tuple which could be of any length, and in which all elements are of the same type T, use the literal ellipsis ...: tuple[T, ...]. To denote an empty tuple, use tuple[()]. | 44% |
| | |  | f5 | tuple accepts any number of type arguments: | 22% |
| 20 | Pour un tuple toujours vide, on écrit . | `python-doc-typing-en` | f6 | To denote a tuple which could be of any length, and in which all elements are of the same type T, use the literal ellipsis ...: tuple[T, ...]. To denote an empty tuple, use tuple[()]. | 75% |
| | |  | f15 | Deprecated since version 3.9: builtins.tuple now supports subscripting ([]). See PEP 585 and Generic Alias Type. | 50% |
| 21 | Depuis Python 3.10, la barre verticale permet d'écrire un **type union** (*union type*). | `python-doc-typing-en` | f15 | Deprecated since version 3.9: builtins.tuple now supports subscripting ([]). See PEP 585 and Generic Alias Type. | 50% |
| | |  | f8 | Changed in version 3.10: Unions can now be written as X \| Y. See union type expressions. | 38% |
| 22 | L'annotation signifie que la valeur peut être soit un entier, soit un nombre décimal. | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 11% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 0% |
| 23 | Pour indiquer qu'une valeur peut être absente, on écrit , par exemple . | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 25% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 12% |
| 24 | Avant Python 3.10, on utilisait et **Optional** ( ) depuis le module . | `python-doc-typing-en` | f15 | Deprecated since version 3.9: builtins.tuple now supports subscripting ([]). See PEP 585 and Generic Alias Type. | 67% |
| | |  | f8 | Changed in version 3.10: Unions can now be written as X \| Y. See union type expressions. | 17% |
| 25 | La syntaxe moderne avec est aujourd'hui recommandée car elle est plus courte et évite tout import. | `python-doc-typing-en` | f7 | To define a union, use e.g. Union[int, str] or the shorthand int \| str. Using that shorthand is recommended. | 22% |
| | |  | f8 | Changed in version 3.10: Unions can now be written as X \| Y. See union type expressions. | 11% |
| 26 | Un paramètre qui possède une valeur par défaut, comme , est facultatif à l'appel, mais son type reste . | `python-doc-typing-en` | f10 | An optional argument with a default does not require the Optional qualifier on its type annotation just because it is optional. | 40% |
| | |  | f11 | On the other hand, if an explicit value of None is allowed, the use of Optional is appropriate, whether the argument is optional or not. | 30% |
| 27 | Tu n'as pas besoin d'écrire juste parce qu'il a une valeur par défaut. | `python-doc-typing-en` | f10 | An optional argument with a default does not require the Optional qualifier on its type annotation just because it is optional. | 38% |
| | |  | f11 | On the other hand, if an explicit value of None is allowed, the use of Optional is appropriate, whether the argument is optional or not. | 25% |
| 28 | On utilise uniquement quand lui-même est une valeur acceptée ou renvoyée. | `python-doc-typing-en` | f10 | An optional argument with a default does not require the Optional qualifier on its type annotation just because it is optional. | 50% |
| | |  | f6 | To denote a tuple which could be of any length, and in which all elements are of the same type T, use the literal ellipsis ...: tuple[T, ...]. To denote an empty tuple, use tuple[()]. | 12% |
| 29 | Tu ne peux pas appeler , car Python lève une erreur . | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 0% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 0% |
| 30 | En revanche, ou fonctionne directement depuis Python 3.10. | `pep-604` | f16 | The new syntax should be accepted for calls to isinstance and issubclass as long as the Union items are valid arguments to isinstance and issubclass themselves. | 20% |
| 31 | Si tu exécutes le code suivant pour vérifier le contenu d'une liste, Python s'arrête : **Cause :** Python ne vérifie pas le type des éléments d'une liste avec . | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 15% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 8% |
| 32 | Les crochets dans servent uniquement aux outils d'analyse avant l'exécution. | `python-doc-stdtypes-en` | f1 | For a container class, the argument(s) supplied to a subscription of the class may indicate the type(s) of the elements an object contains. For example, set[bytes] can be used in type annotations to signify a set in whi… | 14% |
| | |  | f3 | Another example for mapping objects, using a dict, which is a generic type expecting two type parameters representing the key type and the value type. In this example, the function expects a dict with keys of type str a… | 14% |
| 33 | **Cause :** n'accepte qu'un seul type entre crochets, contrairement à ou . | `python-doc-typing-en` | f2 | list only accepts one type argument, so a type checker would emit an error on the y assignment above. | 62% |
| | |  | f5 | tuple accepts any number of type arguments: | 12% |
| 34 | Et ne sert pas à signaler une valeur par défaut comme , mais à autoriser la valeur . | `python-doc-typing-en` | f10 | An optional argument with a default does not require the Optional qualifier on its type annotation just because it is optional. | 29% |
| | |  | f11 | On the other hand, if an explicit value of None is allowed, the use of Optional is appropriate, whether the argument is optional or not. | 29% |

## Termes en gras absents du glossaire

- alias générique
- type union
- Optional

## Sorties de commande sans date de relevé

- aucune
