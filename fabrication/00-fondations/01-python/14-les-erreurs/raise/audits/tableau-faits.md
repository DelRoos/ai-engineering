# Tableau des faits — raise

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | L'instruction te permet de forcer l'apparition d'une exception précise depuis ton propre code. | `python-doc-errors` | f1 | The raise statement allows the programmer to force a specified exception to occur. | 70% |
| | |  | f4 | The most common pattern for handling Exception is to print or log the exception and then re-raise it (allowing a caller to handle the exception as well): | 20% |
| 2 | En français, la documentation officielle parle de lever une exception, et de la propager lorsqu'on la relance. | `python-doc-errors-fr` | f14 | Si vous avez besoin de savoir si une exception a été levée mais que vous n'avez pas intention de la gérer, une forme plus simple de l'instruction raise permet de propager l'exception : | 67% |
| 3 | ### Comment fonctionne l'instruction En Python, tu écris suivi d'une exception à déclencher. | `python-doc-errors` | f1 | The raise statement allows the programmer to force a specified exception to occur. | 33% |
| | |  | f3 | If an exception class is passed, it will be implicitly instantiated by calling its constructor with no arguments: | 22% |
| 4 | Voici la règle stricte : attend soit un objet erreur déjà créé (une instance), soit un type d'erreur (une classe) dérivé de . | `python-doc-errors` | f2 | This must be either an exception instance or an exception class (a class that derives from BaseException, such as Exception or one of its subclasses). | 21% |
| | |  | f3 | If an exception class is passed, it will be implicitly instantiated by calling its constructor with no arguments: | 7% |
| 5 | La plupart des exceptions intégrées acceptent ainsi une chaîne qui explique la cause précise de l'erreur. | `python-lib-exceptions` | f10 | Except where mentioned, they have an “associated value” indicating the detailed cause of the error. This may be a string or a tuple of several items of information (e.g., an error code and a string explaining the code).… | 60% |
| | |  | f9 | User code can raise built-in exceptions. This can be used to test an exception handler or to report an error condition “just like” the situation in which the interpreter raises the same exception | 20% |
| 6 | Python crée alors l'objet erreur automatiquement sans argument. | `python-doc-errors` | f3 | If an exception class is passed, it will be implicitly instantiated by calling its constructor with no arguments: | 29% |
| | |  | f5 | If you need to determine whether an exception was raised but don’t intend to handle it, a simpler form of the raise statement allows you to re-raise the exception: | 14% |
| 7 | La documentation officielle fixe une règle simple pour les distinguer : \| Exception \| Quand la lever \| Exemple concret \| \| --- \| --- \| --- \| \| \| L'argument n'a pas le bon type \| Une liste ou une chaîne à la p… | `python-lib-exceptions` | f12 | Passing arguments of the wrong type (e.g. passing a list when an int is expected) should result in a TypeError, but passing arguments with the wrong value (e.g. a number outside expected boundaries) should result in a V… | 24% |
| | |  | f13 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 21% |
| 8 | Ce motif courant sert à journaliser l'exception avant de la relancer. | `python-doc-errors` | f4 | The most common pattern for handling Exception is to print or log the exception and then re-raise it (allowing a caller to handle the exception as well): | 71% |
| | |  | f5 | If you need to determine whether an exception was raised but don’t intend to handle it, a simpler form of the raise statement allows you to re-raise the exception: | 14% |
| 9 | L'instruction sans expression relance exactement cette exception active telle quelle. | `python-ref-simple` | f6 | If no expressions are present, raise re-raises the exception that is currently being handled, which is also known as the active exception. | 62% |
| | |  | f7 | If there isn’t currently an active exception, a RuntimeError exception is raised indicating that this is an error. | 25% |
| 10 | Si tu l'exécutes en dehors d'un bloc actif, Python lève une . | `python-ref-simple` | f7 | If there isn’t currently an active exception, a RuntimeError exception is raised indicating that this is an error. | 29% |
| | |  | f6 | If no expressions are present, raise re-raises the exception that is currently being handled, which is also known as the active exception. | 0% |

## Termes en gras absents du glossaire

- `raise`
- exception active

## Sorties de commande sans date de relevé

- aucune
