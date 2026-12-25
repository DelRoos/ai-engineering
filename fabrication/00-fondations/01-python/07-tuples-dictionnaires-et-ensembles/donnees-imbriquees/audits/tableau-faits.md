# Tableau des faits — donnees-imbriquees

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Mettre des dictionnaires dans une liste En Python, une liste peut contenir d'autres listes, et un dictionnaire associe des clés à n'importe quel objet. | `python-tutorial-intro` | f1 | It is possible to nest lists (create lists containing other lists), for example: | 14% |
| | |  | f2 | Simple assignment in Python never copies data. When you assign a list to a variable, the variable refers to the existing list. Any changes you make to the list through one variable will be seen through all other variabl… | 14% |
| 2 | ### Mettre des dictionnaires dans une liste En Python, une liste peut contenir d'autres listes, et un dictionnaire associe des clés à n'importe quel objet. | `python-stdtypes` | f7 | A mapping object maps hashable values to arbitrary objects. | 43% |
| | |  | f8 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 7% |
| 3 | ### Lire et modifier une valeur en deux étapes Pour lire une valeur dans une liste de dictionnaires, enchaîne les crochets de gauche à droite. | `python-tutorial-intro` | f1 | It is possible to nest lists (create lists containing other lists), for example: | 9% |
| | |  | f2 | Simple assignment in Python never copies data. When you assign a list to a variable, the variable refers to the existing list. Any changes you make to the list through one variable will be seen through all other variabl… | 9% |
| 4 | Si l'indice n'existe pas, Python lève une . | `python-tutorial-intro` | f2 | Simple assignment in Python never copies data. When you assign a list to a variable, the variable refers to the existing list. Any changes you make to the list through one variable will be seen through all other variabl… | 25% |
| | |  | f1 | It is possible to nest lists (create lists containing other lists), for example: | 0% |
| 5 | Si le dictionnaire existe mais que la clé manque, Python lève une . | `python-tutorial-datastructures` | f4 | Extracting a value for a non-existent key by subscripting (d[key]) raises a KeyError. | 43% |
| | |  | f5 | When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method. | 29% |
| 6 | Pour lire une clé facultative sans erreur, utilise sur le dictionnaire visé. | `python-stdtypes` | f8 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 29% |
| | |  | f7 | A mapping object maps hashable values to arbitrary objects. | 14% |
| 7 | C'est plus sûr que de modifier la liste pendant le parcours. | `python-tutorial-datastructures` | f6 | It is sometimes tempting to change a list while you are looping over it; however, it is often simpler and safer to create a new list instead. | 83% |
| | |  | f5 | When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method. | 17% |
| 8 | Tu peux aussi parcourir le dictionnaire externe avec pour lire chaque groupe et sa liste. | `python-tutorial-datastructures` | f4 | Extracting a value for a non-existent key by subscripting (d[key]) raises a KeyError. | 22% |
| | |  | f5 | When looping through dictionaries, the key and corresponding value can be retrieved at the same time using the items() method. | 22% |
| 9 | ### Le piège du partage de références lors de la copie En Python, une simple affectation comme ne copie pas les données. | `python-tutorial-intro` | f2 | Simple assignment in Python never copies data. When you assign a list to a variable, the variable refers to the existing list. Any changes you make to the list through one variable will be seen through all other variabl… | 50% |
| | |  | f1 | It is possible to nest lists (create lists containing other lists), for example: | 10% |
| 10 | Attention : ces écritures créent seulement une **copie superficielle** (*shallow copy*). | `python-tutorial-intro` | f3 | All slice operations return a new list containing the requested elements. This means that the following slice returns a shallow copy of the list: | 50% |
| | |  | f2 | Simple assignment in Python never copies data. When you assign a list to a variable, the variable refers to the existing list. Any changes you make to the list through one variable will be seen through all other variabl… | 12% |
| 11 | Attention : ces écritures créent seulement une **copie superficielle** (*shallow copy*). | `python-stdtypes` | f9 | Create a shallow copy of sequence. | 50% |
| | |  | f10 | Return a shallow copy of the dictionary. | 50% |
| 12 | Attention : ces écritures créent seulement une **copie superficielle** (*shallow copy*). | `python-copy` | f12 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 50% |
| | |  | f14 | Shallow copies of many collections can be made using the corresponding copy() method (such as list.copy(), dict.copy() or set.copy()), and of sequences (such as lists or bytearrays) by making a slice of the entire seque… | 50% |
| 13 | Mais il y range des références vers les mêmes dictionnaires d'origine. | `python-copy` | f12 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 29% |
| | |  | f11 | The difference between shallow and deep copying is only relevant for compound objects (objects that contain other objects, like lists or class instances): | 0% |
| 14 | Tu peux le faire avec une boucle qui appelle sur chaque dictionnaire. | `python-stdtypes` | f7 | A mapping object maps hashable values to arbitrary objects. | 17% |
| | |  | f8 | Return the value for key if key is in the dictionary, else default. If default is not given, it defaults to None, so that this method never raises a KeyError. | 17% |
| 15 | Tu peux le faire avec une boucle qui appelle sur chaque dictionnaire. | `python-copy` | f11 | The difference between shallow and deep copying is only relevant for compound objects (objects that contain other objects, like lists or class instances): | 0% |
| | |  | f12 | A shallow copy constructs a new compound object and then (to the extent possible) inserts references into it to the objects found in the original. | 0% |
| 16 | Cette fonction fait une **copie profonde** (*deep copy*) et duplique tous les étages. | `python-copy` | f13 | A deep copy constructs a new compound object and then, recursively, inserts copies into it of the objects found in the original. | 44% |
| | |  | f11 | The difference between shallow and deep copying is only relevant for compound objects (objects that contain other objects, like lists or class instances): | 33% |

## Termes en gras absents du glossaire

- donnée imbriquée

## Sorties de commande sans date de relevé

- aucune
