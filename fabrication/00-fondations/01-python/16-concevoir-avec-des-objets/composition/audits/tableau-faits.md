# Tableau des faits — composition

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, toutes les données sont des objets ou des relations entre objets. | `python-doc-datamodel` | f1 | All data in a Python program is represented by objects or by relations between objects. | 100% |
| | |  | f11 | Some objects contain references to other objects; these are called containers. | 17% |
| 2 | L'héritage modélise une relation « est un » (*is-a*) : une sous-classe (ou classe dérivée) étend une classe parente. | `realpython-inheritance-composition` | f2 | Inheritance allows you to model an is a relationship, where a derived class extends the functionality of a base class. Composition, on the other hand, models a has a relationship, where a class contains objects of other… | 75% |
| 3 | Lorsqu'un attribut manque dans la sous-classe, Python le cherche dans sa classe parente. | `python-doc-classes` | f9 | if a requested attribute is not found in the class, the search proceeds to look in the base class. | 62% |
| 4 | Par exemple, hérite de parce qu'une erreur de paiement *est une* exception. | `python-doc-errors` | f12 | Exceptions should typically be derived from the Exception class, either directly or indirectly. | 14% |
| 5 | La **composition** (*composition*) modélise une relation « a un » (*has-a*). | `realpython-inheritance-composition` | f2 | Inheritance allows you to model an is a relationship, where a derived class extends the functionality of a base class. Composition, on the other hand, models a has a relationship, where a class contains objects of other… | 100% |
| 6 | Une classe contient des objets d'autres classes dans ses attributs pour construire un comportement complet. | `realpython-inheritance-composition` | f2 | Inheritance allows you to model an is a relationship, where a derived class extends the functionality of a base class. Composition, on the other hand, models a has a relationship, where a class contains objects of other… | 56% |
| 7 | La délégation est une technique où un objet confie une tâche à un autre objet qu'il garde en attribut. | `python-faq-programming` | f3 | Delegation is an object-oriented technique (also called a design pattern). Let’s say you have an object x and want to change the behaviour of just one of its methods. You can create a new class that provides a new imple… | 67% |
| | |  | f4 | A better approach is to define a search() method on all the classes and just call it: | 11% |
| 8 | En Python, certains objets contiennent des références vers d'autres objets : ce sont des conteneurs. | `python-doc-datamodel` | f11 | Some objects contain references to other objects; these are called containers. | 88% |
| | |  | f1 | All data in a Python program is represented by objects or by relations between objects. | 25% |
| 9 | Un style orienté objet propre préfère définir une méthode de même nom sur chaque classe et l'appeler directement. | `python-faq-programming` | f4 | A better approach is to define a search() method on all the classes and just call it: | 92% |
| | |  | f3 | Delegation is an object-oriented technique (also called a design pattern). Let’s say you have an object x and want to change the behaviour of just one of its methods. You can create a new class that provides a new imple… | 15% |
| 10 | Avec la composition, tu peux inspecter directement l'attribut pour voir quel composant est branché. | `python-patterns-composition` | f10 | Introspection is simple in the Decorator case. Simply print(my_filter.logger) or view that attribute in a debugger to see what sort of output logger is attached. | 78% |
| | |  | f7 | It’s trivial in the Decorator case to take a live combination of a filter and logger and at runtime to swap in a different logger through assignment to the .logger attribute | 33% |
| 11 | ### Remplacer un composant et éviter l'explosion de classes Un principe classique de conception conseille de privilégier la composition d'objets plutôt que l'héritage de classes. | `python-patterns-composition` | f5 | Favor object composition over class inheritance. | 71% |
| | |  | f7 | It’s trivial in the Decorator case to take a live combination of a filter and logger and at runtime to swap in a different logger through assignment to the .logger attribute | 21% |
| 12 | Ce phénomène s'appelle l'explosion combinatoire de sous-classes. | `python-patterns-composition` | f6 | A crucial weakness of inheritance as a design strategy is that a class often needs to be specialized along several different design axes at once, leading to what the Gang of Four call “a proliferation of classes” in the… | 50% |
| | |  | f5 | Favor object composition over class inheritance. | 17% |
| 13 | Autre avantage concret : tu peux remplacer un composant à tout moment, même après la création de l'objet. | `python-patterns-composition` | f7 | It’s trivial in the Decorator case to take a live combination of a filter and logger and at runtime to swap in a different logger through assignment to the .logger attribute | 17% |
| | |  | f10 | Introspection is simple in the Decorator case. Simply print(my_filter.logger) or view that attribute in a debugger to see what sort of output logger is attached. | 8% |
| 14 | Cette structure rend également les tests automatiques beaucoup plus simples. | `python-patterns-composition` | f8 | (which a test can trivially verify using a tiny fake logger), and that each logger offers a working log() method. As long as our unit tests verify these two public behaviors, we can’t break composition without failing o… | 14% |
| | |  | f5 | Favor object composition over class inheritance. | 0% |
| 15 | C'est le cas pour créer tes propres exceptions à partir de . | `python-doc-errors` | f12 | Exceptions should typically be derived from the Exception class, either directly or indirectly. | 17% |
| 16 | Héritage : *est une* , donc elle hérite directement ou indirectement de la classe . | `python-doc-errors` | f12 | Exceptions should typically be derived from the Exception class, either directly or indirectly. | 50% |

## Termes en gras absents du glossaire

- composition
- délégation

## Sorties de commande sans date de relevé

- aucune
