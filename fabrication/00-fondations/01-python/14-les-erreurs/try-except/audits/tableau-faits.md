# Tableau des faits — try-except

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python lève une **exception** (*exception*), une erreur détectée pendant l'exécution. | `python-doc-errors` | f0 | Errors detected during execution are called exceptions and are not unconditionally fatal: | 71% |
| | |  | f1 | First, the try clause (the statement(s) between the try and except keywords) is executed. | 14% |
| 2 | Bloc : Python exécute d'abord la **clause** (*clause*) , le bloc indenté entre et . | `python-doc-errors` | f1 | First, the try clause (the statement(s) between the try and except keywords) is executed. | 71% |
| | |  | f2 | If no exception occurs, the except clause is skipped and execution of the try statement is finished. | 29% |
| 3 | : si aucune erreur ne survient, Python saute tout le bloc et passe à l'étape 5. | `python-doc-errors` | f2 | If no exception occurs, the except clause is skipped and execution of the try statement is finished. | 33% |
| | |  | f3 | If an exception occurs during execution of the try clause, the rest of the clause is skipped. Then, if its type matches the exception named after the except keyword, the except clause is executed, and then execution con… | 22% |
| 4 | Python vérifie si le type de l'erreur correspond au type nommé après ; sinon, l'erreur se propage hors du bloc. | `python-doc-errors` | f3 | If an exception occurs during execution of the try clause, the rest of the clause is skipped. Then, if its type matches the exception named after the except keyword, the except clause is executed, and then execution con… | 36% |
| | |  | f1 | First, the try clause (the statement(s) between the try and except keywords) is executed. | 9% |
| 5 | Bloc : si le type correspond, Python exécute les instructions du bloc . | `python-doc-errors` | f1 | First, the try clause (the statement(s) between the try and except keywords) is executed. | 50% |
| | |  | f3 | If an exception occurs during execution of the try clause, the rest of the clause is skipped. Then, if its type matches the exception named after the except keyword, the except clause is executed, and then execution con… | 50% |
| 6 | Continuer : le programme reprend son cours juste après toute la structure / . | `python-doc-errors` | f3 | If an exception occurs during execution of the try clause, the rest of the clause is skipped. Then, if its type matches the exception named after the except keyword, the except clause is executed, and then execution con… | 25% |
| | |  | f0 | Errors detected during execution are called exceptions and are not unconditionally fatal: | 12% |
| 7 | Il attrape aussi les exceptions levées dans les fonctions appelées depuis ce bloc. | `python-doc-errors` | f5 | Exception handlers do not handle only exceptions that occur immediately in the try clause, but also those that occur inside functions that are called (even indirectly) in the try clause. | 88% |
| | |  | f11 | However, it is good practice to be as specific as possible with the types of exceptions that we intend to handle, and to allow any unexpected exceptions to propagate on. | 25% |
| 8 | Sinon, l'exception reste non gérée et affiche le traceback (en français : trace d'appels) habituel. | `python-doc-errors` | f4 | If an exception occurs which does not match the exception named in the except clause, it is passed on to outer try statements; if no handler is found, it is an unhandled exception and execution stops with an error messa… | 36% |
| | |  | f3 | If an exception occurs during execution of the try clause, the rest of the clause is skipped. Then, if its type matches the exception named after the except keyword, the except clause is executed, and then execution con… | 18% |
| 9 | Tu peux ranger l'objet exception dans une variable avec , par exemple . | `python-doc-errors` | f6 | The except clause may specify a variable after the exception name. The variable is bound to the exception instance which typically has an args attribute that stores the arguments. For convenience, builtin exception type… | 50% |
| | |  | f0 | Errors detected during execution are called exceptions and are not unconditionally fatal: | 17% |
| 10 | Tu n'as donc pas besoin de fouiller dans pour lire le message. | `python-doc-errors` | f4 | If an exception occurs which does not match the exception named in the except clause, it is passed on to outer try statements; if no handler is found, it is an unhandled exception and execution stops with an error messa… | 17% |
| | |  | f0 | Errors detected during execution are called exceptions and are not unconditionally fatal: | 0% |
| 11 | Cela évite de retenir en mémoire les variables locales liées à la trace d'appels. | `python-ref-try` | f7 | Exceptions are cleared because with the traceback attached to them, they form a reference cycle with the stack frame, keeping all locals in that frame alive until the next garbage collection occurs. | 78% |
| | |  | f9 | An expression-less except clause, if present, must be last; it matches any exception. | 0% |
| 12 | Cette clause sans expression attrape absolument toutes les exceptions. | `python-ref-try` | f9 | An expression-less except clause, if present, must be last; it matches any exception. | 50% |
| | |  | f7 | Exceptions are cleared because with the traceback attached to them, they form a reference cycle with the stack frame, keeping all locals in that frame alive until the next garbage collection occurs. | 17% |
| 13 | Pourtant, le guide officiel PEP 8 déconseille fortement cette écriture. | `pep8` | f10 | A bare except: clause will catch SystemExit and KeyboardInterrupt exceptions, making it harder to interrupt a program with Control-C, and can disguise other problems. If you want to catch all exceptions that signal prog… | 14% |
| | |  | f12 | Additionally, for all try/except clauses, limit the try clause to the absolute minimum amount of code necessary. Again, this avoids masking bugs: | 14% |
| 14 | Au-dessus d'elle se trouve , la famille mère de toutes les exceptions. | `python-doc-errors` | f8 | BaseException is the common base class of all exceptions. One of its subclasses, Exception, is the base class of all the non-fatal exceptions. Exceptions which are not subclasses of Exception are not typically handled, … | 43% |
| | |  | f0 | Errors detected during execution are called exceptions and are not unconditionally fatal: | 14% |
| 15 | C'est aussi le cas de quand tu appuies sur pour stopper un script. | `python-doc-errors` | f5 | Exception handlers do not handle only exceptions that occur immediately in the try clause, but also those that occur inside functions that are called (even indirectly) in the try clause. | 14% |
| | |  | f11 | However, it is good practice to be as specific as possible with the types of exceptions that we intend to handle, and to allow any unexpected exceptions to propagate on. | 14% |
| 16 | Un nu équivaut à écrire . | `pep8` | f10 | A bare except: clause will catch SystemExit and KeyboardInterrupt exceptions, making it harder to interrupt a program with Control-C, and can disguise other problems. If you want to catch all exceptions that signal prog… | 0% |
| | |  | f12 | Additionally, for all try/except clauses, limit the try clause to the absolute minimum amount of code necessary. Again, this avoids masking bugs: | 0% |
| 17 | Ainsi, les erreurs imprévues remontent et te montrent le vrai problème. | `python-doc-errors` | f5 | Exception handlers do not handle only exceptions that occur immediately in the try clause, but also those that occur inside functions that are called (even indirectly) in the try clause. | 14% |
| | |  | f11 | However, it is good practice to be as specific as possible with the types of exceptions that we intend to handle, and to allow any unexpected exceptions to propagate on. | 14% |
| 18 | Ne place sous que la ou les lignes qui risquent vraiment de lever cette exception. | `pep8` | f10 | A bare except: clause will catch SystemExit and KeyboardInterrupt exceptions, making it harder to interrupt a program with Control-C, and can disguise other problems. If you want to catch all exceptions that signal prog… | 14% |
| | |  | f12 | Additionally, for all try/except clauses, limit the try clause to the absolute minimum amount of code necessary. Again, this avoids masking bugs: | 0% |
| 19 | **Cause :** Une clause sans nom d'exception attrape tout, y compris et . | `pep8` | f10 | A bare except: clause will catch SystemExit and KeyboardInterrupt exceptions, making it harder to interrupt a program with Control-C, and can disguise other problems. If you want to catch all exceptions that signal prog… | 29% |
| | |  | f12 | Additionally, for all try/except clauses, limit the try clause to the absolute minimum amount of code necessary. Again, this avoids masking bugs: | 14% |
| 20 | Le gestionnaire attrape alors une erreur venue d'une autre ligne. | `pep8` | f10 | A bare except: clause will catch SystemExit and KeyboardInterrupt exceptions, making it harder to interrupt a program with Control-C, and can disguise other problems. If you want to catch all exceptions that signal prog… | 12% |
| | |  | f12 | Additionally, for all try/except clauses, limit the try clause to the absolute minimum amount of code necessary. Again, this avoids masking bugs: | 0% |

## Termes en gras absents du glossaire

- (essayer) et
- gestionnaire d'exception

## Sorties de commande sans date de relevé

- aucune
