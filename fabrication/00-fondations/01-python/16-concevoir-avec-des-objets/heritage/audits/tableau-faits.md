# Tableau des faits — heritage

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour la créer, écris le nom de la classe parente entre parenthèses après le nom de la sous-classe. | `python-doc-classes` | f1 | The syntax for a derived class definition looks like this: class DerivedClassName(BaseClassName): | 67% |
| | |  | f14 | the method resolution order changes dynamically to support cooperative calls to super(). | 44% |
| 2 | Python exige que la classe parente soit accessible dans la portée du bloc. | `python-doc-classes` | f2 | The name BaseClassName must be defined in a namespace accessible from the scope containing the derived class definition. | 38% |
| | |  | f14 | the method resolution order changes dynamically to support cooperative calls to super(). | 38% |
| 3 | Lorsqu'il construit la classe enfant, Python garde en mémoire le lien vers sa classe parente. | `python-doc-classes` | f3 | When the class object is constructed, the base class is remembered. This is used for resolving attribute references: if a requested attribute is not found in the class, the search proceeds to look in the base class. Thi… | 30% |
| | |  | f14 | the method resolution order changes dynamically to support cooperative calls to super(). | 30% |
| 4 | En Python, toutes les classes héritent finalement d'une classe racine appelée . | `python-doc-classes` | f7 | For example, all classes inherit from object, so any case of multiple inheritance provides more than one path to reach object. | 44% |
| | |  | f4 | There’s nothing special about instantiation of derived classes: DerivedClassName() creates a new instance of the class. Method references are resolved as follows: the corresponding class attribute is searched, descendin… | 33% |
| 5 | En Python, une méthode du parent qui appelle une méthode sur peut exécuter la version redéfinie dans la sous-classe. | `python-doc-classes` | f6 | Because methods have no special privileges when calling other methods of the same object, a method of a base class that calls another method defined in the same base class may end up calling a method of a derived class … | 70% |
| | |  | f5 | Derived classes may override methods of their base classes. | 30% |
| 6 | Une sous-classe peut aussi **redéfinir** (*override*) n'importe quelle méthode de sa classe parente. | `python-doc-classes` | f5 | Derived classes may override methods of their base classes. | 70% |
| | |  | f6 | Because methods have no special privileges when calling other methods of the same object, a method of a base class that calls another method defined in the same base class may end up calling a method of a derived class … | 30% |
| 7 | En héritage simple, évite de nommer la classe parente en dur, ce qui facilite la maintenance. | `python-doc-functions` | f10 | In a class hierarchy with single inheritance, super can be used to refer to parent classes without naming them explicitly, thus making the code more maintainable. | 33% |
| | |  | f8 | Return a proxy object that delegates method calls to a parent or sibling class of type. This is useful for accessing inherited methods that have been overridden in a class. | 22% |
| 8 | Avec l'héritage, renvoie pour un et pour toute sous-classe comme . | `python-doc-functions` | f12 | Return True if cls is a subclass (direct, indirect, or virtual) of classinfo. A class is considered a subclass of itself. | 67% |
| | |  | f8 | Return a proxy object that delegates method calls to a parent or sibling class of type. This is useful for accessing inherited methods that have been overridden in a class. | 33% |
| 9 | Petite subtilité : Python considère qu'une classe est toujours une sous-classe d'elle-même. | `python-doc-functions` | f12 | Return True if cls is a subclass (direct, indirect, or virtual) of classinfo. A class is considered a subclass of itself. | 40% |
| | |  | f9 | When called directly within an ordinary method of a class, both arguments may be omitted (“zero-argument super()”). In this case, type will be the enclosing class, and object_or_type will be the first argument of the im… | 20% |
| 10 | En revanche, si tu passes autre chose qu'une classe en premier argument, Python lève une . | `python-doc-functions` | f9 | When called directly within an ordinary method of a class, both arguments may be omitted (“zero-argument super()”). In this case, type will be the enclosing class, and object_or_type will be the first argument of the im… | 30% |
| | |  | f13 | classinfo may be a tuple of class objects (or recursively, other such tuples) or a Union Type, in which case return True if cls is a subclass of any entry in classinfo. In any other case, a TypeError exception is raised. | 20% |
| 11 | Elle peut donc exécuter la version redéfinie dans la sous-classe. | `python-doc-classes` | f6 | Because methods have no special privileges when calling other methods of the same object, a method of a base class that calls another method defined in the same base class may end up calling a method of a derived class … | 71% |
| | |  | f1 | The syntax for a derived class definition looks like this: class DerivedClassName(BaseClassName): | 29% |
| 12 | Il doit alors recalculer l'ordre de recherche des méthodes pour éviter les doublons. | `python-doc-classes` | f14 | the method resolution order changes dynamically to support cooperative calls to super(). | 50% |
| | |  | f2 | The name BaseClassName must be defined in a namespace accessible from the scope containing the derived class definition. | 12% |

## Termes en gras absents du glossaire

- héritage
- classe parente
- redéfinir
- `super()`
- `issubclass()`

## Sorties de commande sans date de relevé

- aucune
