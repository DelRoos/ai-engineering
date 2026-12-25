# Tableau des faits — property

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python résout ce dilemme avec la fonction intégrée . | `python-doc-functions` | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 40% |
| | |  | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 20% |
| 2 | Elle permet d'exposer un calcul ou un contrôle derrière une simple lecture ou écriture d'attribut. | `python-doc-descriptor` | f7 | The property() builtin helps whenever a user interface has granted attribute access and then subsequent changes require the intervention of a method. | 56% |
| | |  | f13 | Subsequent improvements to the program require the cell to be recalculated on every access; however, the programmer does not want to affect existing client code accessing the attribute directly. | 11% |
| 3 | Cette méthode devient alors un **getter** (fonction de lecture). | `python-doc-functions` | f2 | The @property decorator turns the voltage() method into a “getter” for a read-only attribute with the same name | 50% |
| | |  | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 50% |
| 4 | À la place d'une simple méthode, la classe reçoit un objet capable d'intercepter l'accès par le point. | `python-doc-functions` | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 27% |
| | |  | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 9% |
| 5 | Quand tu écris sans parenthèses, Python appelle automatiquement cette méthode et renvoie son résultat. | `python-doc-functions` | f2 | The @property decorator turns the voltage() method into a “getter” for a read-only attribute with the same name | 11% |
| | |  | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 11% |
| 6 | Rien n'est stocké en double, car le résultat est recalculé à chaque accès. | `python-doc-descriptor` | f13 | Subsequent improvements to the program require the cell to be recalculated on every access; however, the programmer does not want to affect existing client code accessing the attribute directly. | 22% |
| | |  | f6 | def __set__(self, obj, value): if self.fset is None: raise AttributeError | 0% |
| 7 | Une **property** copie aussi la docstring de sa méthode de lecture si tu n'en fournis pas d'autre. | `python-doc-functions` | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 33% |
| | |  | f2 | The @property decorator turns the voltage() method into a “getter” for a read-only attribute with the same name | 33% |
| 8 | Cet attribut devient donc un attribut en lecture seule. | `python-doc-functions` | f2 | The @property decorator turns the voltage() method into a “getter” for a read-only attribute with the same name | 50% |
| | |  | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 33% |
| 9 | Si quelqu'un essaie d'écrire , Python refuse et lève une exception . | `python-doc-descriptor` | f6 | def __set__(self, obj, value): if self.fset is None: raise AttributeError | 29% |
| | |  | f7 | The property() builtin helps whenever a user interface has granted attribute access and then subsequent changes require the intervention of a method. | 0% |
| 10 | Un objet **property** possède une méthode utilisable comme décorateur. | `python-doc-functions` | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 100% |
| | |  | f2 | The @property decorator turns the voltage() method into a “getter” for a read-only attribute with the same name | 43% |
| 11 | Cette fonction joue le rôle de **setter** (fonction d'écriture). | `python-doc-functions` | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 40% |
| | |  | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 40% |
| 12 | Attention à une règle stricte : la méthode du setter doit porter exactement le même nom que la property d'origine. | `python-doc-functions` | f4 | Be sure to give the additional functions the same name as the original property (x in this case.) | 58% |
| | |  | f2 | The @property decorator turns the voltage() method into a “getter” for a read-only attribute with the same name | 33% |
| 13 | Cette exception signale un argument du bon type, mais avec une valeur invalide. | `python-doc-exceptions` | f11 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 88% |
| | |  | f12 | This exception is derived from RuntimeError. It is raised when the interpreter detects that the maximum recursion depth (see sys.getrecursionlimit()) is exceeded. | 12% |
| 14 | L'interpréteur impose une profondeur maximale d'appels et plante alors avec une . | `python-doc-exceptions` | f12 | This exception is derived from RuntimeError. It is raised when the interpreter detects that the maximum recursion depth (see sys.getrecursionlimit()) is exceeded. | 57% |
| | |  | f11 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 0% |
| 15 | Le getter lit et le setter écrit dans . | `python-doc-descriptor` | f6 | def __set__(self, obj, value): if self.fset is None: raise AttributeError | 25% |
| | |  | f7 | The property() builtin helps whenever a user interface has granted attribute access and then subsequent changes require the intervention of a method. | 0% |
| 16 | Le guide de style PEP 8 conseille d'exposer directement les attributs simples sans accesseurs inutiles. | `pep-0008` | f9 | For simple public data attributes, it is best to expose just the attribute name, without complicated accessor/mutator methods. Keep in mind that Python provides an easy path to future enhancement, should you find that a… | 50% |
| | |  | f10 | Avoid using properties for computationally expensive operations; the attribute notation makes the caller believe that access is (relatively) cheap. | 10% |
| 17 | Si un besoin de calcul ou de validation apparaît plus tard, tu transformes cet attribut en property. | `pep-0008` | f9 | For simple public data attributes, it is best to expose just the attribute name, without complicated accessor/mutator methods. Keep in mind that Python provides an easy path to future enhancement, should you find that a… | 11% |
| | |  | f10 | Avoid using properties for computationally expensive operations; the attribute notation makes the caller believe that access is (relatively) cheap. | 0% |
| 18 | Le code qui utilise ta classe continue de fonctionner sans aucune modification. | `python-doc-descriptor` | f7 | The property() builtin helps whenever a user interface has granted attribute access and then subsequent changes require the intervention of a method. | 14% |
| | |  | f13 | Subsequent improvements to the program require the cell to be recalculated on every access; however, the programmer does not want to affect existing client code accessing the attribute directly. | 14% |
| 19 | Tu peux aussi définir un pour . | `python-doc-functions` | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 33% |
| | |  | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 0% |
| 20 | Quand quelqu'un lit , cette syntaxe lui laisse croire que la lecture est immédiate. | `pep-0008` | f10 | Avoid using properties for computationally expensive operations; the attribute notation makes the caller believe that access is (relatively) cheap. | 44% |
| | |  | f9 | For simple public data attributes, it is best to expose just the attribute name, without complicated accessor/mutator methods. Keep in mind that Python provides an easy path to future enhancement, should you find that a… | 0% |
| 21 | Python finit par interrompre le programme avec une . | `python-doc-exceptions` | f11 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 0% |
| | |  | f12 | This exception is derived from RuntimeError. It is raised when the interpreter detects that the maximum recursion depth (see sys.getrecursionlimit()) is exceeded. | 0% |
| 22 | Pour corriger ce bug, utilise toujours à l'intérieur du getter et du setter. | `python-doc-descriptor` | f6 | def __set__(self, obj, value): if self.fset is None: raise AttributeError | 14% |
| | |  | f7 | The property() builtin helps whenever a user interface has granted attribute access and then subsequent changes require the intervention of a method. | 0% |
| 23 | L'affectation échoue alors avec comme s'il n'y avait pas de setter. | `python-doc-functions` | f3 | A property object has getter, setter, and deleter methods usable as decorators that create a copy of the property with the corresponding accessor function set to the decorated function. | 25% |
| | |  | f4 | Be sure to give the additional functions the same name as the original property (x in this case.) | 12% |
| 24 | La correction consiste à nommer les deux méthodes exactement . | `python-doc-functions` | f4 | Be sure to give the additional functions the same name as the original property (x in this case.) | 17% |
| | |  | f1 | fget is a function for getting an attribute value. fset is a function for setting an attribute value. fdel is a function for deleting an attribute value. And doc creates a docstring for the attribute. | 0% |

## Termes en gras absents du glossaire

- property
- getter
- setter

## Sorties de commande sans date de relevé

- aucune
