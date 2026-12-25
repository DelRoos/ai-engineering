# Tableau des faits — methodes-speciales

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, une classe peut personnaliser des opérations déclenchées par une syntaxe précise grâce à ces méthodes. | `python-ref-datamodel` | f1 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 60% |
| | |  | f4 | This method differs from object.__repr__() in that there is no expectation that __str__() return a valid Python expression: a more convenient or concise representation can be used. | 10% |
| 2 | Python traduit alors automatiquement cette écriture en un appel vers la méthode spéciale correspondante. | `python-ref-datamodel` | f13 | When no appropriate method returns any value other than NotImplemented, the == and != operators will fall back to is and is not, respectively. | 20% |
| | |  | f1 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 10% |
| 3 | ### Afficher un objet : et Quand tu passes un objet à , Python convertit d'abord cet objet en texte comme le fait . | `python-doc-functions` | f2 | All non-keyword arguments are converted to strings like str() does and written to the stream, separated by sep and followed by end. | 27% |
| 4 | Cette méthode doit renvoyer une chaîne de caractères ( ) facile à lire pour un humain. | `python-ref-datamodel` | f3 | Called by str(object), the default __format__() implementation, and the built-in function print(), to compute the “informal” or nicely printable string representation of an object. The return value must be a str object. | 50% |
| | |  | f6 | This is typically used for debugging, so it is important that the representation is information-rich and unambiguous. A default implementation is provided by the object class itself. | 50% |
| 5 | Tu peux aussi utiliser une f-string pour construire cette phrase proprement. | `python-ref-datamodel` | f7 | If a class defines __repr__() but not __str__(), then __repr__() is also used when an “informal” string representation of instances of that class is required. | 29% |
| | |  | f3 | Called by str(object), the default __format__() implementation, and the built-in function print(), to compute the “informal” or nicely printable string representation of an object. The return value must be a str object. | 14% |
| 6 | Elle doit donc rester précise, complète et sans ambiguïté. | `python-ref-datamodel` | f6 | This is typically used for debugging, so it is important that the representation is information-rich and unambiguous. A default implementation is provided by the object class itself. | 33% |
| | |  | f3 | Called by str(object), the default __format__() implementation, and the built-in function print(), to compute the “informal” or nicely printable string representation of an object. The return value must be a str object. | 17% |
| 7 | Si ce n'est pas possible, la documentation recommande une description entourée de chevrons, comme . | `python-ref-datamodel` | f8 | If at all possible, this should look like a valid Python expression that could be used to recreate an object with the same value (given an appropriate environment). If this is not possible, a string of the form <...some… | 38% |
| | |  | f12 | A rich comparison method may return the singleton NotImplemented if it does not implement the operation for a given pair of arguments. | 12% |
| 8 | En effet, la version par défaut de héritée de appelle simplement . | `python-ref-datamodel` | f5 | The default implementation defined by the built-in type object calls object.__repr__(). | 50% |
| | |  | f3 | Called by str(object), the default __format__() implementation, and the built-in function print(), to compute the “informal” or nicely printable string representation of an object. The return value must be a str object. | 17% |
| 9 | Deux instances créées séparément sont donc considérées comme différentes, même avec des valeurs identiques. | `python-ref-datamodel` | f10 | User-defined classes have __eq__() and __hash__() methods by default (inherited from the object class); with them, all objects compare unequal (except with themselves) | 18% |
| | |  | f15 | A class that overrides __eq__() and does not define __hash__() will have its __hash__() implicitly set to None. When the __hash__() method of a class is None, instances of the class will raise an appropriate TypeError w… | 18% |
| 10 | Quand tu écris , Python appelle , qui inverse par défaut sauf si celui-ci vaut . | `python-ref-datamodel` | f11 | For __ne__(), by default it delegates to __eq__() and inverts the result unless it is NotImplemented. | 56% |
| | |  | f17 | When this method is not defined, __len__() is called, if it is defined, and the object is considered true if its result is nonzero. | 33% |
| 11 | Si ce n'est pas le cas, renvoie le **singleton** ** **. | `python-ref-datamodel` | f12 | A rich comparison method may return the singleton NotImplemented if it does not implement the operation for a given pair of arguments. | 25% |
| | |  | f13 | When no appropriate method returns any value other than NotImplemented, the == and != operators will fall back to is and is not, respectively. | 25% |
| 12 | signale à Python que ta classe ne sait pas comparer ces deux types ensemble. | `python-ref-datamodel` | f12 | A rich comparison method may return the singleton NotImplemented if it does not implement the operation for a given pair of arguments. | 25% |
| | |  | f1 | A class can implement certain operations that are invoked by special syntax (such as arithmetic operations or subscripting and slicing) by defining methods with special names. | 12% |
| 13 | Python tente alors l'opération réfléchie sur l'autre type. | `python-doc-constants` | f19 | When a binary (or in-place) method returns NotImplemented the interpreter will try the reflected operation on the other type (or some other fallback, depending on the operator). | 57% |
| | |  | f14 | It should not be evaluated in a boolean context. | 0% |
| 14 | Si aucune méthode ne répond, se replie sur et renvoie donc si les deux objets sont distincts. | `python-ref-datamodel` | f13 | When no appropriate method returns any value other than NotImplemented, the == and != operators will fall back to is and is not, respectively. | 22% |
| | |  | f18 | The only required property is that objects which compare equal have the same hash value | 22% |
| 15 | Tu ne dois jamais non plus tester dans un contexte booléen. | `python-doc-constants` | f14 | It should not be evaluated in a boolean context. | 33% |
| | |  | f19 | When a binary (or in-place) method returns NotImplemented the interpreter will try the reflected operation on the other type (or some other fallback, depending on the operator). | 0% |
| 16 | Mais dès que tu redéfinis sans définir , Python met automatiquement à . | `python-ref-datamodel` | f4 | This method differs from object.__repr__() in that there is no expectation that __str__() return a valid Python expression: a more convenient or concise representation can be used. | 14% |
| | |  | f7 | If a class defines __repr__() but not __str__(), then __repr__() is also used when an “informal” string representation of instances of that class is required. | 14% |
| 17 | En effet, deux objets égaux doivent toujours garder la même valeur de hachage. | `python-ref-datamodel` | f18 | The only required property is that objects which compare equal have the same hash value | 60% |
| | |  | f8 | If at all possible, this should look like a valid Python expression that could be used to recreate an object with the same value (given an appropriate environment). If this is not possible, a string of the form <...some… | 20% |
| 18 | Sans méthode , Python appelle aussi dans un test et considère un lot vide ( ) comme faux. | `python-ref-datamodel` | f17 | When this method is not defined, __len__() is called, if it is defined, and the object is considered true if its result is nonzero. | 30% |
| | |  | f12 | A rich comparison method may return the singleton NotImplemented if it does not implement the operation for a given pair of arguments. | 20% |
| 19 | Python refuse ce retour, car et doivent toujours renvoyer une . | `python-ref-datamodel` | f4 | This method differs from object.__repr__() in that there is no expectation that __str__() return a valid Python expression: a more convenient or concise representation can be used. | 29% |
| | |  | f8 | If at all possible, this should look like a valid Python expression that could be used to recreate an object with the same value (given an appropriate environment). If this is not possible, a string of the form <...some… | 29% |

## Termes en gras absents du glossaire

- méthode spéciale
- `__str__`
- `__repr__`
- `__eq__`
- `NotImplemented`
- `__len__`

## Sorties de commande sans date de relevé

- aucune
