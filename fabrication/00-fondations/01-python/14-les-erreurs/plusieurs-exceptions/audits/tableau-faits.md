# Tableau des faits — plusieurs-exceptions

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Enchaîner plusieurs clauses except Une même instruction peut contenir plusieurs clauses placées les unes sous les autres. | `python-doc-errors` | f1 | A try statement may have more than one except clause, to specify handlers for different exceptions. | 42% |
| | |  | f3 | Handlers only handle exceptions that occur in the corresponding try clause, not in other handlers of the same try statement. | 33% |
| 2 | Une clause surveille uniquement le bloc d'origine, jamais les autres clauses de la même instruction . | `python-doc-errors` | f3 | Handlers only handle exceptions that occur in the corresponding try clause, not in other handlers of the same try statement. | 50% |
| | |  | f1 | A try statement may have more than one except clause, to specify handlers for different exceptions. | 30% |
| 3 | Python autorise alors une même clause à nommer plusieurs exceptions à la fois. | `python-doc-errors` | f4 | An except clause may name multiple exceptions | 44% |
| | |  | f1 | A try statement may have more than one except clause, to specify handlers for different exceptions. | 33% |
| 4 | Elles sont organisées en hiérarchie, des catégories générales vers des cas particuliers. | `python-doc-exceptions` | f18 | The class hierarchy for built-in exceptions is: | 29% |
| | |  | f10 | This exception is raised when a system function returns a system-related error, including I/O failures such as “file not found” or “disk full” | 0% |
| 5 | En revanche, l'inverse est faux : nommer une exception enfant n'attrape jamais sa catégorie parente. | `python-doc-errors` | f5 | A class in an except clause matches exceptions which are instances of the class itself or one of its derived classes (but not the other way around — an except clause listing a derived class does not match instances of i… | 20% |
| | |  | f7 | BaseException is the common base class of all exceptions. One of its subclasses, Exception, is the base class of all the non-fatal exceptions. | 10% |
| 6 | Elle contient (fichier absent) et **PermissionError** (droits d'accès insuffisants). | `python-doc-exceptions` | f13 | Raised when trying to run an operation without the adequate access rights - for example filesystem permissions. | 43% |
| | |  | f10 | This exception is raised when a system function returns a system-related error, including I/O failures such as “file not found” or “disk full” | 14% |
| 7 | Elle contient (clé absente) et (indice hors limites). | `python-doc-exceptions` | f17 | Raised when a sequence subscript is out of range. | 50% |
| | |  | f14 | The base class for the exceptions that are raised when a key or index used on a mapping or sequence is invalid: IndexError, KeyError. | 33% |
| 8 | - signale une valeur invalide malgré un bon type, comme . | `python-doc-exceptions` | f16 | Raised when an operation or function receives an argument that has the right type but an inappropriate value | 43% |
| | |  | f10 | This exception is raised when a system function returns a system-related error, including I/O failures such as “file not found” or “disk full” | 14% |
| 9 | - **Exception** est la catégorie générale qui coiffe toutes les erreurs non fatales d'un programme. | `python-doc-errors` | f7 | BaseException is the common base class of all exceptions. One of its subclasses, Exception, is the base class of all the non-fatal exceptions. | 40% |
| | |  | f8 | Exceptions which are not subclasses of Exception are not typically handled, because they are used to indicate that the program should terminate. They include SystemExit which is raised by sys.exit() and KeyboardInterrup… | 20% |
| 10 | Un bloc ne bloque donc pas l'arrêt du script au clavier. | `python-doc-errors` | f3 | Handlers only handle exceptions that occur in the corresponding try clause, not in other handlers of the same try statement. | 17% |
| | |  | f1 | A try statement may have more than one except clause, to specify handlers for different exceptions. | 0% |
| 11 | ### Ordonner les clauses du plus spécifique au plus général Python s'arrête à la première clause compatible, et un parent attrape ses enfants. | `python-doc-errors` | f1 | A try statement may have more than one except clause, to specify handlers for different exceptions. | 17% |
| | |  | f3 | Handlers only handle exceptions that occur in the corresponding try clause, not in other handlers of the same try statement. | 17% |
| 12 | La documentation officielle recommande de rester le plus précis possible sur les exceptions attrapées. | `python-doc-errors` | f9 | it is good practice to be as specific as possible with the types of exceptions that we intend to handle, and to allow any unexpected exceptions to propagate on. | 38% |
| | |  | f8 | Exceptions which are not subclasses of Exception are not typically handled, because they are used to indicate that the program should terminate. They include SystemExit which is raised by sys.exit() and KeyboardInterrup… | 25% |
| 13 | Comme Python exécute la première clause compatible de haut en bas, la clause générale intercepte l'erreur en premier. | `python-doc-errors` | f6 | the first matching except clause is triggered. | 17% |
| | |  | f1 | A try statement may have more than one except clause, to specify handlers for different exceptions. | 8% |

## Termes en gras absents du glossaire

- PermissionError
- LookupError

## Sorties de commande sans date de relevé

- aucune
