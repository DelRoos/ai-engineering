# Tableau des faits — conversions

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ils fabriquent un nombre ou un texte dans le type voulu. | `python-stdtypes` | f1 | The constructors int(), float(), and complex() can be used to produce numbers of a specific type. | 20% |
| | |  | f4 | Conversion from float to int truncates, discarding the fractional part. | 0% |
| 2 | ### Convertir en entier avec La fonction construit un nombre entier à partir d'un autre nombre ou d'un texte. | `python-functions` | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 56% |
| | |  | f6 | Return a floating-point number constructed from a number or a string. | 44% |
| 3 | Quand tu donnes un texte à , cette chaîne doit représenter un entier valide. | `python-functions` | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 25% |
| | |  | f7 | If the argument is a string, it should contain a decimal number, optionally preceded by a sign, and optionally embedded in whitespace. | 25% |
| 4 | Quand tu donnes un nombre à virgule ( ) à , Python réalise une **troncature** (*truncation*) vers zéro. | `python-functions` | f3 | For floating-point numbers, this truncates towards zero. | 30% |
| | |  | f6 | Return a floating-point number constructed from a number or a string. | 20% |
| 5 | Il coupe tout simplement la partie après le point décimal, sans arrondir. | `python-stdtypes` | f4 | Conversion from float to int truncates, discarding the fractional part. | 12% |
| | |  | f1 | The constructors int(), float(), and complex() can be used to produce numbers of a specific type. | 0% |
| 6 | ### Convertir en nombre décimal avec La fonction fabrique un nombre à virgule flottante à partir d'un nombre ou d'un texte. | `python-functions` | f6 | Return a floating-point number constructed from a number or a string. | 50% |
| | |  | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 30% |
| 7 | La valeur reste la même, dans les limites de précision de Python. | `python-functions` | f8 | Otherwise, if the argument is an integer or a floating-point number, a floating-point number with the same value (within Python’s floating-point precision) is returned. | 67% |
| | |  | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 0% |
| 8 | Si tu passes un texte à , il doit contenir un nombre décimal valide. | `python-functions` | f7 | If the argument is a string, it should contain a decimal number, optionally preceded by a sign, and optionally embedded in whitespace. | 57% |
| | |  | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 14% |
| 9 | Elle accepte enfin les textes spéciaux (infini) et (valeur non numérique). | `python-functions` | f8 | Otherwise, if the argument is an integer or a floating-point number, a floating-point number with the same value (within Python’s floating-point precision) is returned. | 12% |
| | |  | f10 | The argument may also be a string representing a NaN (not-a-number), or positive or negative infinity. | 12% |
| 10 | ### Convertir en texte avec La fonction renvoie une version texte de n'importe quel objet Python. | `python-stdtypes` | f11 | Return a string version of object. If object is not provided, returns the empty string. | 22% |
| | |  | f1 | The constructors int(), float(), and complex() can be used to produce numbers of a specific type. | 0% |
| 11 | Si le texte contient des lettres ou une unité, Python lève une **ValueError** (erreur de valeur). | `python-exceptions` | f12 | Raised when an operation or function receives an argument that has the right type but an inappropriate value, and the situation is not described by a more precise exception such as IndexError. | 22% |
| 12 | En effet, attend une chaîne qui représente directement un entier, sans point décimal. | `python-functions` | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 25% |
| | |  | f6 | Return a floating-point number constructed from a number or a string. | 25% |
| 13 | Seuls les appels sans argument, et , renvoient et . | `python-functions` | f2 | Return an integer object constructed from a number or a string, or return 0 if no arguments are given. | 25% |
| | |  | f7 | If the argument is a string, it should contain a decimal number, optionally preceded by a sign, and optionally embedded in whitespace. | 25% |

## Termes en gras absents du glossaire

- conversion
- troncature
- ValueError

## Sorties de commande sans date de relevé

- aucune
