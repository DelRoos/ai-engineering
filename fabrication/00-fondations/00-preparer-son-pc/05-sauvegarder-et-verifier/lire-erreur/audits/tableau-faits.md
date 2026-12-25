# Tableau des faits — lire-erreur

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ce bloc liste toutes les fonctions traversées avant l'arrêt du programme. | `python-errors` | f5 | at the place where the error was detected. Note that this is not always the | 12% |
| | |  | f1 | The file name (<stdin> in our example) and line number are printed so you | 0% |
| 2 | La dernière ligne indique ce qui s'est passé. | `python-errors` | f2 | The last line of the error message indicates what happened. Exceptions come in | 100% |
| | |  | f3 | The rest of the line provides detail based on the type of exception and what | 40% |
| 3 | Elle commence par le nom de l'erreur (comme , ou ), suivi de son détail. | `python-errors` | f1 | The file name (<stdin> in our example) and line number are printed so you | 17% |
| | |  | f3 | The rest of the line provides detail based on the type of exception and what | 17% |
| 4 | Python affiche le nom du fichier ( ), le numéro de ligne ( ), et la ligne de code concernée. | `python-errors` | f1 | The file name (<stdin> in our example) and line number are printed so you | 75% |
| | |  | f2 | The last line of the error message indicates what happened. Exceptions come in | 12% |
| 5 | Les lignes précédentes montrent le contexte, c'est-à-dire par quelles fonctions le programme est passé. | `python-errors` | f2 | The last line of the error message indicates what happened. Exceptions come in | 10% |
| | |  | f4 | The preceding part of the error message shows the context where the exception | 10% |
| 6 | ### Erreur de syntaxe vs erreur d'exécution Python distingue deux grandes familles d'erreurs : les erreurs de syntaxe et les exceptions. | `python-errors` | f1 | The file name (<stdin> in our example) and line number are printed so you | 27% |
| | |  | f2 | The last line of the error message indicates what happened. Exceptions come in | 9% |
| 7 | Il répète la ligne et place des flèches là où il a bloqué. | `python-errors` | f5 | at the place where the error was detected. Note that this is not always the | 60% |
| | |  | f1 | The file name (<stdin> in our example) and line number are printed so you | 20% |
| 8 | Attention au piège : l'oubli se trouve parfois juste avant l'endroit pointé. | `python-errors` | f5 | at the place where the error was detected. Note that this is not always the | 44% |
| | |  | f1 | The file name (<stdin> in our example) and line number are printed so you | 0% |
| 9 | Une **exception** ( , , , ) arrive pendant que le programme tourne. | `python-errors` | f3 | The rest of the line provides detail based on the type of exception and what | 20% |
| | |  | f4 | The preceding part of the error message shows the context where the exception | 20% |
| 10 | Dans ce cas, la dernière ligne te donne directement le nom de l'erreur et la raison. | `python-errors` | f3 | The rest of the line provides detail based on the type of exception and what | 50% |
| | |  | f1 | The file name (<stdin> in our example) and line number are printed so you | 25% |
| 11 | Un point indique qu'il réussit, et un indique qu'il échoue. | `pytest-output` | f6 | Each test inside the file is shown by a single character in the output: . for passing, F for failure. | 40% |
| | |  | f7 | pytest --tb=short # shorter traceback format | 0% |
| 12 | L'option affiche le nom complet de chaque test. | `pytest-output` | f8 | pytest -v # increase verbosity, display individual test names | 83% |
| | |  | f7 | pytest --tb=short # shorter traceback format | 33% |
| 13 | L'option raccourcit le traceback pour ne garder que l'essentiel. | `pytest-output` | f7 | pytest --tb=short # shorter traceback format | 40% |
| | |  | f8 | pytest -v # increase verbosity, display individual test names | 20% |
| 14 | Il se souvient du piège des : l'erreur est parfois détectée une ligne trop tard. | `python-errors` | f5 | at the place where the error was detected. Note that this is not always the | 50% |
| | |  | f3 | The rest of the line provides detail based on the type of exception and what | 25% |
| 15 | **Cause** : Python a détecté le blocage seulement quand il a commencé la ligne suivante. | `python-errors` | f1 | The file name (<stdin> in our example) and line number are printed so you | 22% |
| | |  | f3 | The rest of the line provides detail based on the type of exception and what | 22% |

## Termes en gras absents du glossaire

- de bas en haut
- exception
- le mot-clé de l'erreur
- l'endroit exact
- `pytest`

## Sorties de commande sans date de relevé

- aucune
