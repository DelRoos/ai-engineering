# Tableau des faits — assert

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle pose une **assertion** (*assertion*), c'est-à-dire une condition que ton programme tient pour vraie. | `python-ref-assert` | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 12% |
| | |  | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 0% |
| 2 | ### Comment fonctionne L'instruction s'écrit avec une condition, ou toute expression évaluée comme vraie ou fausse. | `python-ref-assert` | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 9% |
| | |  | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 9% |
| 3 | Tu peux ajouter une virgule et un message d'erreur après cette expression. | `python-ref-assert` | f6 | Note that it is unnecessary to include the source code for the expression that failed in the error message; it will be displayed as part of the stack trace. | 43% |
| | |  | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 14% |
| 4 | Il lève alors l'exception **AssertionError**, qui signale l'échec d'une assertion. | `python-doc-exceptions` | f8 | Raised when an assert statement fails. | 25% |
| | |  | f9 | All built-in, non-system-exiting exceptions are derived from this class. | 0% |
| 5 | Dans sa forme simple, vérifie uniquement la vérité de . | `python-ref-assert` | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 40% |
| | |  | f3 | The extended form, assert expression1, expression2, is equivalent to if __debug__: if not expression1: raise AssertionError(expression2) | 20% |
| 6 | Dans sa forme étendue, transmet comme argument à . | `python-ref-assert` | f3 | The extended form, assert expression1, expression2, is equivalent to if __debug__: if not expression1: raise AssertionError(expression2) | 40% |
| | |  | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 20% |
| 7 | Python affiche déjà le code de l'expression qui a échoué dans la trace d'appels. | `python-ref-assert` | f6 | Note that it is unnecessary to include the source code for the expression that failed in the error message; it will be displayed as part of the stack trace. | 50% |
| | |  | f5 | The current code generator emits no code for an assert statement when optimization is requested at compile time. | 25% |
| 8 | En Python, toutes les exceptions intégrées non fatales héritent de . | `python-doc-exceptions` | f9 | All built-in, non-system-exiting exceptions are derived from this class. | 57% |
| | |  | f8 | Raised when an assert statement fails. | 0% |
| 9 | L'instruction équivaut à tester d'abord la constante intégrée . | `python-ref-assert` | f4 | In the current implementation, the built-in variable __debug__ is True under normal circumstances, False when optimization is requested (command line option -O). | 33% |
| | |  | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 17% |
| 10 | Si vaut , Python teste et lève quand est fausse. | `python-ref-assert` | f4 | In the current implementation, the built-in variable __debug__ is True under normal circumstances, False when optimization is requested (command line option -O). | 33% |
| | |  | f5 | The current code generator emits no code for an assert statement when optimization is requested at compile time. | 33% |
| 11 | La valeur de est fixée une seule fois au démarrage de l'interpréteur. | `python-ref-assert` | f7 | Assignments to __debug__ are illegal. The value for the built-in variable is determined when the interpreter starts. | 67% |
| | |  | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 0% |
| 12 | En fonctionnement normal, elle vaut . | `python-ref-assert` | f4 | In the current implementation, the built-in variable __debug__ is True under normal circumstances, False when optimization is requested (command line option -O). | 100% |
| | |  | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 0% |
| 13 | Tenter de réaffecter déclenche une . | `python-doc-constants` | f12 | The names None, False, True and __debug__ cannot be reassigned (assignments to them, even as an attribute name, raise SyntaxError), so they can be considered “true” constants. | 33% |
| 14 | Si tu lances ton script avec l'option ( ), passe à . | `python-ref-assert` | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 0% |
| | |  | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 0% |
| 15 | Python n'émet alors aucun code pour les instructions quand il prépare le programme avant l'exécution. | `python-ref-assert` | f5 | The current code generator emits no code for an assert statement when optimization is requested at compile time. | 55% |
| | |  | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 9% |
| 16 | Il en va de même pour tout bloc placé sous , utilisé par exemple pour afficher des journaux de débogage détaillés. | `python-doc-cmdline` | f10 | Remove assert statements and any code conditional on the value of __debug__. | 9% |
| | |  | f11 | Do -O and also discard docstrings. | 0% |
| 17 | Tu peux aussi activer ce mode optimisé avec la variable d'environnement . | `python-doc-cmdline` | f13 | If this is set to a non-empty string it is equivalent to specifying the -O option. If set to an integer, it is equivalent to specifying -O multiple times. | 29% |
| | |  | f10 | Remove assert statements and any code conditional on the value of __debug__. | 0% |
| 18 | Par exemple, équivaut à , et équivaut à . | `python-doc-cmdline` | f13 | If this is set to a non-empty string it is equivalent to specifying the -O option. If set to an integer, it is equivalent to specifying -O multiple times. | 50% |
| | |  | f10 | Remove assert statements and any code conditional on the value of __debug__. | 0% |
| 19 | L'option applique et supprime en plus les docstrings. | `python-doc-cmdline` | f11 | Do -O and also discard docstrings. | 100% |
| | |  | f10 | Remove assert statements and any code conditional on the value of __debug__. | 50% |
| 20 | Avec , l'appel à ne serait même plus exécuté. | `python-ref-assert` | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 0% |
| | |  | f2 | The simple form, assert expression, is equivalent to if __debug__: if not expression: raise AssertionError | 0% |
| 21 | Si tu les vérifies avec , un lancement avec supprime toute protection. | `python-doc-cmdline` | f10 | Remove assert statements and any code conditional on the value of __debug__. | 20% |
| | |  | f11 | Do -O and also discard docstrings. | 20% |
| 22 | L'analogie s'arrête sur un point : l'option efface toutes les assertions d'un coup sans toucher au code source. | `python-ref-assert` | f6 | Note that it is unnecessary to include the source code for the expression that failed in the error message; it will be displayed as part of the stack trace. | 17% |
| | |  | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 8% |
| 23 | Or l'option supprime toutes les assertions à la compilation. | `python-ref-assert` | f1 | Assert statements are a convenient way to insert debugging assertions into a program: | 20% |
| | |  | f5 | The current code generator emits no code for an assert statement when optimization is requested at compile time. | 20% |
| 24 | Or l'option supprime toutes les assertions à la compilation. | `python-doc-cmdline` | f10 | Remove assert statements and any code conditional on the value of __debug__. | 40% |
| | |  | f11 | Do -O and also discard docstrings. | 40% |

## Termes en gras absents du glossaire

- assert
- assertion
- AssertionError
- `assert`

## Sorties de commande sans date de relevé

- aucune
