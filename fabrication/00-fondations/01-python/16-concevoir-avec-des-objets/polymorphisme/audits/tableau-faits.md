# Tableau des faits — polymorphisme

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Chaque objet exécute alors le comportement propre à sa classe. | `python-doc-tutorial-classes` | f7 | Derived classes may override methods of their base classes. Because methods have no special privileges when calling other methods of the same object, a method of a base class that calls another method defined in the sam… | 14% |
| | |  | f8 | Use isinstance() to check an instance’s type: isinstance(obj, int) will be True only if obj.__class__ is int or some class derived from int. | 14% |
| 2 | En Python, on évite ainsi de tester le type des objets avant d'agir. | `python-doc-glossary` | f2 | By emphasizing interfaces rather than specific types, well-designed code improves its flexibility by allowing polymorphic substitution. Duck-typing avoids tests using type() or isinstance(). | 25% |
| | |  | f3 | Instead, it typically employs hasattr() tests or EAFP programming. | 25% |
| 3 | Même si une fonction manipule un objet via sa classe parente, Python exécute la version de la sous-classe réelle. | `python-doc-tutorial-classes` | f7 | Derived classes may override methods of their base classes. Because methods have no special privileges when calling other methods of the same object, a method of a base class that calls another method defined in the sam… | 33% |
| | |  | f8 | Use isinstance() to check an instance’s type: isinstance(obj, int) will be True only if obj.__class__ is int or some class derived from int. | 8% |
| 4 | Python pratique le **duck typing** : ce style ne vérifie pas le type d'un objet avant d'agir. | `python-doc-glossary` | f1 | A programming style which does not look at an object’s type to determine if it has the right interface; instead, the method or attribute is simply called or used | 55% |
| | |  | f3 | Instead, it typically employs hasattr() tests or EAFP programming. | 36% |
| 5 | Cette souplesse évite les tests rigides avec ou . | `python-doc-glossary` | f2 | By emphasizing interfaces rather than specific types, well-designed code improves its flexibility by allowing polymorphic substitution. Duck-typing avoids tests using type() or isinstance(). | 75% |
| | |  | f3 | Instead, it typically employs hasattr() tests or EAFP programming. | 25% |
| 6 | En effet, renvoie uniquement pour cette classe ou ses sous-classes. | `python-doc-tutorial-classes` | f7 | Derived classes may override methods of their base classes. Because methods have no special privileges when calling other methods of the same object, a method of a base class that calls another method defined in the sam… | 33% |
| | |  | f8 | Use isinstance() to check an instance’s type: isinstance(obj, int) will be True only if obj.__class__ is int or some class derived from int. | 33% |
| 7 | C'est ce qu'on appelle le sous-typage structurel. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 67% |
| 8 | Ainsi, une classe abstraite ( ) impose un contrat explicite par héritage. | `python-doc-glossary` | f1 | A programming style which does not look at an object’s type to determine if it has the right interface; instead, the method or attribute is simply called or used | 0% |
| | |  | f2 | By emphasizing interfaces rather than specific types, well-designed code improves its flexibility by allowing polymorphic substitution. Duck-typing avoids tests using type() or isinstance(). | 0% |
| 9 | À l'inverse, vérifie le contrat uniquement par la forme de l'objet. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| 10 | En Python, deux styles s'opposent face à ce risque. | `python-doc-glossary` | f4 | This common Python coding style assumes the existence of valid keys or attributes and catches exceptions if the assumption proves false. This clean and fast style is characterized by the presence of many try and except … | 17% |
| | |  | f1 | A programming style which does not look at an object’s type to determine if it has the right interface; instead, the method or attribute is simply called or used | 0% |
| 11 | Il consiste à tester des préconditions avec de nombreux avant d'appeler la méthode. | `python-doc-glossary` | f5 | This coding style explicitly tests for pre-conditions before making calls or lookups. This style contrasts with the EAFP approach and is characterized by the presence of many if statements. | 57% |
| | |  | f1 | A programming style which does not look at an object’s type to determine if it has the right interface; instead, the method or attribute is simply called or used | 14% |
| 12 | Ce style reste plus lisible et rapide dans le cas normal où les objets sont valides. | `python-doc-glossary` | f1 | A programming style which does not look at an object’s type to determine if it has the right interface; instead, the method or attribute is simply called or used | 12% |
| | |  | f3 | Instead, it typically employs hasattr() tests or EAFP programming. | 12% |

## Termes en gras absents du glossaire

- polymorphisme
- duck typing
- LBYL
- EAFP

## Sorties de commande sans date de relevé

- aucune
