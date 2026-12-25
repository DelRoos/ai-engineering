# Tableau des faits — methodes-dict

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Lire sans planter avec Quand tu demandes une clé absente avec des crochets , Python lève une **KeyError** (erreur de clé introuvable). | `python-tutorial-datastructures` | f1 | Extracting a value for a non-existent key by subscripting (d[key]) raises a KeyError. | 42% |
| 2 | Elle cherche la clé dans le dictionnaire et renvoie sa valeur si elle existe. | `python-library-stdtypes` | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 67% |
| | |  | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 50% |
| 3 | Si la clé manque, renvoie au lieu de lever une erreur. | `python-library-stdtypes` | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 50% |
| | |  | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 33% |
| 4 | Sans second argument, cette **valeur par défaut** (*default value*) vaut . | `python-library-stdtypes` | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 71% |
| | |  | f3 | If key is in the dictionary, return its value. If not, insert key with a value of default and return default. default defaults to None. | 57% |
| 5 | Si la clé existe déjà, elle renvoie simplement sa valeur actuelle sans rien modifier. | `python-library-stdtypes` | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 44% |
| | |  | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 33% |
| 6 | Si la clé est absente, elle insère cette **paire clé-valeur** (*key-value pair*) avec , puis renvoie . | `python-library-stdtypes` | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 50% |
| | |  | f3 | If key is in the dictionary, return its value. If not, insert key with a value of default and return default. default defaults to None. | 50% |
| 7 | Là encore, vaut par défaut si tu ne donnes pas de second argument. | `python-library-stdtypes` | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 33% |
| | |  | f3 | If key is in the dictionary, return its value. If not, insert key with a value of default and return default. default defaults to None. | 17% |
| 8 | Tu peux lui donner un autre dictionnaire, comme . | `python-library-stdtypes` | f5 | update() accepts either another object with a keys() method (in which case __getitem__() is called with every key returned from the method) or an iterable of key/value pairs (as tuples or other iterables of length two).… | 33% |
| | |  | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 17% |
| 9 | Tu peux aussi lui passer une suite de paires de deux éléments, comme une liste de tuples. | `python-library-stdtypes` | f5 | update() accepts either another object with a keys() method (in which case __getitem__() is called with every key returned from the method) or an iterable of key/value pairs (as tuples or other iterables of length two).… | 27% |
| | |  | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 9% |
| 10 | Enfin, tu peux écrire des arguments nommés, par exemple . | `python-library-stdtypes` | f5 | update() accepts either another object with a keys() method (in which case __getitem__() is called with every key returned from the method) or an iterable of key/value pairs (as tuples or other iterables of length two).… | 33% |
| | |  | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 0% |
| 11 | Si la clé existe déjà, écrase l'ancienne valeur avec la nouvelle. | `python-library-stdtypes` | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 43% |
| | |  | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 29% |
| 12 | Un dictionnaire conserve l'ordre d'insertion de ses clés. | `python-library-stdtypes` | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 40% |
| | |  | f6 | Dictionaries preserve insertion order. Note that updating a key does not affect the order. | 40% |
| 13 | Quand modifie une clé déjà présente, cette clé garde sa place d'origine. | `python-library-stdtypes` | f2 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 25% |
| | |  | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 25% |
| 14 | Comme sur une liste, modifie le dictionnaire **en place** (*in-place*) et renvoie toujours . | `python-library-stdtypes` | f4 | Update the dictionary with the key/value pairs from mapping or iterable and kwargs, overwriting existing keys. Return None. | 29% |
| | |  | f7 | Some collection classes are mutable. The methods that add, subtract, or rearrange their members in place, and don’t return a specific item, never return the collection instance itself but None. | 29% |

## Termes en gras absents du glossaire

- KeyError
- paire clé-valeur

## Sorties de commande sans date de relevé

- aucune
