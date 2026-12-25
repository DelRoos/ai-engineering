# Tableau des faits — decimal

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est le module et son type . | `python-doc-decimal` | f7 | The decimal module incorporates a notion of significant places so that 1.30 + 1.20 is 2.50. The trailing zero is kept to indicate significance. This is the customary presentation for monetary applications. | 33% |
| | |  | f8 | Unlike hardware based binary floating point, the decimal module has a user alterable precision (defaulting to 28 places) which can be as large as needed for a given problem: | 33% |
| 2 | Les nombres sont donc enregistrés comme des fractions en base 2. | `python-doc-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 50% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 50% |
| 3 | Sur presque toutes les machines, Python utilise la norme **IEEE 754** en double précision sur 53 bits. | `python-doc-floatingpoint` | f4 | almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision, | 55% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 0% |
| 4 | En base 2, la fraction ( ) joue le même tour à l'ordinateur. | `python-doc-floatingpoint` | f3 | In base 2, 1/10 is the infinitely repeating fraction | 33% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 17% |
| 5 | Elle forme une suite binaire infinie qui se répète. | `python-doc-floatingpoint` | f3 | In base 2, 1/10 is the infinitely repeating fraction | 80% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 40% |
| 6 | Comme la précision est limitée à 53 bits, la machine coupe cette suite infinie. | `python-doc-floatingpoint` | f3 | In base 2, 1/10 is the infinitely repeating fraction | 25% |
| | |  | f4 | almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision, | 25% |
| 7 | Elle stocke en réalité au lieu de . | `python-doc-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 0% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 0% |
| 8 | Python masque ce détail à l'affichage en montrant , mais l'erreur reste en mémoire. | `python-doc-floatingpoint` | f4 | almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision, | 11% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 0% |
| 9 | Lorsque tu additionnes ou soustrais plusieurs , ces écarts s'accumulent et cassent les tests d'égalité. | `python-doc-decimal` | f6 | In decimal floating point, 0.1 + 0.1 + 0.1 - 0.3 is exactly equal to zero. In binary floating point, the result is 5.5511151231257827e-017. While near to zero, the differences prevent reliable equality testing and diffe… | 33% |
| | |  | f15 | Round to nearest with ties going to nearest even integer. | 11% |
| 10 | Un objet ** ** stocke et calcule les nombres en base 10, exactement comme tu le fais sur papier. | `python-doc-decimal` | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 33% |
| | |  | f6 | In decimal floating point, 0.1 + 0.1 + 0.1 - 0.3 is exactly equal to zero. In binary floating point, the result is 5.5511151231257827e-017. While near to zero, the differences prevent reliable equality testing and diffe… | 11% |
| 11 | Il garde en mémoire un signe, une suite de chiffres et un exposant. | `python-doc-decimal` | f9 | A decimal number is immutable. It has a sign, coefficient digits, and an exponent. | 50% |
| | |  | f8 | Unlike hardware based binary floating point, the decimal module has a user alterable precision (defaulting to 28 places) which can be as large as needed for a given problem: | 17% |
| 12 | Ainsi, représente exactement , sans aucune approximation binaire. | `python-doc-decimal` | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 17% |
| | |  | f6 | In decimal floating point, 0.1 + 0.1 + 0.1 - 0.3 is exactly equal to zero. In binary floating point, the result is 5.5511151231257827e-017. While near to zero, the differences prevent reliable equality testing and diffe… | 17% |
| 13 | Dans ce système, vaut exactement zéro. | `python-doc-decimal` | f6 | In decimal floating point, 0.1 + 0.1 + 0.1 - 0.3 is exactly equal to zero. In binary floating point, the result is 5.5511151231257827e-017. While near to zero, the differences prevent reliable equality testing and diffe… | 75% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 25% |
| 14 | Cette exactitude rend les comparaisons fiables pour la comptabilité et la facturation. | `python-doc-decimal` | f6 | In decimal floating point, 0.1 + 0.1 + 0.1 - 0.3 is exactly equal to zero. In binary floating point, the result is 5.5511151231257827e-017. While near to zero, the differences prevent reliable equality testing and diffe… | 50% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 0% |
| 15 | Un objet est **immuable** (*immutable*) : une fois créé, sa valeur ne change jamais. | `python-doc-decimal` | f9 | A decimal number is immutable. It has a sign, coefficient digits, and an exponent. | 38% |
| | |  | f11 | If value is a float, the binary floating-point value is losslessly converted to its exact decimal equivalent. This conversion can often require 53 or more digits of precision. | 12% |
| 16 | De plus, conserve les zéros significatifs à droite après la virgule. | `python-doc-decimal` | f7 | The decimal module incorporates a notion of significant places so that 1.30 + 1.20 is 2.50. The trailing zero is kept to indicate significance. This is the customary presentation for monetary applications. | 67% |
| | |  | f20 | Some operations like addition, subtraction, and multiplication by an integer will automatically preserve fixed point. | 17% |
| 17 | Par exemple, donne , ce qui suit l'affichage monétaire habituel. | `python-doc-decimal` | f7 | The decimal module incorporates a notion of significant places so that 1.30 + 1.20 is 2.50. The trailing zero is kept to indicate significance. This is the customary presentation for monetary applications. | 50% |
| | |  | f13 | The quantize() method rounds a number to a fixed exponent. This method is useful for monetary applications that often round results to a fixed number of places: | 17% |
| 18 | Python l'arrondit alors à la précision du contexte de calcul, fixée par défaut à 28 chiffres. | `python-doc-decimal` | f8 | Unlike hardware based binary floating point, the decimal module has a user alterable precision (defaulting to 28 places) which can be as large as needed for a given problem: | 44% |
| | |  | f14 | The default values are Context.prec=28, Context.rounding=ROUND_HALF_EVEN, and enabled traps for Overflow, InvalidOperation, and DivisionByZero. | 44% |
| 19 | ### Le piège du constructeur : chaîne contre flottant Tu peux créer un à partir d'un texte ( ), d'un entier ( ) ou d'un . | `python-doc-decimal` | f10 | value can be an integer, string, tuple, float, or another Decimal object. | 27% |
| | |  | f17 | The purpose of the context argument is determining what to do if value is a malformed string. If the context traps InvalidOperation, an exception is raised; otherwise, the constructor returns a new Decimal with the valu… | 18% |
| 20 | Si tu passes un comme , Python lit d'abord le binaire déjà approché. | `python-doc-decimal` | f11 | If value is a float, the binary floating-point value is losslessly converted to its exact decimal equivalent. This conversion can often require 53 or more digits of precision. | 38% |
| | |  | f18 | Indicates that an operation was requested that does not make sense. | 12% |
| 21 | Il convertit ensuite cette valeur binaire sans perte vers son équivalent exact en base 10. | `python-doc-decimal` | f11 | If value is a float, the binary floating-point value is losslessly converted to its exact decimal equivalent. This conversion can often require 53 or more digits of precision. | 67% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 22% |
| 22 | Python refuse d'additionner ou de multiplier un avec un . | `python-doc-decimal` | f11 | If value is a float, the binary floating-point value is losslessly converted to its exact decimal equivalent. This conversion can often require 53 or more digits of precision. | 25% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 0% |
| 23 | Une telle opération lève immédiatement une exception . | `python-doc-decimal` | f12 | Decimal objects cannot generally be combined with floats or instances of fractions.Fraction in arithmetic operations: an attempt to add a Decimal to a float, for example, will raise a TypeError. | 40% |
| | |  | f17 | The purpose of the context argument is determining what to do if value is a malformed string. If the context traps InvalidOperation, an exception is raised; otherwise, the constructor returns a new Decimal with the valu… | 20% |
| 24 | En revanche, tu peux combiner un avec un entier sans problème. | `python-doc-decimal` | f10 | value can be an integer, string, tuple, float, or another Decimal object. | 20% |
| | |  | f20 | Some operations like addition, subtraction, and multiplication by an integer will automatically preserve fixed point. | 20% |
| 25 | La méthode ** ** sert justement à arrondir un à un format précis. | `python-doc-decimal` | f13 | The quantize() method rounds a number to a fixed exponent. This method is useful for monetary applications that often round results to a fixed number of places: | 33% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 0% |
| 26 | Tu lui passes un modèle qui indique la précision voulue. | `python-doc-decimal` | f8 | Unlike hardware based binary floating point, the decimal module has a user alterable precision (defaulting to 28 places) which can be as large as needed for a given problem: | 17% |
| | |  | f14 | The default values are Context.prec=28, Context.rounding=ROUND_HALF_EVEN, and enabled traps for Overflow, InvalidOperation, and DivisionByZero. | 17% |
| 27 | Par exemple, impose deux décimales, et arrondit à l'entier. | `python-doc-decimal` | f13 | The quantize() method rounds a number to a fixed exponent. This method is useful for monetary applications that often round results to a fixed number of places: | 33% |
| | |  | f7 | The decimal module incorporates a notion of significant places so that 1.30 + 1.20 is 2.50. The trailing zero is kept to indicate significance. This is the customary presentation for monetary applications. | 17% |
| 28 | Pour maîtriser l'arrondi sur les cas limites (un chiffre qui finit par ), tu précises le paramètre : - : c'est le mode par défaut du module . | `python-doc-decimal` | f8 | Unlike hardware based binary floating point, the decimal module has a user alterable precision (defaulting to 28 places) which can be as large as needed for a given problem: | 17% |
| | |  | f14 | The default values are Context.prec=28, Context.rounding=ROUND_HALF_EVEN, and enabled traps for Overflow, InvalidOperation, and DivisionByZero. | 17% |
| 29 | En cas d'égalité exacte (comme ), il arrondit vers le chiffre pair le plus proche ( ). | `python-doc-decimal` | f15 | Round to nearest with ties going to nearest even integer. | 78% |
| | |  | f16 | Round to nearest with ties going away from zero. | 56% |
| 30 | En cas d'égalité exacte (comme ou ), il arrondit loin de zéro ( ou ). | `python-doc-decimal` | f16 | Round to nearest with ties going away from zero. | 71% |
| | |  | f15 | Round to nearest with ties going to nearest even integer. | 57% |
| 31 | Dans le contexte par défaut de , l'erreur ** ** est piégée et lève une exception. | `python-doc-decimal` | f17 | The purpose of the context argument is determining what to do if value is a malformed string. If the context traps InvalidOperation, an exception is raised; otherwise, the constructor returns a new Decimal with the valu… | 50% |
| | |  | f14 | The default values are Context.prec=28, Context.rounding=ROUND_HALF_EVEN, and enabled traps for Overflow, InvalidOperation, and DivisionByZero. | 33% |
| 32 | La même exception se déclenche si tu demandes une opération mathématique impossible, comme . | `python-doc-decimal` | f18 | Indicates that an operation was requested that does not make sense. | 25% |
| | |  | f12 | Decimal objects cannot generally be combined with floats or instances of fractions.Fraction in arithmetic operations: an attempt to add a Decimal to a float, for example, will raise a TypeError. | 12% |
| 33 | Sans ce piège, renvoie silencieusement la valeur spéciale (*Not a Number*), qui contamine ensuite tous les totaux suivants. | `python-doc-decimal` | f19 | This variety of NaN is quiet and, once created, will flow through other computations always resulting in another NaN. | 25% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 8% |
| 34 | **Cause** : Python crée d'abord le en base 2, puis le copie tel quel dans . | `python-doc-decimal` | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 11% |
| | |  | f11 | If value is a float, the binary floating-point value is losslessly converted to its exact decimal equivalent. This conversion can often require 53 or more digits of precision. | 11% |
| 35 | Python interdit ce mélange pour éviter de réintroduire une erreur binaire. | `python-doc-decimal` | f11 | If value is a float, the binary floating-point value is losslessly converted to its exact decimal equivalent. This conversion can often require 53 or more digits of precision. | 29% |
| | |  | f5 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 0% |

## Termes en gras absents du glossaire

- `Decimal`
- virgule fixe
- `quantize`
- `InvalidOperation`

## Sorties de commande sans date de relevé

- aucune
