# Tableau des faits — bibliotheque-standard

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Python est livré avec une grande boîte à outils appelée la **bibliothèque standard** (*standard library*) : elle suit la philosophie « piles incluses » (*batteries included*). | `python-doc-stdlib` | f1 | Python has a “batteries included” philosophy. This is best seen through the sophisticated and robust capabilities of its larger packages. | 47% |
| | |  | f21 | The built-in dir() and help() functions are useful as interactive aids for working with large modules like os: | 13% |
| 2 | En mode interactif (ou avec ), liste tous les noms du module (fonctions et constantes), tandis que ouvre son manuel. | `python-doc-stdlib` | f21 | The built-in dir() and help() functions are useful as interactive aids for working with large modules like os: | 18% |
| | |  | f1 | Python has a “batteries included” philosophy. This is best seen through the sophisticated and robust capabilities of its larger packages. | 0% |
| 3 | Sauf mention contraire, ses fonctions renvoient des nombres à virgule ( ) et refusent les nombres complexes. | `python-doc-math` | f3 | Except when explicitly noted otherwise, all return values are floats. | 56% |
| | |  | f2 | This module provides access to common mathematical functions and constants, including those defined by the C standard. These functions cannot be used with complex numbers | 33% |
| 4 | À l'inverse, (plancher) renvoie le plus grand entier inférieur ou égal à , soit caisses pleines. | `python-doc-math` | f5 | Return the floor of x, the largest integer less than or equal to x. | 50% |
| | |  | f4 | Return the ceiling of x, the smallest integer greater than or equal to x. | 30% |
| 5 | De plus, à mi-chemin ( ), arrondit vers l'entier pair le plus proche : donne , tandis que donne . | `python-doc-builtins` | f6 | if two multiples are equally close, rounding is done toward the even choice (so, for example, both round(0.5) and round(-0.5) are 0, and round(1.5) is 2). | 50% |
| | |  | f7 | The behavior of round() for floats can be surprising: for example, round(2.675, 2) gives 2.67 instead of the expected 2.68. This is not a bug: it’s a result of the fact that most decimal fractions can’t be represented e… | 12% |
| 6 | Par exemple, renvoie au lieu de : la plupart des fractions décimales ne s'écrivent pas exactement en binaire ( ). | `python-doc-builtins` | f7 | The behavior of round() for floats can be surprising: for example, round(2.675, 2) gives 2.67 instead of the expected 2.68. This is not a bug: it’s a result of the fact that most decimal fractions can’t be represented e… | 56% |
| | |  | f6 | if two multiples are equally close, rounding is done toward the even choice (so, for example, both round(0.5) and round(-0.5) are 0, and round(1.5) is 2). | 11% |
| 7 | La constante donne la valeur de $\pi$ ( ) avec la précision de la machine. | `python-doc-math` | f9 | The mathematical constant π = 3.141592…, to available precision. | 40% |
| | |  | f2 | This module provides access to common mathematical functions and constants, including those defined by the C standard. These functions cannot be used with complex numbers | 20% |
| 8 | Ajoute dans ce cas un écart absolu positif, par exemple . | `python-doc-math` | f11 | When comparing x to 0.0, isclose(x, 0) is computed as abs(x) <= rel_tol * abs(x), which is False for any nonzero x and rel_tol less than 1.0. So add an appropriate positive abs_tol argument to the call. | 17% |
| | |  | f2 | This module provides access to common mathematical functions and constants, including those defined by the C standard. These functions cannot be used with complex numbers | 0% |
| 9 | Le module repose donc sur un générateur **pseudo-aléatoire** (*pseudo-random*) : un algorithme déterministe qui imite le hasard. | `python-doc-random` | f12 | Python uses the Mersenne Twister as the core generator. It produces 53-bit precision floats and has a period of 2**19937-1. | 55% |
| | |  | f19 | The pseudo-random generators of this module should not be used for security purposes. For security or cryptographic uses, see the secrets module. | 27% |
| 10 | - mélange la liste **en place**. | `python-doc-random` | f16 | Shuffle the sequence x in place. | 100% |
| | |  | f15 | Return a k length list of unique elements chosen from the population sequence. Used for random sampling without replacement. Returns a new list containing elements from the population while leaving the original populati… | 33% |
| 11 | Depuis Python 3.11, cette graine doit être , un entier, un flottant, une chaîne, des ou un . | `python-doc-random` | f18 | Changed in version 3.11: The seed must be one of the following types: None, int, float, str, bytes, or bytearray. | 50% |
| | |  | f12 | Python uses the Mersenne Twister as the core generator. It produces 53-bit precision floats and has a period of 2**19937-1. | 12% |
| 12 | N'utilise donc jamais pour créer un mot de passe, un code PIN ou un jeton de paiement. | `python-doc-random` | f12 | Python uses the Mersenne Twister as the core generator. It produces 53-bit precision floats and has a period of 2**19937-1. | 0% |
| | |  | f13 | Return a random integer N such that a <= N <= b. Alias for randrange(a, b+1). | 0% |
| 13 | Il offre par exemple pour tirer un caractère ou pour créer un jeton. | `python-doc-secrets` | f20 | The secrets module is used for generating cryptographically strong random numbers suitable for managing data such as passwords, account authentication, security tokens, and related secrets. | 0% |
| | |  | f23 | The secrets module provides access to the most secure source of randomness that your operating system provides. | 0% |
| 14 | Tu peux aussi utiliser pour garder la liste d'origine intacte. | `python-doc-random` | f15 | Return a k length list of unique elements chosen from the population sequence. Used for random sampling without replacement. Returns a new list containing elements from the population while leaving the original populati… | 29% |
| | |  | f16 | Shuffle the sequence x in place. | 14% |
| 15 | **Symptôme :** ou lève , et lève . | `python-doc-math` | f8 | Return the square root of x. | 50% |
| | |  | f2 | This module provides access to common mathematical functions and constants, including those defined by the C standard. These functions cannot be used with complex numbers | 0% |
| 16 | **Symptôme :** ou lève , et lève . | `python-doc-random` | f14 | Return a random element from the non-empty sequence seq. If seq is empty, raises IndexError. | 50% |
| | |  | f15 | Return a k length list of unique elements chosen from the population sequence. Used for random sampling without replacement. Returns a new list containing elements from the population while leaving the original populati… | 50% |
| 17 | De son côté, refuse un échantillon plus grand que la population, et exige une séquence non vide. | `python-doc-random` | f14 | Return a random element from the non-empty sequence seq. If seq is empty, raises IndexError. | 33% |
| | |  | f15 | Return a k length list of unique elements chosen from the population sequence. Used for random sampling without replacement. Returns a new list containing elements from the population while leaving the original populati… | 22% |

## Termes en gras absents du glossaire

- pseudo-aléatoire
- seed

## Sorties de commande sans date de relevé

- aucune
