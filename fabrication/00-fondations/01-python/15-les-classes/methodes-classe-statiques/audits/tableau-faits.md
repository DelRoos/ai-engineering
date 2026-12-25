# Tableau des faits — methodes-classe-statiques

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Non, Python propose deux décorateurs intégrés pour garder ces fonctions dans la classe. | `python-doc-functions` | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 11% |
| | |  | f3 | A class method can be called either on the class (such as C.f()) or on an instance (such as C().f()). The instance is ignored except for its class. | 11% |
| 2 | Au lieu de recevoir l'instance, elle reçoit la classe elle-même comme premier argument implicite. | `python-doc-functions` | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 80% |
| | |  | f4 | If a class method is called for a derived class, the derived class object is passed as the implied first argument. | 40% |
| 3 | Elle ne reçoit aucun premier argument automatique : ni , ni . | `python-doc-functions` | f5 | A static method does not receive an implicit first argument. | 80% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 60% |
| 4 | Python te rend simplement la fonction d'origine, sans la transformer en méthode liée. | `python-doc-descriptors` | f9 | Static methods return the underlying function without changes. | 38% |
| | |  | f10 | This behavior is useful whenever the method only needs to have a class reference and does not rely on data stored in a specific instance. One use for class methods is to create alternate class constructors. | 12% |
| 5 | Python te rend simplement la fonction d'origine, sans la transformer en méthode liée. | `python-ref-datamodel` | f11 | When a static method object is retrieved from a class or a class instance, the object actually returned is the wrapped object, which is not subject to any further transformation. | 50% |
| 6 | En Python, tu peux appeler une méthode de classe ou statique sur la classe *et* sur une instance. | `python-doc-functions` | f6 | A static method can be called either on the class (such as C.f()) or on an instance (such as C().f()). | 57% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 43% |
| 7 | Sur une instance, Python ignore ses données et ne garde que sa classe pour . | `python-doc-functions` | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 33% |
| | |  | f3 | A class method can be called either on the class (such as C.f()) or on an instance (such as C().f()). The instance is ignored except for its class. | 33% |
| 8 | Pour , Python ignore totalement l'instance et appelle juste la fonction. | `python-doc-descriptors` | f9 | Static methods return the underlying function without changes. | 14% |
| | |  | f8 | Good candidates for static methods are methods that do not reference the self variable. | 0% |
| 9 | ### et les constructeurs alternatifs Pour déclarer une méthode de classe, place juste au-dessus de . | `python-doc-functions` | f7 | Also, see @classmethod for a variant that is useful for creating alternate class constructors. | 38% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 25% |
| 10 | L'un de ses usages courants est de créer un **constructeur alternatif** (*alternate constructor*). | `python-doc-functions` | f7 | Also, see @classmethod for a variant that is useful for creating alternate class constructors. | 25% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 0% |
| 11 | L'un de ses usages courants est de créer un **constructeur alternatif** (*alternate constructor*). | `python-doc-descriptors` | f10 | This behavior is useful whenever the method only needs to have a class reference and does not rely on data stored in a specific instance. One use for class methods is to create alternate class constructors. | 38% |
| | |  | f8 | Good candidates for static methods are methods that do not reference the self variable. | 0% |
| 12 | Si tu appelles , Python passe dans . | `python-doc-functions` | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 0% |
| | |  | f2 | The @classmethod form is a function decorator – see Function definitions for details. | 0% |
| 13 | La méthode n'a besoin que de la classe, jamais des données d'une instance précise. | `python-doc-descriptors` | f10 | This behavior is useful whenever the method only needs to have a class reference and does not rely on data stored in a specific instance. One use for class methods is to create alternate class constructors. | 78% |
| | |  | f9 | Static methods return the underlying function without changes. | 33% |
| 14 | ### pour les utilitaires liés à la classe Pour déclarer une méthode statique, place juste au-dessus de . | `python-doc-functions` | f6 | A static method can be called either on the class (such as C.f()) or on an instance (such as C().f()). | 33% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 22% |
| 15 | La fonction prend uniquement les paramètres dont elle a besoin pour son calcul. | `python-doc-functions` | f2 | The @classmethod form is a function decorator – see Function definitions for details. | 29% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 0% |
| 16 | Une méthode statique est une fonction normale rangée dans l'espace de la classe. | `python-doc-descriptors` | f9 | Static methods return the underlying function without changes. | 57% |
| | |  | f10 | This behavior is useful whenever the method only needs to have a class reference and does not rely on data stored in a specific instance. One use for class methods is to create alternate class constructors. | 29% |
| 17 | Elle convient quand une petite fonction appartient au thème de la classe, mais n'utilise pas . | `python-doc-descriptors` | f9 | Static methods return the underlying function without changes. | 22% |
| | |  | f8 | Good candidates for static methods are methods that do not reference the self variable. | 11% |
| 18 | N'importe qui peut l'appeler via ou via . | `python-doc-functions` | f3 | A class method can be called either on the class (such as C.f()) or on an instance (such as C().f()). The instance is ignored except for its class. | 25% |
| | |  | f6 | A static method can be called either on the class (such as C.f()) or on an instance (such as C().f()). | 25% |
| 19 | Écris une méthode statique avec . | `python-doc-descriptors` | f9 | Static methods return the underlying function without changes. | 67% |
| | |  | f10 | This behavior is useful whenever the method only needs to have a class reference and does not rely on data stored in a specific instance. One use for class methods is to create alternate class constructors. | 33% |
| 20 | **Cause** : le décorateur envoie toujours la classe en premier argument implicite. | `python-doc-functions` | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 50% |
| | |  | f4 | If a class method is called for a derived class, the derived class object is passed as the implied first argument. | 50% |
| 21 | Python ne passe alors plus aucun argument automatique. | `python-doc-functions` | f5 | A static method does not receive an implicit first argument. | 33% |
| | |  | f1 | A class method receives the class as an implicit first argument, just like an instance method receives the instance. | 17% |

## Termes en gras absents du glossaire

- méthode de classe
- `cls`
- méthode statique
- constructeur alternatif

## Sorties de commande sans date de relevé

- aucune
