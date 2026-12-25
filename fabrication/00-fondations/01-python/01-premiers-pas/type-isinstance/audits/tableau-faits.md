# Tableau des faits — type-isinstance

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Chaque objet possède trois choses : une identité, un **type** (*type*) et une valeur. | `python-datamodel` | f1 | Every object has an identity, a type and a value. | 62% |
| | |  | f11 | Like its identity, an object’s type is also unchangeable. | 38% |
| 2 | Le type d'un objet décide deux choses essentielles : - Les valeurs possibles pour cet objet. | `python-datamodel` | f2 | An object’s type determines the operations that the object supports (e.g., “does it have a length?”) and also defines the possible values for objects of that type. The type() function returns an object’s type (which is … | 50% |
| | |  | f11 | Like its identity, an object’s type is also unchangeable. | 30% |
| 3 | Dès tes premiers scripts, tu rencontres cinq grandes familles de valeurs : - : les nombres entiers, comme , ou . | `python-tutorial-intro` | f3 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 18% |
| | |  | f12 | Division (/) always returns a float. | 0% |
| 4 | - : les nombres décimaux avec un point, comme ou . | `python-tutorial-intro` | f3 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 25% |
| | |  | f12 | Division (/) always returns a float. | 0% |
| 5 | - : les deux valeurs de vérité, (vrai) et (faux). | `python-datamodel` | f4 | These represent the truth values False and True. The two objects representing the values False and True are the only Boolean objects. The Boolean type is a subtype of the integer type | 40% |
| | |  | f2 | An object’s type determines the operations that the object supports (e.g., “does it have a length?”) and also defines the possible values for objects of that type. The type() function returns an object’s type (which is … | 20% |
| 6 | - : une valeur unique qui signifie « aucune valeur ». | `python-datamodel` | f1 | Every object has an identity, a type and a value. | 25% |
| | |  | f5 | This object is accessed through the built-in name None. It is used to signify the absence of a value in many situations | 25% |
| 7 | Le type de la valeur déjà créée, lui, ne change jamais. | `python-datamodel` | f1 | Every object has an identity, a type and a value. | 29% |
| | |  | f5 | This object is accessed through the built-in name None. It is used to signify the absence of a value in many situations | 29% |
| 8 | ### Observer le type d'une valeur avec Avec un seul argument, la fonction intégrée renvoie le type exact de la valeur donnée. | `python-functions` | f6 | With one argument, return the type of an object. | 36% |
| | |  | f8 | Return True if the object argument is an instance of the classinfo argument, or of a (direct, indirect, or virtual) subclass thereof. If object is not an object of the given type, the function always returns False. | 36% |
| 9 | ### Observer le type d'une valeur avec Avec un seul argument, la fonction intégrée renvoie le type exact de la valeur donnée. | `python-datamodel` | f2 | An object’s type determines the operations that the object supports (e.g., “does it have a length?”) and also defines the possible values for objects of that type. The type() function returns an object’s type (which is … | 27% |
| | |  | f1 | Every object has an identity, a type and a value. | 18% |
| 10 | Par exemple, la division renvoie toujours un en Python. | `python-tutorial-intro` | f12 | Division (/) always returns a float. | 60% |
| | |  | f3 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 0% |
| 11 | Mais quand tu veux vérifier qu'une valeur appartient bien à un type attendu, la documentation officielle recommande . | `python-functions` | f6 | With one argument, return the type of an object. | 8% |
| | |  | f7 | The isinstance() built-in function is recommended for testing the type of an object, because it takes subclasses into account. | 8% |
| 12 | prend deux arguments : **1. | `python-functions` | f7 | The isinstance() built-in function is recommended for testing the type of an object, because it takes subclasses into account. | 33% |
| | |  | f6 | With one argument, return the type of an object. | 0% |
| 13 | La fonction renvoie (vrai) si la valeur appartient à ce type, et (faux) sinon. | `python-functions` | f8 | Return True if the object argument is an instance of the classinfo argument, or of a (direct, indirect, or virtual) subclass thereof. If object is not an object of the given type, the function always returns False. | 38% |
| | |  | f6 | With one argument, return the type of an object. | 25% |
| 14 | Regarde : Tu peux aussi vérifier plusieurs types en un seul appel. | `python-functions` | f6 | With one argument, return the type of an object. | 12% |
| | |  | f9 | If classinfo is a tuple of type objects (or recursively, other such tuples) or a Union Type of multiple types, return True if object is an instance of any of the types. | 12% |
| 15 | Depuis Python 3.10, tu peux aussi séparer les types par une barre verticale : . | `python-functions` | f9 | If classinfo is a tuple of type objects (or recursively, other such tuples) or a Union Type of multiple types, return True if object is an instance of any of the types. | 38% |
| | |  | f13 | Changed in version 3.10: classinfo can be a Union Type. | 38% |
| 16 | Parce que tient compte des sous-familles de types, appelées sous-classes. | `python-functions` | f7 | The isinstance() built-in function is recommended for testing the type of an object, because it takes subclasses into account. | 38% |
| | |  | f8 | Return True if the object argument is an instance of the classinfo argument, or of a (direct, indirect, or virtual) subclass thereof. If object is not an object of the given type, the function always returns False. | 12% |
| 17 | Par exemple, le type ( et ) est un sous-type du type . | `python-datamodel` | f4 | These represent the truth values False and True. The two objects representing the values False and True are the only Boolean objects. The Boolean type is a subtype of the integer type | 67% |
| | |  | f1 | Every object has an identity, a type and a value. | 33% |
| 18 | Mais répond aussi , car est un sous-type de en Python. | `python-datamodel` | f1 | Every object has an identity, a type and a value. | 29% |
| | |  | f4 | These represent the truth values False and True. The two objects representing the values False and True are the only Boolean objects. The Boolean type is a subtype of the integer type | 29% |
| 19 | **Correction :** enlève les guillemets pour stocker un nombre, et vérifie avec si tu as un doute : **Symptôme :** échoue avec une . | `python-functions` | f6 | With one argument, return the type of an object. | 0% |
| | |  | f7 | The isinstance() built-in function is recommended for testing the type of an object, because it takes subclasses into account. | 0% |
| 20 | **Cause :** le second argument de doit être un type réel, un tuple de types ou une union de types. | `python-functions` | f9 | If classinfo is a tuple of type objects (or recursively, other such tuples) or a Union Type of multiple types, return True if object is an instance of any of the types. | 50% |
| | |  | f10 | If classinfo is not a type or tuple of types and such tuples, a TypeError exception is raised. | 40% |

## Termes en gras absents du glossaire

- TypeError
- objet
- type

## Sorties de commande sans date de relevé

- aucune
