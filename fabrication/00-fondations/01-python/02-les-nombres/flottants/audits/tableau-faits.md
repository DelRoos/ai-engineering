# Tableau des faits — flottants

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Si tu divises par , tu obtiens à l'infini. | `python-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 0% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 0% |
| 2 | Il compte en **binaire** (*binary*), en base 2, avec deux chiffres : et . | `python-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 50% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 33% |
| 3 | Ils sont stockés en mémoire comme des fractions de puissances de 2 ( , , ...). | `python-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 20% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 20% |
| 4 | Des nombres qui tombent juste en base 10 ne tombent pas forcément juste en base 2. | `python-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 40% |
| | |  | f3 | In the same way, no matter how many base 2 digits you’re willing to use, the decimal value 0.1 cannot be represented exactly as a base 2 fraction. In base 2, 1/10 is the infinitely repeating fraction | 20% |
| 5 | En revanche, (soit ) devient en base 2 une suite infinie de chiffres qui se répète sans fin. | `python-floatingpoint` | f3 | In the same way, no matter how many base 2 digits you’re willing to use, the decimal value 0.1 cannot be represented exactly as a base 2 fraction. In base 2, 1/10 is the infinitely repeating fraction | 22% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 11% |
| 6 | Peu importe le nombre de chiffres binaires disponibles, ne peut pas être représenté exactement en base 2. | `python-floatingpoint` | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 18% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 9% |
| 7 | ### Pourquoi Python affiche , puis Sur presque tous les ordinateurs actuels, Python utilise la norme **IEEE 754** (format *binary64*, sur 64 bits) pour chaque . | `python-floatingpoint` | f4 | almost all machines use IEEE 754 binary floating-point arithmetic, and almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision | 44% |
| | |  | f6 | Python only prints a decimal approximation to the true decimal value of the binary approximation stored by the machine. | 12% |
| 8 | Cette norme réserve 53 bits de précision pour garder la fraction binaire la plus proche. | `python-floatingpoint` | f4 | almost all machines use IEEE 754 binary floating-point arithmetic, and almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision | 25% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 12% |
| 9 | Il garde la fraction de 53 bits la plus proche. | `python-floatingpoint` | f3 | In the same way, no matter how many base 2 digits you’re willing to use, the decimal value 0.1 cannot be represented exactly as a base 2 fraction. In base 2, 1/10 is the infinitely repeating fraction | 25% |
| | |  | f4 | almost all machines use IEEE 754 binary floating-point arithmetic, and almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision | 25% |
| 10 | En réalité, la valeur exacte stockée en mémoire est légèrement plus grande que : elle commence par . | `python-floatingpoint` | f5 | meaning that the exact number stored in the computer is equal to the decimal value 0.1000000000000000055511151231257827021181583404541015625. | 50% |
| | |  | f6 | Python only prints a decimal approximation to the true decimal value of the binary approximation stored by the machine. | 25% |
| 11 | Parce qu'il arrondit l'affichage pour rester lisible par un humain. | `python-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 0% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 0% |
| 12 | Il choisit le nombre décimal le plus court qui correspond à cette même case mémoire. | `python-floatingpoint` | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 0% |
| | |  | f2 | Unfortunately, most decimal fractions cannot be represented exactly as binary fractions. A consequence is that, in general, the decimal floating-point numbers you enter are only approximated by the binary floating-point… | 0% |
| 13 | Ce comportement n'est pas un bug de Python, ni une erreur dans ton code. | `python-floatingpoint` | f7 | Note that this is in the very nature of binary floating point: this is not a bug in Python, and it is not a bug in your code either. You’ll see the same kind of thing in all languages that support your hardware’s floati… | 67% |
| | |  | f4 | almost all machines use IEEE 754 binary floating-point arithmetic, and almost all platforms map Python floats to IEEE 754 binary64 “double precision” values. IEEE 754 binary64 values contain 53 bits of precision | 17% |
| 14 | Tous s'appuient sur les mêmes circuits de calcul binaire. | `python-floatingpoint` | f7 | Note that this is in the very nature of binary floating point: this is not a bug in Python, and it is not a bug in your code either. You’ll see the same kind of thing in all languages that support your hardware’s floati… | 33% |
| | |  | f1 | Floating-point numbers are represented in computer hardware as base 2 (binary) fractions. | 17% |
| 15 | Python fournit pour cela la fonction dans son module standard . | `python-math` | f8 | Return True if the values a and b are close to each other and False otherwise. | 0% |
| | |  | f9 | The default tolerance is 1e-09, which assures that the two values are the same within about 9 decimal digits. | 0% |
| 16 | La fonction renvoie si et sont proches, et sinon. | `python-math` | f8 | Return True if the values a and b are close to each other and False otherwise. | 50% |
| | |  | f9 | The default tolerance is 1e-09, which assures that the two values are the same within about 9 decimal digits. | 0% |
| 17 | Les deux nombres doivent donc s'accorder sur environ 9 chiffres décimaux. | `python-math` | f9 | The default tolerance is 1e-09, which assures that the two values are the same within about 9 decimal digits. | 38% |
| | |  | f8 | Return True if the values a and b are close to each other and False otherwise. | 0% |
| 18 | Par défaut, la tolérance absolue de vaut . | `python-math` | f8 | Return True if the values a and b are close to each other and False otherwise. | 50% |
| | |  | f9 | The default tolerance is 1e-09, which assures that the two values are the same within about 9 decimal digits. | 50% |
| 19 | La comparaison à zéro échoue donc pour tout nombre non nul, même minuscule. | `python-math` | f8 | Return True if the values a and b are close to each other and False otherwise. | 0% |
| | |  | f9 | The default tolerance is 1e-09, which assures that the two values are the same within about 9 decimal digits. | 0% |
| 20 | Pour comparer un calcul à , ajoute une tolérance absolue explicite, par exemple . | `python-math` | f8 | Return True if the values a and b are close to each other and False otherwise. | 29% |
| | |  | f9 | The default tolerance is 1e-09, which assures that the two values are the same within about 9 decimal digits. | 14% |
| 21 | Pour garder des nombres à virgule exacts en base 10, utilise le module de Python. | `python-decimal` | f11 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 25% |
| | |  | f12 | For this reason, decimal is preferred in accounting applications which have strict equality invariants. | 0% |
| 22 | Les logiciels comptables l'emploient pour garder des égalités strictes. | `python-decimal` | f11 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 50% |
| | |  | f12 | For this reason, decimal is preferred in accounting applications which have strict equality invariants. | 0% |
| 23 | Grâce aux guillemets autour de et , Python lit directement les chiffres en base 10 et obtient exactement . | `python-decimal` | f11 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 0% |
| | |  | f12 | For this reason, decimal is preferred in accounting applications which have strict equality invariants. | 0% |
| 24 | recopie donc fidèlement cette approximation binaire. | `python-decimal` | f13 | Decimal instances can be constructed from integers, strings, floats, or tuples. Construction from an integer or a float performs an exact conversion of the value of that integer or float. | 40% |
| | |  | f12 | For this reason, decimal is preferred in accounting applications which have strict equality invariants. | 20% |
| 25 | Correction : Écris toujours le nombre entre guillemets, sous forme de texte : . | `python-decimal` | f11 | Decimal numbers can be represented exactly. In contrast, numbers like 1.1 and 2.2 do not have exact representations in binary floating point. | 0% |
| | |  | f12 | For this reason, decimal is preferred in accounting applications which have strict equality invariants. | 0% |

## Termes en gras absents du glossaire

- binaire
- float

## Sorties de commande sans date de relevé

- aucune
