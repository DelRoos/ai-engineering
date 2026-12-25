# Tableau des faits — concevoir-classes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Une responsabilité claire par classe En Python, une **classe** (*class*) regroupe des données et des fonctions qui agissent sur ces données. | `python-doc-classes` | f7 | Classes provide a means of bundling data and functionality together. | 22% |
| | |  | f8 | Each class instance can have attributes attached to it for maintaining its state. Class instances can also have methods (defined by their class) for modifying its state. | 11% |
| 2 | Le guide de conception de Python rappelle que la simplicité vaut mieux que la complexité. | `pep-0020` | f2 | Readability counts. | 12% |
| | |  | f1 | Simple is better than complex. | 0% |
| 3 | Si une implémentation s'explique facilement, elle part souvent sur une bonne base. | `pep-0020` | f3 | If the implementation is easy to explain, it may be a good idea. | 29% |
| | |  | f1 | Simple is better than complex. | 0% |
| 4 | Une petite brique qui fait une seule chose reste plus facile à spécifier et à écrire qu'un gros bloc. | `python-howto-functional` | f15 | It’s easier to specify and write a small function that does one thing than a large function that performs a complicated transformation. | 75% |
| | |  | f16 | it’s difficult to avoid all side effects, such as printing to the screen or writing to a disk file. | 8% |
| 5 | Python accepte la programmation orientée objet, mais il ne l'impose pas partout. | `python-howto-functional` | f14 | C++ and Python are languages that support object-oriented programming, but don’t force the use of object-oriented features. | 75% |
| | |  | f15 | It’s easier to specify and write a small function that does one thing than a large function that performs a complicated transformation. | 0% |
| 6 | Le décorateur génère automatiquement et à partir de tes attributs typés. | `python-doc-dataclasses` | f10 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 50% |
| | |  | f11 | frozen: If true (the default is False), assigning to fields will generate an exception. This emulates read-only frozen instances. | 0% |
| 7 | Avec , Python lève même une erreur si on tente de modifier un champ. | `python-doc-dataclasses` | f11 | frozen: If true (the default is False), assigning to fields will generate an exception. This emulates read-only frozen instances. | 57% |
| | |  | f10 | This module provides a decorator and functions for automatically adding generated special methods such as __init__() and __repr__() to user-defined classes. | 0% |
| 8 | Crée une vraie classe seulement quand un état interne et ses règles doivent vivre ensemble. | `python-doc-classes` | f7 | Classes provide a means of bundling data and functionality together. | 18% |
| | |  | f8 | Each class instance can have attributes attached to it for maintaining its state. Class instances can also have methods (defined by their class) for modifying its state. | 9% |
| 9 | Nomme tes classes en (une majuscule à chaque mot, comme ) selon PEP 8. | `pep-0008` | f6 | Class names should normally use the CapWords convention. | 25% |
| | |  | f4 | Always decide whether a class’s methods and instance variables (collectively: “attributes”) should be public or non-public. | 12% |
| 10 | Décide quels attributs sont publics, et expose directement les données simples sans accesseurs (méthodes inutiles). | `pep-0008` | f5 | For simple public data attributes, it is best to expose just the attribute name, without complicated accessor/mutator methods. | 45% |
| | |  | f4 | Always decide whether a class’s methods and instance variables (collectively: “attributes”) should be public or non-public. | 36% |
| 11 | Une sous-classe reprend les méthodes de sa classe de base et peut en redéfinir certaines. | `python-doc-classes` | f9 | Derived classes may override methods of their base classes. | 62% |
| | |  | f7 | Classes provide a means of bundling data and functionality together. | 12% |
| 12 | Utilise alors le module pour définir une classe de base abstraite qui fixe le contrat. | `python-doc-abc` | f12 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python | 44% |
| | |  | f13 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 11% |
| 13 | Python empêche d'instancier une sous-classe tant que ses méthodes abstraites ne sont pas toutes écrites. | `python-doc-abc` | f13 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 50% |
| | |  | f12 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python | 20% |
| 14 | Afficher à l'écran ou écrire sur disque sont des effets de bord qui touchent le monde extérieur. | `python-howto-functional` | f16 | it’s difficult to avoid all side effects, such as printing to the screen or writing to a disk file. | 67% |
| | |  | f14 | C++ and Python are languages that support object-oriented programming, but don’t force the use of object-oriented features. | 0% |
| 15 | Une fonction isolée sans dépendance au système se teste ainsi facilement unitairement. | `python-howto-functional` | f17 | Testing is easier because each function is a potential subject for a unit test. | 38% |
| | |  | f15 | It’s easier to specify and write a small function that does one thing than a large function that performs a complicated transformation. | 12% |

## Termes en gras absents du glossaire

- responsabilité unique
- logique métier
- entrées/sorties

## Sorties de commande sans date de relevé

- aucune
