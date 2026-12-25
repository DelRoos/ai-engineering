# Tableau des faits — else-finally

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Isoler le succès avec Tu peux ajouter une clause facultative après toutes les clauses . | `python-doc-errors` | f1 | The try … except statement has an optional else clause, which, when present, must follow all except clauses. | 44% |
| | |  | f4 | The try statement has another optional clause which is intended to define clean-up actions that must be executed under all circumstances. | 22% |
| 2 | Python exécute ce bloc si se termine sans lever d'exception ni sortir plus tôt. | `python-doc-errors` | f9 | If the finally clause executes a break, continue or return statement, exceptions are not re-raised. This can be confusing and is therefore discouraged. From version 3.14 the compiler emits a SyntaxWarning for it (see PE… | 25% |
| | |  | f2 | It is useful for code that must be executed if the try clause does not raise an exception. | 12% |
| 3 | Python exécute ce bloc si se termine sans lever d'exception ni sortir plus tôt. | `python-ref-try` | f15 | The try clause is executed, including any except and else clauses. If an exception occurs in any of the clauses and is not handled, the exception is temporarily saved. The finally clause is executed. If there is a saved… | 25% |
| | |  | f16 | Changed in version 3.14: The compiler emits a SyntaxWarning when a return, break or continue appears in a finally block (see PEP 765). | 25% |
| 4 | Plus précisément, Python saute le bloc si exécute un , un ou un . | `python-ref-try` | f15 | The try clause is executed, including any except and else clauses. If an exception occurs in any of the clauses and is not handled, the exception is temporarily saved. The finally clause is executed. If there is a saved… | 40% |
| | |  | f16 | Changed in version 3.14: The compiler emits a SyntaxWarning when a return, break or continue appears in a finally block (see PEP 765). | 40% |
| 5 | Tu risques alors d'attraper par accident une exception venue d'ailleurs. | `python-doc-errors` | f3 | The use of the else clause is better than adding additional code to the try clause because it avoids accidentally catching an exception that wasn’t raised by the code being protected by the try … except statement. | 43% |
| | |  | f2 | It is useful for code that must be executed if the try clause does not raise an exception. | 14% |
| 6 | Si une erreur survient dans , les clauses qui le précèdent ne l'attrapent pas. | `python-ref-try` | f15 | The try clause is executed, including any except and else clauses. If an exception occurs in any of the clauses and is not handled, the exception is temporarily saved. The finally clause is executed. If there is a saved… | 40% |
| | |  | f11 | The optional else clause is executed if the control flow leaves the try suite, no exception was raised, and no return, continue, or break statement was executed. Exceptions in the else clause are not handled by the prec… | 20% |
| 7 | ### Garantir le nettoyage avec La clause sert à définir une **action de nettoyage** (*clean-up action*). | `python-doc-errors-fr` | f14 | L'instruction try a une autre clause optionnelle qui est destinée à définir des actions de nettoyage devant être exécutées dans certaines circonstances. | 43% |
| 8 | Cette action doit s'exécuter dans toutes les circonstances. | `python-doc-errors` | f1 | The try … except statement has an optional else clause, which, when present, must follow all except clauses. | 40% |
| | |  | f2 | It is useful for code that must be executed if the try clause does not raise an exception. | 40% |
| 9 | Il se place toujours en dernier dans l'instruction . | `python-ref-try` | f12 | try1_stmt: "try" ":" suite ("except" [expression ["as" identifier]] ":" suite)+ ["else" ":" suite] ["finally" ":" suite] | 50% |
| | |  | f11 | The optional else clause is executed if the control flow leaves the try suite, no exception was raised, and no return, continue, or break statement was executed. Exceptions in the else clause are not handled by the prec… | 0% |
| 10 | Quand une clause est présente, Python l'exécute en dernier avant de quitter . | `python-doc-errors` | f5 | If a finally clause is present, the finally clause will execute as the last task before the try statement completes. The finally clause runs whether or not the try statement produces an exception. | 50% |
| | |  | f7 | If the try statement reaches a break, continue or return statement, the finally clause will execute just prior to the break, continue or return statement’s execution. | 25% |
| 11 | - Une erreur n'est pas attrapée : Python la met de côté, exécute , puis la relance. | `python-doc-errors` | f9 | If the finally clause executes a break, continue or return statement, exceptions are not re-raised. This can be confusing and is therefore discouraged. From version 3.14 the compiler emits a SyntaxWarning for it (see PE… | 22% |
| | |  | f6 | If the exception is not handled by an except clause, the exception is re-raised after the finally clause has been executed. | 11% |
| 12 | - Une erreur n'est pas attrapée : Python la met de côté, exécute , puis la relance. | `python-ref-try` | f15 | The try clause is executed, including any except and else clauses. If an exception occurs in any of the clauses and is not handled, the exception is temporarily saved. The finally clause is executed. If there is a saved… | 44% |
| | |  | f12 | try1_stmt: "try" ":" suite ("except" [expression ["as" identifier]] ":" suite)+ ["else" ":" suite] ["finally" ":" suite] | 11% |
| 13 | - Le bloc atteint , ou : Python exécute juste avant de sortir. | `python-doc-errors` | f7 | If the try statement reaches a break, continue or return statement, the finally clause will execute just prior to the break, continue or return statement’s execution. | 57% |
| | |  | f5 | If a finally clause is present, the finally clause will execute as the last task before the try statement completes. The finally clause runs whether or not the try statement produces an exception. | 29% |
| 14 | Même si une nouvelle erreur survient dans ou dans , Python exécute d'abord . | `python-doc-errors` | f9 | If the finally clause executes a break, continue or return statement, exceptions are not re-raised. This can be confusing and is therefore discouraged. From version 3.14 the compiler emits a SyntaxWarning for it (see PE… | 29% |
| | |  | f6b | An exception could occur during execution of an except or else clause. Again, the exception is re-raised after the finally clause has been executed. | 14% |
| 15 | Même si une nouvelle erreur survient dans ou dans , Python exécute d'abord . | `python-ref-try` | f15 | The try clause is executed, including any except and else clauses. If an exception occurs in any of the clauses and is not handled, the exception is temporarily saved. The finally clause is executed. If there is a saved… | 43% |
| | |  | f12 | try1_stmt: "try" ":" suite ("except" [expression ["as" identifier]] ":" suite)+ ["else" ":" suite] ["finally" ":" suite] | 14% |
| 16 | L'erreur est ensuite relancée juste après ce nettoyage. | `python-doc-errors` | f6 | If the exception is not handled by an except clause, the exception is re-raised after the finally clause has been executed. | 33% |
| | |  | f6b | An exception could occur during execution of an except or else clause. Again, the exception is re-raised after the finally clause has been executed. | 33% |
| 17 | Tu peux aussi écrire suivi directement de , sans aucune clause . | `python-ref-try` | f12 | try1_stmt: "try" ":" suite ("except" [expression ["as" identifier]] ":" suite)+ ["else" ":" suite] ["finally" ":" suite] | 29% |
| | |  | f12b | try3_stmt: "try" ":" suite "finally" ":" suite | 29% |
| 18 | Cette clause le fait que l'opération ait réussi ou échoué. | `python-doc-errors` | f1 | The try … except statement has an optional else clause, which, when present, must follow all except clauses. | 17% |
| | |  | f2 | It is useful for code that must be executed if the try clause does not raise an exception. | 17% |
| 19 | Les informations de l'exception mise en attente ne sont pas accessibles dans ce bloc. | `python-ref-try` | f13 | The exception information is not available to the program during execution of the finally clause. | 67% |
| | |  | f16 | Changed in version 3.14: The compiler emits a SyntaxWarning when a return, break or continue appears in a finally block (see PEP 765). | 17% |
| 20 | Si tu places dans , sa valeur remplace celle du de . | `python-doc-errors` | f8 | If a finally clause includes a return statement, the returned value will be the one from the finally clause’s return statement, not the value from the try clause’s return statement. | 50% |
| | |  | f7 | If the try statement reaches a break, continue or return statement, the finally clause will execute just prior to the break, continue or return statement’s execution. | 25% |
| 21 | Pire encore, si une exception était en attente, ce l'efface silencieusement. | `python-doc-errors` | f2 | It is useful for code that must be executed if the try clause does not raise an exception. | 14% |
| | |  | f3 | The use of the else clause is better than adding additional code to the try clause because it avoids accidentally catching an exception that wasn’t raised by the code being protected by the try … except statement. | 14% |
| 22 | Depuis Python 3.14, écrire , ou dans émet en plus un . | `python-doc-errors` | f9 | If the finally clause executes a break, continue or return statement, exceptions are not re-raised. This can be confusing and is therefore discouraged. From version 3.14 the compiler emits a SyntaxWarning for it (see PE… | 75% |
| | |  | f1 | The try … except statement has an optional else clause, which, when present, must follow all except clauses. | 0% |
| 23 | Depuis Python 3.14, écrire , ou dans émet en plus un . | `python-ref-try` | f16 | Changed in version 3.14: The compiler emits a SyntaxWarning when a return, break or continue appears in a finally block (see PEP 765). | 75% |
| | |  | f12 | try1_stmt: "try" ":" suite ("except" [expression ["as" identifier]] ":" suite)+ ["else" ":" suite] ["finally" ":" suite] | 25% |
| 24 | Comme s'exécute en dernier, son écrase le de et toute exception en attente. | `python-doc-errors` | f5 | If a finally clause is present, the finally clause will execute as the last task before the try statement completes. The finally clause runs whether or not the try statement produces an exception. | 43% |
| | |  | f2 | It is useful for code that must be executed if the try clause does not raise an exception. | 14% |

## Termes en gras absents du glossaire

- action de nettoyage
- `finally`

## Sorties de commande sans date de relevé

- aucune
