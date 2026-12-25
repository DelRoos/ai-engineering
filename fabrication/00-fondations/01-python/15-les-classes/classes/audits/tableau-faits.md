# Tableau des faits — classes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Quand tu définis une classe, tu crées en réalité un nouveau **type** (*type*) d'objet en Python. | `python-doc-classes` | f1 | Classes provide a means of bundling data and functionality together. Creating a new class creates a new type of object, allowing new instances of that type to be made. | 44% |
| | |  | f4 | When a class definition is left normally (via the end), a class object is created. | 33% |
| 2 | Ce sont des fonctions attachées à l'objet pour agir sur son état. | `python-doc-classes` | f2 | Each class instance can have attributes attached to it for maintaining its state. Class instances can also have methods (defined by their class) for modifying its state. | 20% |
| | |  | f5 | Class instantiation uses function notation. Just pretend that the class object is a parameterless function that returns a new instance of the class. | 20% |
| 3 | Quand Python finit d'exécuter le bloc , il fabrique un objet classe en mémoire et l'associe au nom . | `python-doc-classes` | f4 | When a class definition is left normally (via the end), a class object is created. | 36% |
| | |  | f6 | The instantiation operation (“calling” a class object) creates an empty object. | 18% |
| 4 | En règle générale, la norme officielle **CapWords** demande de commencer chaque mot par une majuscule, sans tiret bas. | `pep8` | f11 | Class names should normally use the CapWords convention. | 33% |
| 5 | En Python, une classe minimale comme fabrique d'abord un objet vide. | `python-doc-classes` | f4 | When a class definition is left normally (via the end), a class object is created. | 38% |
| | |  | f6 | The instantiation operation (“calling” a class object) creates an empty object. | 38% |
| 6 | En Python, tu écris le nom de la classe suivi de parenthèses. | `python-doc-classes` | f4 | When a class definition is left normally (via the end), a class object is created. | 33% |
| | |  | f1 | Classes provide a means of bundling data and functionality together. Creating a new class creates a new type of object, allowing new instances of that type to be made. | 17% |
| 7 | Quand tu écris , Python appelle l'objet classe et crée une nouvelle instance vide en mémoire. | `python-doc-classes` | f4 | When a class definition is left normally (via the end), a class object is created. | 36% |
| | |  | f5 | Class instantiation uses function notation. Just pretend that the class object is a parameterless function that returns a new instance of the class. | 36% |
| 8 | Les opérations sur une instance passent par des références d'attributs avec un point. | `python-doc-classes` | f7 | The only operations understood by instance objects are attribute references. There are two kinds of valid attribute names: data attributes and methods. | 67% |
| | |  | f2 | Each class instance can have attributes attached to it for maintaining its state. Class instances can also have methods (defined by their class) for modifying its state. | 17% |
| 9 | Comme une variable ordinaire, un attribut apparaît dès sa première affectation. | `python-doc-classes` | f8 | Data attributes need not be declared; like local variables, they spring into existence when they are first assigned to. | 25% |
| | |  | f3 | Class definitions, like function definitions (def statements), must be executed before they have any effect. | 12% |
| 10 | Python fournit la fonction intégrée pour tester le type d'une instance. | `python-doc-classes` | f5 | Class instantiation uses function notation. Just pretend that the class object is a parameterless function that returns a new instance of the class. | 38% |
| | |  | f9 | Use isinstance() to check an instance’s type: isinstance(obj, int) will be True only if obj.__class__ is int or some class derived from int. | 38% |
| 11 | Si l'objet n'est pas de ce type, elle renvoie . | `python-doc-functions` | f10 | Return True if the object argument is an instance of the classinfo argument, or of a (direct, indirect, or virtual) subclass thereof. If object is not an object of the given type, the function always returns False. | 75% |

## Termes en gras absents du glossaire

- classe
- attributs
- méthodes
- instance
- instanciation

## Sorties de commande sans date de relevé

- aucune
