# Tableau des faits — conftest

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Les ranger à part est souvent une bonne idée. | `pytest-pratiques` | f12 | to keep tests separate from actual application code (often a good idea) | 80% |
| 2 | Aucun n'est nécessaire : pytest découvre ce fichier lui-même. | `pytest-fixtures-ref` | f2 | Fixtures defined in a conftest.py can be used by any test in that package without needing to import them (pytest will automatically discover them). | 25% |
| | |  | f1 | The conftest.py file serves as a means of providing fixtures for an entire directory. | 0% |
| 3 | Il remonte, mais ne descend jamais dans un sous-dossier. | `pytest-fixtures-ref` | f4 | Tests are allowed to search upward (stepping outside a circle) for fixtures, but can never go down (stepping inside a circle) to continue their search. | 67% |
| | |  | f1 | The conftest.py file serves as a means of providing fixtures for an entire directory. | 17% |
| 4 | ajoute le dossier courant aux endroits où Python cherche les modules. | `pytest-imports` | f13 | Running pytest with pytest [...] instead of python -m pytest [...] yields nearly equivalent behaviour, except that the latter will add the current directory to sys.path | 57% |
| | |  | f14 | It will then add root/foo/bar/tests to sys.path in order to import test_foo.py as the module test_foo. | 14% |
| 5 | Chaque dossier peut donc avoir son propre , qui s'ajoute à celui du dossier parent. | `pytest-fixtures-ref` | f3 | each directory can have its own conftest.py with its own fixtures, adding on to the ones provided by the conftest.py files in parent directories. | 67% |
| | |  | f5 | The first fixture the test finds is the one that will be used, so fixtures can be overridden if you need to change or extend what one does for a particular scope. | 22% |
| 6 | ### Combien de temps vit la valeur : le scope Par défaut, pytest prépare la valeur pour un test, puis la jette à la fin de ce test. | `pytest-fixtures` | f7 | function: the default scope, the fixture is destroyed at the end of the test. | 33% |
| | |  | f11 | Multiple test functions in a test module will thus each receive the same smtp_connection fixture instance, thus saving time. | 25% |
| 7 | \| Scope \| La valeur est jetée à la fin… \| Préparations pour les 4 tests de l'exemple 1 \| \| --- \| --- \| --- \| \| (par défaut) \| du test \| 4 \| \| \| du dernier test du fichier \| 2, une par fichier \| \| \| du … | `pytest-fixtures` | f7 | function: the default scope, the fixture is destroyed at the end of the test. | 21% |
| | |  | f11 | Multiple test functions in a test module will thus each receive the same smtp_connection fixture instance, thus saving time. | 21% |
| 8 | Garder la valeur a un prix : tous les tests reçoivent alors le même objet. | `pytest-fixtures` | f11 | Multiple test functions in a test module will thus each receive the same smtp_connection fixture instance, thus saving time. | 33% |
| | |  | f6 | As you can see, a fixture with the same name can be overridden for a certain test directory level. | 22% |
| 9 | **Cause :** Sans dans ces dossiers, pytest importe chaque fichier sous son nom court, ici . | `pytest-imports` | f14 | It will then add root/foo/bar/tests to sys.path in order to import test_foo.py as the module test_foo. | 30% |
| | |  | f15 | If the test directory tree is not arranged as packages, then each test file needs to have a unique name compared to the other test files, otherwise pytest will raise an error if it finds two tests with the same name. | 20% |

## Termes en gras absents du glossaire

- dans
- `conftest.py`
- scope d'une fixture

## Sorties de commande sans date de relevé

- aucune
