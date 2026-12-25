# Tableau des faits — lire-erreur

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Deux grandes familles : syntaxe ou exécution Python distingue deux sortes d'erreurs très différentes : les erreurs de syntaxe et les exceptions. | `python-doc-tutorial-errors` | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 62% |
| | |  | f4 | Even if a statement or expression is syntactically correct, it may cause an error when an attempt is made to execute it. Errors detected during execution are called exceptions | 15% |
| 2 | Une erreur de syntaxe ( , ou sa variante ) arrive avant le démarrage du programme. | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 29% |
| | |  | f3 | The file name (<stdin> in our example) and line number are printed so you know where to look in case the input came from a file. | 29% |
| 3 | Une erreur de syntaxe ( , ou sa variante ) arrive avant le démarrage du programme. | `python-doc-exceptions` | f12 | In either case, the exception itself is always shown after any chained exceptions so that the final line of the traceback always shows the last exception that was raised. | 0% |
| | |  | f13 | Add the string note to the exception’s notes which appear in the standard traceback after the exception string. | 0% |
| 4 | Dans ce cas, Python affiche le fichier, le numéro de ligne et la ligne fautive. | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 43% |
| | |  | f3 | The file name (<stdin> in our example) and line number are printed so you know where to look in case the input came from a file. | 43% |
| 5 | Il place aussi des flèches sous l'endroit détecté. | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 50% |
| | |  | f6 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. In general it contains a stack traceback listing source lines | 17% |
| 6 | À l'inverse, un code bien écrit sur le plan grammatical peut échouer pendant qu'il tourne. | `python-doc-tutorial-errors` | f3 | The file name (<stdin> in our example) and line number are printed so you know where to look in case the input came from a file. | 9% |
| | |  | f4 | Even if a statement or expression is syntactically correct, it may cause an error when an attempt is made to execute it. Errors detected during execution are called exceptions | 9% |
| 7 | Une erreur détectée pendant l'exécution s'appelle une **exception** (*exception*). | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 33% |
| | |  | f4 | Even if a statement or expression is syntactically correct, it may cause an error when an attempt is made to execute it. Errors detected during execution are called exceptions | 33% |
| 8 | Il affiche alors un **traceback** (en français : trace d'appels). | `python-doc-tutorial-errors` | f6 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. In general it contains a stack traceback listing source lines | 33% |
| | |  | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 17% |
| 9 | ### Lire un traceback de bas en haut Un traceback montre le contexte complet du plantage. | `python-doc-tutorial-errors` | f6 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. In general it contains a stack traceback listing source lines | 38% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 0% |
| 10 | Commence par la toute dernière ligne.** C'est elle qui indique *ce qui* s'est passé. | `python-doc-tutorial-errors` | f5 | The last line of the error message indicates what happened. Exceptions come in different types, and the type is printed as part of the message | 62% |
| | |  | f6 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. In general it contains a stack traceback listing source lines | 38% |
| 11 | Le plus souvent, un deux-points suit avec un détail précis. | `python-doc-tutorial-errors` | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 17% |
| | |  | f5 | The last line of the error message indicates what happened. Exceptions come in different types, and the type is printed as part of the message | 17% |
| 12 | S'il y a des notes d'exception, cette ligne se trouve juste au-dessus des notes. | `python-doc-exceptions` | f13 | Add the string note to the exception’s notes which appear in the standard traceback after the exception string. | 29% |
| | |  | f12 | In either case, the exception itself is always shown after any chained exceptions so that the final line of the traceback always shows the last exception that was raised. | 14% |
| 13 | L'en-tête tout en haut dit . | `python-doc-traceback` | f7 | if tb is not None, it prints a header Traceback (most recent call last): | 40% |
| | |  | f8 | A “pre-processed” stack trace entry is a FrameSummary object with attributes representing the information that is usually printed for a stack trace. | 0% |
| 14 | Une frame donne quatre repères : le fichier, la ligne, la fonction et le code exécuté. | `python-doc-traceback` | f8 | A “pre-processed” stack trace entry is a FrameSummary object with attributes representing the information that is usually printed for a stack trace. | 44% |
| | |  | f7 | if tb is not None, it prints a header Traceback (most recent call last): | 0% |
| 15 | Si le code tourne hors d'une fonction, la frame affiche . | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 29% |
| | |  | f10 | During handling of the above exception, another exception occurred: | 29% |
| 16 | En mode interactif, le fichier s'affiche (ou depuis Python 3.13). | `python-doc-tutorial-errors` | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 17% |
| | |  | f3 | The file name (<stdin> in our example) and line number are printed so you know where to look in case the input came from a file. | 17% |
| 17 | Depuis Python 3.11, l'interpréteur ajoute des signes et sous la ligne fautive. | `python-doc-311` | f9 | When printing tracebacks, the interpreter will now point to the exact expression that caused the error, instead of just the line. | 50% |
| 18 | Ils soulignent exactement la sous-expression qui a provoqué l'exception. | `python-doc-311` | f9 | When printing tracebacks, the interpreter will now point to the exact expression that caused the error, instead of just the line. | 17% |
| 19 | Python écrit quand une erreur éclate pendant le traitement d'une autre. | `python-doc-tutorial-errors` | f10 | During handling of the above exception, another exception occurred: | 56% |
| | |  | f11 | The above exception was the direct cause of the following exception: | 33% |
| 20 | Il écrit quand une erreur en provoque directement une autre. | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 17% |
| | |  | f3 | The file name (<stdin> in our example) and line number are printed so you know where to look in case the input came from a file. | 17% |
| 21 | La dernière ligne d'exception reste toujours celle tout en bas. | `python-doc-exceptions` | f12 | In either case, the exception itself is always shown after any chained exceptions so that the final line of the traceback always shows the last exception that was raised. | 38% |
| | |  | f13 | Add the string note to the exception’s notes which appear in the standard traceback after the exception string. | 0% |
| 22 | Enfin, depuis Python 3.11, un programme peut ajouter des notes textuelles à une exception. | `python-doc-exceptions` | f13 | Add the string note to the exception’s notes which appear in the standard traceback after the exception string. | 56% |
| | |  | f12 | In either case, the exception itself is always shown after any chained exceptions so that the final line of the traceback always shows the last exception that was raised. | 11% |
| 23 | Ces notes s'affichent juste sous le message de l'exception. | `python-doc-exceptions` | f13 | Add the string note to the exception’s notes which appear in the standard traceback after the exception string. | 67% |
| | |  | f12 | In either case, the exception itself is always shown after any chained exceptions so that the final line of the traceback always shows the last exception that was raised. | 17% |
| 24 | Elles donnent du contexte. | `python-doc-tutorial-errors` | f6 | The preceding part of the error message shows the context where the exception occurred, in the form of a stack traceback. In general it contains a stack traceback listing source lines | 50% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 0% |
| 25 | **Cause** : l'analyseur signale l'endroit où il voit que la syntaxe ne colle plus. | `python-doc-tutorial-errors` | f2 | The parser repeats the offending line and displays little arrows pointing at the place where the error was detected. Note that this is not always the place that needs to be fixed. | 43% |
| | |  | f1 | There are (at least) two distinguishable kinds of errors: syntax errors and exceptions. | 14% |

## Termes en gras absents du glossaire

- pile d'appels
- frame

## Sorties de commande sans date de relevé

- aucune
