# Tableau des faits — lancer-pytest

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | **La collecte.** Il cherche les fichiers de tests dans le dossier courant et ses sous-dossiers. | `pytest-usage` | f1 | This will execute all tests in all files whose names follow the form test_*.py or *_test.py in the current directory and its subdirectories. | 75% |
| | |  | f22 | This is almost equivalent to invoking the command line script pytest [...] directly, except that calling via python will also add the current directory to sys.path. | 25% |
| 2 | Il importe chaque fichier et retient les fonctions . | `pytest-decouverte` | f3 | In those directories, search for test_*.py or *_test.py files, imported by their test package name. | 20% |
| | |  | f4 | test prefixed test functions or methods outside of class. | 20% |
| 3 | Pour voir leurs noms, ajoute (*verbose*, bavard) : chaque test a alors sa ligne. | `pytest-output` | f5 | pytest -q # quiet - less verbose - mode (shortcut) pytest -v # increase verbosity, display individual test names | 30% |
| | |  | f6 | Each test inside the file gets its own line in the output. | 30% |
| 4 | L'option (*quiet*, silencieux) raccourcit l'affichage. | `pytest-output` | f5 | pytest -q # quiet - less verbose - mode (shortcut) pytest -v # increase verbosity, display individual test names | 40% |
| | |  | f6 | Each test inside the file gets its own line in the output. | 0% |
| 5 | Elle donne le nom du fichier : Pytest collecte 3 tests au lieu de 6. | `pytest-usage` | f2 | Run tests in a module pytest test_mod.py | 57% |
| | |  | f1 | This will execute all tests in all files whose names follow the form test_*.py or *_test.py in the current directory and its subdirectories. | 29% |
| 6 | C'est le **node id** : le fichier, deux fois deux-points, puis la fonction. | `pytest-node-id` | f7 | Node IDs are of the form module.py::class::method or module.py::function. Node IDs control which tests are collected | 12% |
| | |  | f9 | In addition to the test’s name, -k also matches the names of the test’s parents (usually, the name of the file and class it’s in) | 12% |
| 7 | affiche les node ids sans lancer aucun test. | `pytest-reference` | f10 | Only run tests which match the given substring expression. | 0% |
| | |  | f11 | The matching is case-insensitive. | 0% |
| 8 | L'option garde les tests dont le nom contient un mot, sans distinguer majuscules et minuscules. | `pytest-reference` | f11 | The matching is case-insensitive. | 20% |
| | |  | f10 | Only run tests which match the given substring expression. | 10% |
| 9 | Tu peux combiner les mots avec , et , comme dans une condition Python. | `pytest-node-id` | f7 | Node IDs are of the form module.py::class::method or module.py::function. Node IDs control which tests are collected | 0% |
| | |  | f8 | You can use and, or, not and parentheses. | 0% |
| 10 | La raison : regarde aussi le nom du fichier, ici . | `pytest-node-id` | f9 | In addition to the test’s name, -k also matches the names of the test’s parents (usually, the name of the file and class it’s in) | 67% |
| | |  | f7 | Node IDs are of the form module.py::class::method or module.py::function. Node IDs control which tests are collected | 0% |
| 11 | L'option arrête tout au premier échec. | `pytest-failures` | f13 | pytest -x # stop after first failure pytest --maxfail=2 # stop after two failures | 60% |
| 12 | Si tu en veux quelques-uns de plus, s'arrête après deux. | `pytest-failures` | f13 | pytest -x # stop after first failure pytest --maxfail=2 # stop after two failures | 33% |
| 13 | Pytest garde la liste des échecs connus dans un petit dossier caché, . | `pytest-cache` | f14 | --lf, --last-failed - to only re-run the failures. | 38% |
| | |  | f16 | cachedir: /home/sweet/project/.pytest_cache --------------------------- cache values for '*' --------------------------- cache/lastfailed contains: | 25% |
| 14 | Pytest lance alors tous les tests. | `pytest-cache` | f15 | all: when there are no known test failures, runs all tests (the full test suite). This is the default. | 60% |
| | |  | f14 | --lf, --last-failed - to only re-run the failures. | 20% |
| 15 | Voici les codes utiles : \| Code \| Ce qu'il veut dire \| Ce que tu fais \| \| --- \| --- \| --- \| \| \| Tous les tests lancés ont réussi \| Vérifie que tu as lancé tous les tests, puis continue \| \| \| Au moins un te… | `pytest-codes` | f17 | All tests were collected and passed successfully | 10% |
| | |  | f20 | pytest command line usage error | 10% |
| 16 | La différence : ajoute le dossier courant aux endroits où Python cherche les modules. | `pytest-usage` | f22 | This is almost equivalent to invoking the command line script pytest [...] directly, except that calling via python will also add the current directory to sys.path. | 50% |
| | |  | f1 | This will execute all tests in all files whose names follow the form test_*.py or *_test.py in the current directory and its subdirectories. | 25% |
| 17 | La documentation décrit le code comme un arrêt par l'utilisateur. | `pytest-codes` | f19 | Test execution was interrupted by the user | 33% |
| | |  | f17 | All tests were collected and passed successfully | 17% |

## Termes en gras absents du glossaire

- La collecte.
- collecte
- Le choix.
- L'exécution.
- Le bilan.
- node id
- lancés
- échoué

## Sorties de commande sans date de relevé

- aucune
