# Tableau des faits — operateurs

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | En Python, la division classique renvoie toujours un nombre à virgule flottante ( ). | `python-tutorial-intro` | f1 | Division (/) always returns a float. | 88% |
| | |  | f2 | To do floor division and get an integer result you can use the // operator; to calculate the remainder you can use %: | 12% |
| 2 | Elle calcule le quotient entier d'une division. | `python-tutorial-intro` | f2 | To do floor division and get an integer result you can use the // operator; to calculate the remainder you can use %: | 40% |
| | |  | f1 | Division (/) always returns a float. | 20% |
| 3 | Si les deux opérandes sont des entiers ( ), le résultat est un . | `python-stdtypes` | f4 | For operands of type int, the result has type int. For operands of type float, the result has type float. | 50% |
| | |  | f8 | if either argument is a complex or a floating-point number, the other is converted to a floating-point number; | 50% |
| 4 | Si les opérandes sont des flottants ( ), le résultat reste un . | `python-stdtypes` | f4 | For operands of type int, the result has type int. For operands of type float, the result has type float. | 50% |
| | |  | f5 | The result is always rounded towards minus infinity: 1//2 is 0, (-1)//2 is -1, 1//(-2) is -1, and (-1)//(-2) is 0. | 25% |
| 5 | Python convertit d'abord l'entier en avant de faire le calcul. | `python-stdtypes` | f8 | if either argument is a complex or a floating-point number, the other is converted to a floating-point number; | 57% |
| | |  | f6 | Python defines pow(0, 0) and 0 ** 0 to be 1, as is common for programming languages. | 14% |
| 6 | En Python, le résultat de est toujours arrondi vers moins l'infini. | `python-stdtypes` | f5 | The result is always rounded towards minus infinity: 1//2 is 0, (-1)//2 is -1, 1//(-2) is -1, and (-1)//(-2) is 0. | 86% |
| | |  | f4 | For operands of type int, the result has type int. For operands of type float, the result has type float. | 14% |
| 7 | Ainsi, donne , et non . | `python-stdtypes` | f4 | For operands of type int, the result has type int. For operands of type float, the result has type float. | 0% |
| | |  | f5 | The result is always rounded towards minus infinity: 1//2 is 0, (-1)//2 is -1, 1//(-2) is -1, and (-1)//(-2) is 0. | 0% |
| 8 | De même, donne , et donne . | `python-stdtypes` | f4 | For operands of type int, the result has type int. For operands of type float, the result has type float. | 0% |
| | |  | f5 | The result is always rounded towards minus infinity: 1//2 is 0, (-1)//2 is -1, 1//(-2) is -1, and (-1)//(-2) is 0. | 0% |
| 9 | L'opérateur , appelé **modulo** (*modulo*), calcule le reste de la division entière. | `python-tutorial-intro` | f2 | To do floor division and get an integer result you can use the // operator; to calculate the remainder you can use %: | 71% |
| | |  | f1 | Division (/) always returns a float. | 14% |
| 10 | Comme pour , la présence d'un produit un résultat de type . | `python-stdtypes` | f4 | For operands of type int, the result has type int. For operands of type float, the result has type float. | 33% |
| | |  | f5 | The result is always rounded towards minus infinity: 1//2 is 0, (-1)//2 is -1, 1//(-2) is -1, and (-1)//(-2) is 0. | 17% |
| 11 | En Python, on utilise deux étoiles collées : l'opérateur . | `python-tutorial-intro` | f3 | With Python, it is possible to use the ** operator to calculate powers | 33% |
| | |  | f2 | To do floor division and get an integer result you can use the // operator; to calculate the remainder you can use %: | 17% |
| 12 | Enfin, par convention, Python définit égal à . | `python-stdtypes` | f6 | Python defines pow(0, 0) and 0 ** 0 to be 1, as is common for programming languages. | 20% |
| | |  | f8 | if either argument is a complex or a floating-point number, the other is converted to a floating-point number; | 20% |
| 13 | Sinon, Python s'arrête aussitôt et lève une exception **ZeroDivisionError**. | `python-exceptions` | f7 | Raised when the second argument of a division or modulo operation is zero. | 57% |
| 14 | C'est un opérateur bit à bit (OU exclusif) qui compare les bits de deux entiers. | `python-stdtypes` | f9 | bitwise exclusive or of x and y | 50% |
| | |  | f8 | if either argument is a complex or a floating-point number, the other is converted to a floating-point number; | 12% |

## Termes en gras absents du glossaire

- opérateur
- opérandes
- division entière
- modulo
- ZeroDivisionError

## Sorties de commande sans date de relevé

- aucune
