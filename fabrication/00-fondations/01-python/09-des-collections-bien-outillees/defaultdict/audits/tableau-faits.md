# Tableau des faits — defaultdict

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le module offre une solution plus nette et plus rapide : **defaultdict**. | `python-collections-defaultdict` | f7 | This technique is simpler and faster than an equivalent technique using dict.setdefault(): | 33% |
| | |  | f1 | defaultdict is a subclass of the built-in dict class. | 17% |
| 2 | Le type **defaultdict** est une variante du dictionnaire classique . | `python-collections-defaultdict` | f1 | defaultdict is a subclass of the built-in dict class. | 40% |
| | |  | f4 | If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned. | 40% |
| 3 | Sa particularité tient à un seul réglage appelé **default_factory** (en français : fabrique par défaut). | `python-collections-defaultdict` | f2 | The first argument provides the initial value for the default_factory attribute; it defaults to None. | 22% |
| | |  | f4 | If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned. | 22% |
| 4 | Lorsque tu crées un , tu lui donnes cette recette en premier argument. | `python-collections-defaultdict` | f2 | The first argument provides the initial value for the default_factory attribute; it defaults to None. | 29% |
| | |  | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 14% |
| 5 | Si tu ne donnes rien, vaut . | `python-collections-defaultdict` | f2 | The first argument provides the initial value for the default_factory attribute; it defaults to None. | 33% |
| | |  | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 33% |
| 6 | Dans ce cas précis, lire une clé absente par crochets lève toujours une erreur . | `python-collections-defaultdict` | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 44% |
| | |  | f5 | Note that __missing__() is not called for any operations besides __getitem__(). This means that get() will, like normal dictionaries, return None as a default rather than using default_factory. | 33% |
| 7 | Quand contient une fonction, le comportement change lors d'un accès par crochets . | `python-collections-defaultdict` | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 56% |
| | |  | f4 | If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned. | 11% |
| 8 | Il appelle sans aucun argument pour fabriquer une valeur neuve. | `python-collections-defaultdict` | f4 | If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned. | 33% |
| | |  | f2 | The first argument provides the initial value for the default_factory attribute; it defaults to None. | 17% |
| 9 | Ensuite, il range cette valeur dans le dictionnaire sous la clé , puis il la renvoie. | `python-collections-defaultdict` | f4 | If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned. | 62% |
| | |  | f5 | Note that __missing__() is not called for any operations besides __getitem__(). This means that get() will, like normal dictionaries, return None as a default rather than using default_factory. | 50% |
| 10 | C'est l'outil idéal pour regrouper plusieurs valeurs sous une même clé. | `python-collections-defaultdict` | f4 | If default_factory is not None, it is called without arguments to provide a default value for the given key, this value is inserted in the dictionary for the key, and returned. | 22% |
| | |  | f6 | Using list as the default_factory, it is easy to group a sequence of key-value pairs into a dictionary of lists: | 22% |
| 11 | La documentation Python indique que cette approche est plus simple et plus rapide que . | `python-collections-defaultdict` | f7 | This technique is simpler and faster than an equivalent technique using dict.setdefault(): | 33% |
| | |  | f10 | Changed in version 3.9: Added merge (\|) and update (\|=) operators, specified in PEP 584. | 17% |
| 12 | C'est pratique pour compter ou additionner, car chaque nouvelle clé démarre à zéro. | `python-collections-defaultdict` | f8 | When a letter is first encountered, it is missing from the mapping, so the default_factory function calls int() to supply a default count of zero. | 50% |
| | |  | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 10% |
| 13 | Cela permet de collecter des éléments uniques par clé sans jamais garder de doublons. | `python-collections-defaultdict` | f6 | Using list as the default_factory, it is easy to group a sequence of key-value pairs into a dictionary of lists: | 22% |
| | |  | f8 | When a letter is first encountered, it is missing from the mapping, so the default_factory function calls int() to supply a default count of zero. | 22% |
| 14 | Tu peux aussi vérifier la fabrique utilisée à tout moment avec l'attribut . | `python-collections-defaultdict` | f2 | The first argument provides the initial value for the default_factory attribute; it defaults to None. | 12% |
| | |  | f1 | defaultdict is a subclass of the built-in dict class. | 0% |
| 15 | Depuis Python 3.9, accepte aussi les opérateurs de fusion et de mise à jour . | `python-collections-defaultdict` | f10 | Changed in version 3.9: Added merge (\|) and update (\|=) operators, specified in PEP 584. | 75% |
| | |  | f1 | defaultdict is a subclass of the built-in dict class. | 0% |
| 16 | ### Attention à get() et aux lectures simples Le mécanisme automatique de ne s'active que lors d'un accès par crochets . | `python-collections-defaultdict` | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 36% |
| | |  | f5 | Note that __missing__() is not called for any operations besides __getitem__(). This means that get() will, like normal dictionaries, return None as a default rather than using default_factory. | 27% |
| 17 | Si tu utilises la méthode , Python se comporte comme avec un dictionnaire normal. | `python-collections-defaultdict` | f5 | Note that __missing__() is not called for any operations besides __getitem__(). This means that get() will, like normal dictionaries, return None as a default rather than using default_factory. | 57% |
| | |  | f6 | Using list as the default_factory, it is easy to group a sequence of key-value pairs into a dictionary of lists: | 29% |
| 18 | Pour une clé absente, renvoie et n'appelle pas . | `python-collections-defaultdict` | f5 | Note that __missing__() is not called for any operations besides __getitem__(). This means that get() will, like normal dictionaries, return None as a default rather than using default_factory. | 75% |
| | |  | f3 | If the default_factory attribute is None, this raises a KeyError exception with the key as argument. | 50% |

## Termes en gras absents du glossaire

- defaultdict
- default_factory

## Sorties de commande sans date de relevé

- aucune
