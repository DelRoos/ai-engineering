# Tableau des faits — chainer-exceptions

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Pour relier proprement une nouvelle erreur à celle qui l'a provoquée, Python propose le **chaînage d'exceptions** (*exception chaining*). | `python-doc-errors-fr` | f13 | 8.5. Chaînage d'exceptions | 38% |
| 2 | Cette situation arrive dans un bloc , dans un bloc , ou dans un bloc . | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 33% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 0% |
| 3 | Python ne jette pas la première erreur à la poubelle. | `python-doc-errors` | f3 | During handling of the above exception, another exception occurred: | 20% |
| | |  | f9 | The above exception was the direct cause of the following exception: | 20% |
| 4 | Il attache automatiquement l'erreur précédente à la nouvelle exception, dans un attribut nommé ** **. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 38% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 12% |
| 5 | On appelle ce mécanisme l'enchaînement implicite, car tu n'as rien demandé de spécial. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 22% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 0% |
| 6 | Si cette nouvelle exception remonte jusqu'au sommet sans être attrapée, Python affiche les deux tracebacks l'un après l'autre. | `python-doc-errors` | f3 | During handling of the above exception, another exception occurred: | 36% |
| | |  | f9 | The above exception was the direct cause of the following exception: | 36% |
| 7 | Entre les deux, il écrit cette phrase exacte en anglais : « During handling of the above exception, another exception occurred: ». | `python-doc-errors` | f3 | During handling of the above exception, another exception occurred: | 67% |
| | |  | f9 | The above exception was the direct cause of the following exception: | 33% |
| 8 | ### L'enchaînement explicite avec Quand tu transformes une erreur technique en une erreur plus claire, la seconde est la conséquence directe de la première. | `python-doc-errors` | f4 | To indicate that an exception is a direct consequence of another, the raise statement allows an optional from clause: | 18% |
| | |  | f9 | The above exception was the direct cause of the following exception: | 9% |
| 9 | Pour le dire à Python, tu ajoutes la clause à ton instruction . | `python-doc-errors` | f3 | During handling of the above exception, another exception occurred: | 20% |
| | |  | f4 | To indicate that an exception is a direct consequence of another, the raise statement allows an optional from clause: | 20% |
| 10 | Tu écris alors . | `python-doc-errors` | f1 | If an unhandled exception occurs inside an except section, it will have the exception being handled attached to it and included in the error message: | 0% |
| | |  | f3 | During handling of the above exception, another exception occurred: | 0% |
| 11 | Python attend après une autre instance d'exception, ou une classe d'exception. | `python-ref-raise` | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 71% |
| | |  | f7 | If the second expression is an exception instance, it will be attached to the raised exception as the __cause__ attribute (which is writable). If the expression is an exception class, the class will be instantiated and … | 43% |
| 12 | Si tu donnes une classe, Python crée l'instance sans argument avant de l'attacher. | `python-ref-raise` | f7 | If the second expression is an exception instance, it will be attached to the raised exception as the __cause__ attribute (which is writable). If the expression is an exception class, the class will be instantiated and … | 25% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 12% |
| 13 | Dans les deux cas, il range cette cause dans l'attribut ** ** de la nouvelle exception. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 43% |
| | |  | f7 | If the second expression is an exception instance, it will be attached to the raised exception as the __cause__ attribute (which is writable). If the expression is an exception class, the class will be instantiated and … | 29% |
| 14 | Si la nouvelle exception n'est pas attrapée, Python affiche encore les deux tracebacks. | `python-ref-raise` | f8 | If the raised exception is not handled, both exceptions will be printed: | 56% |
| | |  | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 22% |
| 15 | Mais le message entre les deux change complètement. | `python-doc-errors` | f3 | During handling of the above exception, another exception occurred: | 50% |
| | |  | f9 | The above exception was the direct cause of the following exception: | 50% |
| 16 | Il écrit cette fois : « The above exception was the direct cause of the following exception: ». | `python-doc-errors` | f9 | The above exception was the direct cause of the following exception: | 75% |
| | |  | f3 | During handling of the above exception, another exception occurred: | 25% |
| 17 | Elle est la cause directe de l'erreur finale. | `python-doc-errors` | f4 | To indicate that an exception is a direct consequence of another, the raise statement allows an optional from clause: | 25% |
| | |  | f9 | The above exception was the direct cause of the following exception: | 25% |
| 18 | Python permet alors de désactiver l'affichage de la chaîne avec l'écriture . | `python-doc-errors` | f10 | It also allows disabling automatic exception chaining using the from None idiom: | 29% |
| | |  | f3 | During handling of the above exception, another exception occurred: | 14% |
| 19 | Python permet alors de désactiver l'affichage de la chaîne avec l'écriture . | `python-ref-raise` | f12b | Added the __suppress_context__ attribute to suppress automatic display of the exception context. | 29% |
| | |  | f8 | If the raised exception is not handled, both exceptions will be printed: | 14% |
| 20 | Depuis Python 3.3, la valeur est autorisée après . | `python-ref-raise` | f12 | Changed in version 3.3: None is now permitted as Y in raise X from Y. | 40% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 20% |
| 21 | Elle active un indicateur interne nommé sur la nouvelle exception. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 33% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 17% |
| 22 | Lorsque est actif, Python n'affiche pas le traceback de l'erreur précédente. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 14% |
| | |  | f8 | If the raised exception is not handled, both exceptions will be printed: | 14% |
| 23 | Seule la nouvelle exception apparaît à l'écran. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 40% |
| | |  | f6 | The from clause is used for exception chaining: if given, the second expression must be another exception class or instance. | 20% |
| 24 | En Python, avec , l'attribut garde toujours l'erreur d'origine en mémoire, mais cache simplement son affichage. | `python-ref-raise` | f2 | A similar mechanism works implicitly if a new exception is raised when an exception is already being handled. An exception may be handled when an except or finally clause, or a with statement, is used. The previous exce… | 9% |
| | |  | f7 | If the second expression is an exception instance, it will be attached to the raised exception as the __cause__ attribute (which is writable). If the expression is an exception class, the class will be instantiated and … | 9% |

## Termes en gras absents du glossaire

- chaînage d'exceptions
- `__context__`
- `__cause__`

## Sorties de commande sans date de relevé

- aucune
