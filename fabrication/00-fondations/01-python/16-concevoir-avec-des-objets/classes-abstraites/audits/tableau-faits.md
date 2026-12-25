# Tableau des faits — classes-abstraites

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elles vivent dans le module standard . | `python-doc-abc` | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 33% |
| | |  | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 0% |
| 2 | ### Définir un contrat avec et Une classe abstraite est un modèle incomplet qui sert uniquement de base à d'autres classes. | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 36% |
| | |  | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 27% |
| 3 | Elle joue le rôle d'interface en complément du typage implicite de Python. | `python-doc-glossary` | f2 | Abstract base classes complement duck-typing by providing a way to define interfaces when other techniques like hasattr() would be clumsy or subtly wrong (for example with magic methods). | 0% |
| 4 | Elle fixe la liste des méthodes qu'une sous-classe doit obligatoirement fournir. | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 33% |
| | |  | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 22% |
| 5 | Pour créer une classe abstraite, importe et depuis le module . | `python-doc-abc` | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 50% |
| | |  | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 50% |
| 6 | Fais ensuite hériter ta classe parente de . | `python-doc-abc` | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 40% |
| | |  | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 20% |
| 7 | Tu n'as donc pas besoin de manipuler de métaclasse à la main. | `python-doc-abc` | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 33% |
| | |  | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 17% |
| 8 | Place ensuite le décorateur au-dessus de chaque méthode obligatoire. | `python-doc-abc` | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 29% |
| | |  | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 14% |
| 9 | Son corps reste souvent vide avec . | `python-doc-abc` | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 0% |
| | |  | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 0% |
| 10 | Pour que bloque une classe incomplète, la classe doit hériter de , ou utiliser comme métaclasse. | `python-doc-abc` | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 50% |
| | |  | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 25% |
| 11 | En Python, le contrôle bloque dès la création de l'objet. | `python-doc-abc` | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 17% |
| | |  | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 17% |
| 12 | S'il reste au moins une méthode ou propriété abstraite non redéfinie, Python refuse l'instanciation. | `python-doc-abc` | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 27% |
| | |  | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 18% |
| 13 | Comme on le verra dans l'exemple 2, ce refus lève une dans deux cas : - tu essaies d'instancier la classe abstraite elle-même, comme ; - tu essaies d'instancier une sous-classe qui n'a pas redéfini toutes les méthodes a… | `python-doc-abc` | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 21% |
| | |  | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 21% |
| 14 | Python autorise alors la création d'instances normalement. | `python-doc-abc` | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 17% |
| | |  | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 17% |
| 15 | Seules les classes concrètes qui implémentent tout le contrat deviennent instanciables. | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 25% |
| | |  | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 12% |
| 16 | Elle peut aussi inclure des méthodes concrètes ordinaires, sans . | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 67% |
| | |  | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 33% |
| 17 | Elles n'ont pas besoin de les réécrire. | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 67% |
| | |  | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 33% |
| 18 | Une méthode abstraite peut contenir une implémentation de base. | `python-doc-abc` | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 83% |
| | |  | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 67% |
| 19 | Mais elle peut appeler la version parente avec pour réutiliser une vérification commune. | `python-doc-abc` | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 12% |
| | |  | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 12% |
| 20 | Tu utilises d'ailleurs déjà des classes abstraites dans la bibliothèque standard , comme ou . | `python-doc-glossary` | f2 | Abstract base classes complement duck-typing by providing a way to define interfaces when other techniques like hasattr() would be clumsy or subtly wrong (for example with magic methods). | 25% |
| 21 | Chaque sous-classe est alors obligée de fournir cet attribut. | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 25% |
| | |  | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 25% |
| 22 | Place toujours en dernier, juste au-dessus de . | `python-doc-abc` | f8 | When abstractmethod is applied in combination with other method descriptors, it should be applied as the innermost decorator | 20% |
| | |  | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 0% |
| 23 | La même règle vaut avec ou . | `python-doc-abc` | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 0% |
| | |  | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 0% |
| 24 | Le module propose aussi . | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 0% |
| 25 | Un **Protocol** (en français : protocole structurel) décrit les méthodes attendues sans imposer d'héritage. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 11% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 11% |
| 26 | Il vérifie si la classe possède les méthodes demandées. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 0% |
| 27 | On parle de sous-typage structurel : la forme de l'objet suffit. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 0% |
| 28 | Sans le décorateur du module , un refuse aussi et . | `python-doc-typing` | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 25% |
| | |  | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| 29 | Même avec , il vérifie seulement la présence des noms, sans contrôler les signatures. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 0% |
| 30 | En pratique, choisis selon ton besoin : - utilise pour une famille de classes qui partagent un tronc commun et des méthodes concrètes ; - utilise pour accepter des classes existantes ou tierces sans toucher à leur hérit… | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 6% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 6% |
| 31 | En effet, possède bien la méthode attendue. | `python-doc-typing` | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |
| | |  | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 0% |
| 32 | **Cause :** le décorateur seul ne bloque rien si la classe n'a pas comme métaclasse. | `python-doc-abc` | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 33% |
| | |  | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 33% |
| 33 | **Cause :** tu instancies une classe abstraite ou une sous-classe qui n'a pas redéfini toutes les méthodes abstraites. | `python-doc-abc` | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 40% |
| | |  | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 40% |
| 34 | #### À retenir - Une classe abstraite hérite de et déclare des méthodes abstraites avec . | `python-doc-abc` | f5 | A class that has a metaclass derived from ABCMeta cannot be instantiated unless all of its abstract methods and properties are overridden. | 57% |
| | |  | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 43% |
| 35 | - Tant qu'il reste au moins une méthode abstraite non redéfinie, Python refuse l'instanciation avec une . | `python-doc-abc` | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 27% |
| | |  | f4 | Using this decorator requires that the class's metaclass is ABCMeta or is derived from it. | 18% |
| 36 | - Une classe abstraite peut contenir des méthodes concrètes partagées par ses sous-classes. | `python-doc-abc` | f6 | The get_iterator() method is also part of the MyIterable abstract base class, but it does not have to be overridden in non-abstract derived classes. | 89% |
| | |  | f7 | Unlike Java abstract methods, these abstract methods may have an implementation. This implementation can be called via the super() mechanism from the class that overrides it. | 56% |
| 37 | - Avec , ou , se place toujours au plus près de . | `python-doc-abc` | f1 | This module provides the infrastructure for defining abstract base classes (ABCs) in Python, as outlined in PEP 3119 | 0% |
| | |  | f3 | A helper class that has ABCMeta as its metaclass. With this class, an abstract base class can be created by simply deriving from ABC avoiding sometimes confusing metaclass usage | 0% |
| 38 | - impose un contrat par héritage à l'exécution, tandis que décrit un contrat structurel sans héritage. | `python-doc-typing` | f10 | Protocol classes without this decorator cannot be used as the second argument to isinstance() or issubclass(). | 14% |
| | |  | f9 | Such classes are primarily used with static type checkers that recognize structural subtyping (static duck-typing) | 0% |

## Termes en gras absents du glossaire

- classes abstraites
- méthode abstraite
- Protocol

## Sorties de commande sans date de relevé

- aucune
