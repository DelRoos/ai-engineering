# Tableau des faits — dictionnaires

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Un dictionnaire associe chaque étiquette unique, appelée clé, à une valeur quelconque. | `python-tutorial-datastructures` | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 56% |
| | |  | f4 | A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on outp… | 33% |
| 2 | ### Comment créer et lire un dictionnaire Pour créer un dictionnaire, tu places des paires entre accolades . | `python-tutorial-datastructures` | f4 | A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on outp… | 50% |
| | |  | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 25% |
| 3 | Une paire d'accolades vides crée un dictionnaire vide. | `python-tutorial-datastructures` | f4 | A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on outp… | 83% |
| | |  | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 17% |
| 4 | Tu peux aussi utiliser le constructeur sans argument pour obtenir un dictionnaire vide. | `python-stdtypes` | f15 | Use the type constructor: dict(), dict([('foo', 100), ('bar', 200)]), dict(foo=100, bar=200) | 50% |
| | |  | f10 | Values that compare equal (such as 1, 1.0, and True) can be used interchangeably to index the same dictionary entry. | 12% |
| 5 | Avec des arguments nommés, comme , tu écris moins de guillemets. | `python-stdtypes` | f19 | Providing keyword arguments as in the first example only works for keys that are valid Python identifiers. Otherwise, any valid keys can be used. | 33% |
| | |  | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 17% |
| 6 | Cette forme ne fonctionne toutefois que pour des clés qui sont des identifiants Python valides, sans espace ni tiret. | `python-stdtypes` | f19 | Providing keyword arguments as in the first example only works for keys that are valid Python identifiers. Otherwise, any valid keys can be used. | 56% |
| | |  | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 11% |
| 7 | Pour une clé comme ou un nombre, utilise plutôt les accolades ou une liste de paires. | `python-stdtypes` | f14 | Return the number of items in the dictionary d. | 38% |
| | |  | f19 | Providing keyword arguments as in the first example only works for keys that are valid Python identifiers. Otherwise, any valid keys can be used. | 38% |
| 8 | Tu peux en effet passer une liste de tuples à , comme . | `python-stdtypes` | f19 | Providing keyword arguments as in the first example only works for keys that are valid Python identifiers. Otherwise, any valid keys can be used. | 33% |
| | |  | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 17% |
| 9 | Si une clé apparaît plusieurs fois dans cette liste, la dernière valeur l'emporte. | `python-stdtypes` | f21 | If a key occurs more than once, the last value for that key becomes the corresponding value in the new dictionary. | 75% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 25% |
| 10 | La fonction te donne le nombre de paires contenues dans le dictionnaire. | `python-stdtypes` | f14 | Return the number of items in the dictionary d. | 67% |
| | |  | f15 | Use the type constructor: dict(), dict([('foo', 100), ('bar', 200)]), dict(foo=100, bar=200) | 33% |
| 11 | En Python, chaque clé est strictement unique dans un même dictionnaire. | `python-tutorial-datastructures` | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 57% |
| | |  | f4 | A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on outp… | 29% |
| 12 | Si une clé est répétée, le dictionnaire ne garde qu'une seule entrée pour elle. | `python-tutorial-datastructures` | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 29% |
| | |  | f4 | A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on outp… | 29% |
| 13 | Pour lire une valeur, tu écris le nom du dictionnaire suivi de la clé entre crochets. | `python-tutorial-datastructures` | f4 | A pair of braces creates an empty dictionary: {}. Placing a comma-separated list of key:value pairs within the braces adds initial key:value pairs to the dictionary; this is also the way dictionaries are written on outp… | 44% |
| | |  | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 33% |
| 14 | Si la clé manque, Python interrompt le programme et lève une **KeyError** (erreur de clé). | `python-tutorial-datastructures` | f6 | Extracting a value for a non-existent key by subscripting (d[key]) raises a KeyError. | 50% |
| | |  | f2 | Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can… | 12% |
| 15 | ### Ajouter, modifier et comparer des dictionnaires Pour ajouter une nouvelle paire, tu utilises les crochets avec le signe , comme . | `python-stdtypes` | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 20% |
| | |  | f11 | Dictionaries preserve insertion order. Note that updating a key does not affect the order. Keys added after deletion are inserted at the end. | 20% |
| 16 | La même syntaxe modifie une valeur déjà présente. | `python-stdtypes` | f10 | Values that compare equal (such as 1, 1.0, and True) can be used interchangeably to index the same dictionary entry. | 17% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 17% |
| 17 | Si la clé existe déjà, Python oublie l'ancienne valeur et garde la nouvelle. | `python-tutorial-datastructures` | f5 | If you store using a key that is already in use, the old value associated with that key is forgotten. | 44% |
| | |  | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 22% |
| 18 | Depuis Python 3.7, les dictionnaires conservent l'ordre d'insertion des clés. | `python-stdtypes` | f20 | Changed in version 3.7: Dictionary order is guaranteed to be insertion order. | 71% |
| | |  | f11 | Dictionaries preserve insertion order. Note that updating a key does not affect the order. Keys added after deletion are inserted at the end. | 57% |
| 19 | Modifier la valeur d'une clé déjà présente ne change pas sa place dans cet ordre. | `python-stdtypes` | f11 | Dictionaries preserve insertion order. Note that updating a key does not affect the order. Keys added after deletion are inserted at the end. | 40% |
| | |  | f18 | Dictionaries compare equal if and only if they have the same (key, value) pairs (regardless of ordering). Order comparisons (‘<’, ‘<=’, ‘>=’, ‘>’) raise TypeError. | 30% |
| 20 | En revanche, si tu supprimes une clé puis que tu l'ajoutes après, elle se place tout à la fin. | `python-stdtypes` | f11 | Dictionaries preserve insertion order. Note that updating a key does not affect the order. Keys added after deletion are inserted at the end. | 44% |
| | |  | f12 | Remove d[key] from d. Raises a KeyError if key is not in the map. | 11% |
| 21 | Deux dictionnaires sont égaux avec s'ils ont exactement les mêmes paires clé-valeur, peu importe leur ordre. | `python-stdtypes` | f18 | Dictionaries compare equal if and only if they have the same (key, value) pairs (regardless of ordering). Order comparisons (‘<’, ‘<=’, ‘>=’, ‘>’) raise TypeError. | 85% |
| | |  | f14 | Return the number of items in the dictionary d. | 23% |
| 22 | En revanche, les comparaisons d'ordre comme ou provoquent une . | `python-stdtypes` | f18 | Dictionaries compare equal if and only if they have the same (key, value) pairs (regardless of ordering). Order comparisons (‘<’, ‘<=’, ‘>=’, ‘>’) raise TypeError. | 40% |
| | |  | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 20% |
| 23 | ### Vérifier une clé et supprimer une entrée Avant de lire une clé incertaine, vérifie sa présence avec le mot-clé . | `python-tutorial-datastructures` | f7 | To check whether a single key is in the dictionary, use the in keyword. | 30% |
| | |  | f6 | Extracting a value for a non-existent key by subscripting (d[key]) raises a KeyError. | 20% |
| 24 | L'expression renvoie si existe dans , et sinon. | `python-stdtypes` | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 50% |
| | |  | f22 | Return True if d has a key key, else False. | 50% |
| 25 | À l'inverse, vérifie l'absence d'une clé. | `python-stdtypes` | f11 | Dictionaries preserve insertion order. Note that updating a key does not affect the order. Keys added after deletion are inserted at the end. | 20% |
| | |  | f12 | Remove d[key] from d. Raises a KeyError if key is not in the map. | 20% |
| 26 | L'instruction supprime la paire correspondante sans rien renvoyer. | `python-stdtypes` | f12 | Remove d[key] from d. Raises a KeyError if key is not in the map. | 50% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 17% |
| 27 | Elle lève une si la clé est absente. | `python-stdtypes` | f12 | Remove d[key] from d. Raises a KeyError if key is not in the map. | 100% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 100% |
| 28 | La méthode supprime aussi la paire, mais elle renvoie la valeur retirée. | `python-stdtypes` | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 50% |
| | |  | f14 | Return the number of items in the dictionary d. | 25% |
| 29 | Si tu ajoutes une valeur de secours en second argument, comme , ne plante pas quand la clé manque. | `python-stdtypes` | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 20% |
| | |  | f14 | Return the number of items in the dictionary d. | 20% |
| 30 | Ce nombre, appelé valeur de hachage, lui indique tout de suite où chercher. | `python-glossary` | f16 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 22% |
| | |  | f17 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 22% |
| 31 | Pour que ce mécanisme reste fiable, toute clé doit être **hachable** (*hashable*). | `python-stdtypes` | f19 | Providing keyword arguments as in the first example only works for keys that are valid Python identifiers. Otherwise, any valid keys can be used. | 33% |
| | |  | f8 | A mapping object maps hashable values to arbitrary objects. | 11% |
| 32 | Un objet est hachable si sa valeur de hachage ne change jamais durant sa vie. | `python-glossary` | f16 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 100% |
| | |  | f17 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 38% |
| 33 | Il doit aussi pouvoir être comparé à d'autres objets. | `python-glossary` | f16 | An object is hashable if it has a hash value which never changes during its lifetime (it needs a __hash__() method), and can be compared to other objects (it needs an __eq__() method). | 57% |
| | |  | f17 | Hashability makes an object usable as a dictionary key and a set member, because these data structures use the hash value internally. | 0% |
| 34 | C'est pourquoi les types immuables simples peuvent toujours servir de clés. | `python-tutorial-datastructures` | f1 | Unlike sequences, which are indexed by a range of numbers, dictionaries are indexed by keys, which can be any immutable type; strings and numbers can always be keys. | 56% |
| | |  | f2 | Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can… | 22% |
| 35 | Un tuple est aussi hachable s'il ne contient que des chaînes, des nombres ou d'autres tuples immuables. | `python-tutorial-datastructures` | f2 | Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can… | 80% |
| | |  | f1 | Unlike sequences, which are indexed by a range of numbers, dictionaries are indexed by keys, which can be any immutable type; strings and numbers can always be keys. | 30% |
| 36 | En revanche, une liste, un dictionnaire ou un tuple contenant une liste sont modifiables. | `python-tutorial-datastructures` | f2 | Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can… | 33% |
| | |  | f3 | It is best to think of a dictionary as a set of key: value pairs, with the requirement that the keys are unique (within one dictionary). | 17% |
| 37 | Python refuse donc de les utiliser comme clés. | `python-stdtypes` | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 33% |
| | |  | f19 | Providing keyword arguments as in the first example only works for keys that are valid Python identifiers. Otherwise, any valid keys can be used. | 33% |
| 38 | Un piège discret mérite ton attention : des clés égales selon désignent la même entrée. | `python-stdtypes` | f10 | Values that compare equal (such as 1, 1.0, and True) can be used interchangeably to index the same dictionary entry. | 40% |
| | |  | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 10% |
| 39 | Ainsi, , et ont la même valeur de hachage et pointent vers la même case. | `python-stdtypes` | f10 | Values that compare equal (such as 1, 1.0, and True) can be used interchangeably to index the same dictionary entry. | 14% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 14% |
| 40 | Si tu utilises puis comme clés, ils modifient exactement la même entrée. | `python-stdtypes` | f10 | Values that compare equal (such as 1, 1.0, and True) can be used interchangeably to index the same dictionary entry. | 38% |
| | |  | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 25% |
| 41 | Les valeurs associées aux clés, elles, n'ont aucune contrainte. | `python-stdtypes` | f9 | Values that are not hashable, that is, values containing lists, dictionaries or other mutable types (that are compared by value rather than by object identity) may not be used as keys. | 33% |
| | |  | f8 | A mapping object maps hashable values to arbitrary objects. | 17% |
| 42 | Le même problème arrive avec ou sans valeur par défaut. | `python-stdtypes` | f10 | Values that compare equal (such as 1, 1.0, and True) can be used interchangeably to index the same dictionary entry. | 20% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 20% |
| 43 | Une liste reste modifiable après sa création, donc elle n'est pas hachable. | `python-tutorial-datastructures` | f2 | Tuples can be used as keys if they contain only strings, numbers, or tuples; if a tuple contains any mutable object either directly or indirectly, it cannot be used as a key. You can’t use lists as keys, since lists can… | 25% |
| | |  | f1 | Unlike sequences, which are indexed by a range of numbers, dictionaries are indexed by keys, which can be any immutable type; strings and numbers can always be keys. | 0% |
| 44 | **Cause** : l'opérateur vérifie la présence d'une clé dans le dictionnaire, pas d'une valeur. | `python-stdtypes` | f14 | Return the number of items in the dictionary d. | 38% |
| | |  | f13 | If key is in the dictionary, remove it and return its value, else return default. If default is not given and key is not in the dictionary, a KeyError is raised. | 25% |

## Termes en gras absents du glossaire

- dictionnaire
- hachable

## Sorties de commande sans date de relevé

- aucune
