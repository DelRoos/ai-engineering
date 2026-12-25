# Tableau des faits — nombres

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Deux types de nombres pour le quotidien Python propose trois types numériques différents : les entiers, les nombres à virgule flottante et les nombres complexes. | `python-stdtypes` | f4 | There are three distinct numeric types: integers, floating-point numbers, and complex numbers. In addition, Booleans are a subtype of integers. | 69% |
| | |  | f7 | when a binary arithmetic operator has operands of different built-in numeric types, the operand with the “narrower” type is widened to that of the other: | 31% |
| 2 | Le type **int** (de l'anglais *integer*) sert à représenter les nombres entiers, sans partie après la virgule. | `python-tutorial-intro` | f1 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 55% |
| | |  | f3 | There is full support for floating point; operators with mixed type operands convert the integer operand to floating point: | 27% |
| 3 | En réalité, quand tu écris , Python lit le signe moins puis l'entier . | `python-lexical` | f9 | Numeric literals do not include a sign; a phrase like -1 is actually an expression composed of the unary operator ‘-’ and the literal 1. | 11% |
| | |  | f10 | There is no limit for the length of integer literals apart from what can be stored in available memory: | 11% |
| 4 | Le type **float** (de l'anglais *floating-point number*) sert à représenter les nombres qui ont une partie fractionnaire. | `python-tutorial-intro` | f1 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 45% |
| | |  | f3 | There is full support for floating point; operators with mixed type operands convert the integer operand to floating point: | 36% |
| 5 | Ainsi, est un , mais est un . | `python-stdtypes` | f4 | There are three distinct numeric types: integers, floating-point numbers, and complex numbers. In addition, Booleans are a subtype of integers. | 0% |
| | |  | f5 | Integers have unlimited precision. Floating-point numbers are usually implemented using double in C | 0% |
| 6 | En Python, le séparateur décimal est toujours le *point* ( ). | `python-lexical` | f15 | They consist of integer and fraction parts, each composed of decimal digits. The parts are separated by a decimal point, .: | 40% |
| | |  | f10 | There is no limit for the length of integer literals apart from what can be stored in available memory: | 20% |
| 7 | Lorsque tu écris un nombre flottant, tu peux laisser vide la partie avant ou après le point. | `python-lexical` | f15 | They consist of integer and fraction parts, each composed of decimal digits. The parts are separated by a decimal point, .: | 27% |
| | |  | f17 | Either of these parts, but not both, can be empty. | 18% |
| 8 | Python t'autorise à glisser des tirets bas ( ) entre les chiffres pour aérer l'écriture. | `python-lexical` | f11 | Underscores can be used to group digits for enhanced readability, and are ignored for determining the numeric value of the literal. | 33% |
| | |  | f12 | Underscores can only occur between digits. For example, _123, 321_, and 123__321 are not valid literals. | 33% |
| 9 | Il doit toujours se trouver entre deux chiffres : , et provoquent une erreur. | `python-lexical` | f11 | Underscores can be used to group digits for enhanced readability, and are ignored for determining the numeric value of the literal. | 12% |
| | |  | f12 | Underscores can only occur between digits. For example, _123, 321_, and 123__321 are not valid literals. | 12% |
| 10 | De même, Python interdit les zéros au début d'un entier non nul, comme . | `python-lexical` | f13 | Leading zeros in a non-zero decimal number are not allowed. For example, 0123 is not a valid literal. | 60% |
| | |  | f10 | There is no limit for the length of integer literals apart from what can be stored in available memory: | 20% |
| 11 | En revanche, les zéros au début d'un restent acceptés : vaut bien . | `python-lexical` | f13 | Leading zeros in a non-zero decimal number are not allowed. For example, 0123 is not a valid literal. | 38% |
| | |  | f16 | Unlike in integer literals, leading zeros are allowed. For example, 077.010 is legal, and denotes the same number as 77.01. | 25% |
| 12 | Les entiers ont une précision illimitée : seule la mémoire disponible sur ton ordinateur fixe une limite. | `python-stdtypes` | f5 | Integers have unlimited precision. Floating-point numbers are usually implemented using double in C | 33% |
| | |  | f4 | There are three distinct numeric types: integers, floating-point numbers, and complex numbers. In addition, Booleans are a subtype of integers. | 11% |
| 13 | Les entiers ont une précision illimitée : seule la mémoire disponible sur ton ordinateur fixe une limite. | `python-lexical` | f10 | There is no limit for the length of integer literals apart from what can be stored in available memory: | 33% |
| | |  | f16 | Unlike in integer literals, leading zeros are allowed. For example, 077.010 is legal, and denotes the same number as 77.01. | 11% |
| 14 | Un flottant représente une approximation d'un nombre réel, généralement stockée au format du langage C. | `python-stdtypes` | f5 | Integers have unlimited precision. Floating-point numbers are usually implemented using double in C | 20% |
| | |  | f8 | if either argument is a complex or a floating-point number, the other is converted to a floating-point number; | 20% |
| 15 | Un flottant représente une approximation d'un nombre réel, généralement stockée au format du langage C. | `python-lexical` | f13 | Leading zeros in a non-zero decimal number are not allowed. For example, 0123 is not a valid literal. | 10% |
| | |  | f15 | They consist of integer and fraction parts, each composed of decimal digits. The parts are separated by a decimal point, .: | 10% |
| 16 | Quand un calcul réunit un et un , Python convertit automatiquement l'entier en . | `python-tutorial-intro` | f3 | There is full support for floating point; operators with mixed type operands convert the integer operand to floating point: | 29% |
| | |  | f1 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 0% |
| 17 | La documentation parle d'élargissement : le type le plus étroit s'aligne sur le type le plus large. | `python-stdtypes` | f7 | when a binary arithmetic operator has operands of different built-in numeric types, the operand with the “narrower” type is widened to that of the other: | 29% |
| | |  | f4 | There are three distinct numeric types: integers, floating-point numbers, and complex numbers. In addition, Booleans are a subtype of integers. | 14% |
| 18 | La division classique avec suit la même logique : elle renvoie toujours un . | `python-tutorial-intro` | f2 | Division (/) always returns a float. | 57% |
| | |  | f1 | The integer numbers (e.g. 2, 4, 20) have type int, the ones with a fractional part (e.g. 5.0, 1.6) have type float. | 0% |

## Termes en gras absents du glossaire

- float

## Sorties de commande sans date de relevé

- aucune
