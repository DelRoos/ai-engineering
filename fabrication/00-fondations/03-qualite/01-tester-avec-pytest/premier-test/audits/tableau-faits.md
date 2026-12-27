# Tableau des faits — premier-test

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | pytest utilise l'instruction ordinaire : tu n'as pas de nouvelle syntaxe à apprendre. | `pytest-assert` | f1 | pytest allows you to use the standard Python assert for verifying expectations and values in Python tests. | 38% |
| | |  | f2 | Reporting details about a failing assertion is achieved by rewriting assert statements before they are run. Rewritten assert statements put introspection information into the assertion failure message. | 12% |
| 2 | Il les cherche lui-même, d'après leurs noms : - **le fichier** s'appelle ou , dans le dossier courant ou un de ses sous-dossiers ; - **la fonction**, écrite hors d'une classe, a un nom qui commence par . | `pytest-usage` | f4 | This will execute all tests in all files whose names follow the form test_*.py or *_test.py in the current directory and its subdirectories. | 21% |
| | |  | f5 | This is almost equivalent to invoking the command line script pytest [...] directly, except that calling via python will also add the current directory to sys.path. | 11% |
| 3 | Il les cherche lui-même, d'après leurs noms : - **le fichier** s'appelle ou , dans le dossier courant ou un de ses sous-dossiers ; - **la fonction**, écrite hors d'une classe, a un nom qui commence par . | `pytest-goodpractices` | f6 | test prefixed test functions or methods outside of class. | 26% |
| 4 | - ** ** est le dossier de référence que pytest a choisi pour ce lancement. | `pytest-configuration` | f7 | pytest determines a rootdir for each test run which depends on the command line arguments (specified test files, paths) and on the existence of configuration files. The determined rootdir and configfile are printed as p… | 40% |
| | |  | f8 | for example, the internal cache plugin creates a .pytest_cache subdirectory in rootdir to store its cross-test run state. | 20% |
| 5 | Le point veut dire « réussi », et veut dire « échoué ». | `pytest-output` | f9 | Each test inside the file is shown by a single character in the output: . for passing, F for failure. | 40% |
| 6 | - ** ** indique la part des tests déjà exécutés. | `pytest-getting-started` | f10 | The [100%] refers to the overall progress of running all test cases. | 40% |
| 7 | Cette forme ajoute aussi le dossier courant aux endroits où Python cherche les modules. | `pytest-usage` | f5 | This is almost equivalent to invoking the command line script pytest [...] directly, except that calling via python will also add the current directory to sys.path. | 44% |
| | |  | f4 | This will execute all tests in all files whose names follow the form test_*.py or *_test.py in the current directory and its subdirectories. | 22% |
| 8 | La documentation de pytest ajoute une quatrième étape, le nettoyage, pour qu'un test ne gêne pas les suivants. | `pytest-anatomy` | f11 | You can think of a test as being broken down into four steps: | 20% |
| | |  | f12 | Arrange is where we prepare everything for our test. | 10% |
| 9 | Il y ajoute de quoi montrer les valeurs dans le message d'échec. | `pytest-assert` | f2 | Reporting details about a failing assertion is achieved by rewriting assert statements before they are run. Rewritten assert statements put introspection information into the assertion failure message. | 40% |
| | |  | f1 | pytest allows you to use the standard Python assert for verifying expectations and values in Python tests. | 0% |
| 10 | Dans , pytest garde des informations entre deux lancements. | `pytest-configuration` | f8 | for example, the internal cache plugin creates a .pytest_cache subdirectory in rootdir to store its cross-test run state. | 33% |
| | |  | f7 | pytest determines a rootdir for each test run which depends on the command line arguments (specified test files, paths) and on the existence of configuration files. The determined rootdir and configfile are printed as p… | 17% |
| 11 | Dans , il range la copie réécrite de tes tests. | `pytest-assert` | f1 | pytest allows you to use the standard Python assert for verifying expectations and values in Python tests. | 25% |
| | |  | f3 | pytest only rewrites test modules directly discovered by its test collection process, so asserts in supporting modules which are not themselves test modules will not be rewritten. | 25% |

## Termes en gras absents du glossaire

- `assert`
- le fichier
- la fonction
- avec son bug
- `platform …`
- `rootdir`
- `test_fees.py .`
- arrange-act-assert
- Arrange
- à part
- à la fin
- rapport de test
- `.F`
- `FAILURES`
- `FAILED …`
- quoi
- pourquoi
- tout
- ne touche pas aux tests
- avant
- deux
- plus

## Sorties de commande sans date de relevé

- aucune
