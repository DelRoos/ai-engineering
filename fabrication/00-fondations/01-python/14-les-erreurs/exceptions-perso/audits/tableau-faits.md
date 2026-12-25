# Tableau des faits — exceptions-perso

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, un programme peut définir ses propres erreurs en créant une nouvelle classe — une sorte de catégorie d'erreur — qui dérive d' . | `python-doc-errors` | f1 | Programs may name their own exceptions by creating a new exception class (see Classes for more about Python classes). Exceptions should typically be derived from the Exception class, either directly or indirectly. | 54% |
| | |  | f4 | Many standard modules define their own exceptions to report errors that may occur in functions they define. | 15% |
| 2 | Ensuite, le nom d'une exception qui signale une erreur devrait se terminer par , comme les erreurs intégrées de Python. | `pep8` | f11 | Because exceptions should be classes, the class naming convention applies here. However, you should use the suffix “Error” on your exception names (if the exception actually is an error). | 25% |
| | |  | f10 | Class names should normally use the CapWords convention. | 0% |
| 3 | Ensuite, le nom d'une exception qui signale une erreur devrait se terminer par , comme les erreurs intégrées de Python. | `python-doc-errors` | f1 | Programs may name their own exceptions by creating a new exception class (see Classes for more about Python classes). Exceptions should typically be derived from the Exception class, either directly or indirectly. | 17% |
| | |  | f3 | Most exceptions are defined with names that end in “Error”, similar to the naming of the standard exceptions. | 17% |
| 4 | De nombreux modules de la bibliothèque standard créent ainsi leurs propres erreurs pour signaler les pannes propres à leurs fonctions. | `python-doc-errors` | f4 | Many standard modules define their own exceptions to report errors that may occur in functions they define. | 58% |
| | |  | f1 | Programs may name their own exceptions by creating a new exception class (see Classes for more about Python classes). Exceptions should typically be derived from the Exception class, either directly or indirectly. | 8% |
| 5 | Il est recommandé de faire dériver tes exceptions personnalisées d' ou d'une de ses sous-classes. | `python-doc-exceptions` | f5 | The built-in exception classes can be subclassed to define new exceptions; programmers are encouraged to derive new exceptions from the Exception class or one of its subclasses, and not from BaseException. | 75% |
| | |  | f6 | All built-in, non-system-exiting exceptions are derived from this class. All user-defined exceptions should also be derived from this class. | 25% |
| 6 | En effet, (l'arrêt par ) dérive de pour éviter d'être attrapé par erreur par . | `python-doc-exceptions` | f12 | The exception inherits from BaseException so as to not be accidentally caught by code that catches Exception and thus prevent the interpreter from exiting. | 71% |
| | |  | f6 | All built-in, non-system-exiting exceptions are derived from this class. All user-defined exceptions should also be derived from this class. | 14% |
| 7 | Mélanger plusieurs parents peut créer des conflits internes sur la gestion des arguments ou en mémoire. | `python-doc-exceptions` | f5 | The built-in exception classes can be subclassed to define new exceptions; programmers are encouraged to derive new exceptions from the Exception class or one of its subclasses, and not from BaseException. | 20% |
| | |  | f9 | It’s recommended to only subclass one exception type at a time to avoid any possible conflicts between how the bases handle the args attribute, as well as due to possible memory layout incompatibilities. | 20% |
| 8 | Une clause qui nomme une classe attrape aussi toutes les sous-classes qui en dérivent. | `python-doc-exceptions` | f7 | In a try statement with an except clause that mentions a particular class, that clause also handles any exception classes derived from that class (but not exception classes from which it is derived). | 67% |
| | |  | f6 | All built-in, non-system-exiting exceptions are derived from this class. All user-defined exceptions should also be derived from this class. | 33% |
| 9 | Deux classes créées séparément avec le même nom ne sont jamais équivalentes sans lien d'héritage. | `python-doc-exceptions` | f8 | Two exception classes that are not related via subclassing are never equivalent, even if they have the same name. | 80% |
| | |  | f5 | The built-in exception classes can be subclassed to define new exceptions; programmers are encouraged to derive new exceptions from the Exception class or one of its subclasses, and not from BaseException. | 10% |
| 10 | Les exceptions personnalisées restent souvent simples et se limitent à quelques attributs pour transmettre ces détails au gestionnaire. | `python-doc-errors` | f2 | Exception classes can be defined which do anything any other class can do, but are usually kept simple, often only offering a number of attributes that allow information about the error to be extracted by handlers for t… | 36% |
| | |  | f1 | Programs may name their own exceptions by creating a new exception class (see Classes for more about Python classes). Exceptions should typically be derived from the Exception class, either directly or indirectly. | 9% |
| 11 | Python considère deux définitions séparées sans lien d'héritage comme deux types différents. | `python-doc-exceptions` | f8 | Two exception classes that are not related via subclassing are never equivalent, even if they have the same name. | 30% |
| | |  | f5 | The built-in exception classes can be subclassed to define new exceptions; programmers are encouraged to derive new exceptions from the Exception class or one of its subclasses, and not from BaseException. | 0% |

## Termes en gras absents du glossaire

- exception personnalisée
- CapWords
- sous-classe

## Sorties de commande sans date de relevé

- aucune
