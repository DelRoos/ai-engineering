# Tableau des faits — chercher-texte

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | L'expression renvoie uniquement si est une sous-chaîne de . | `python-expressions` | f3 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 60% |
| | |  | f1 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 40% |
| 2 | L'opérateur fait exactement l'inverse. | `python-expressions` | f2 | The operator not in is defined to have the inverse truth value of in. | 25% |
| | |  | f1 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 0% |
| 3 | Ensuite, une chaîne vide est toujours considérée comme une sous-chaîne de n'importe quel texte. | `python-expressions` | f3 | Empty strings are always considered to be a substring of any other string, so "" in "abc" will return True. | 60% |
| | |  | f1 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 20% |
| 4 | Elle vérifie si la chaîne débute par un **préfixe** (*prefix*), c'est-à-dire un morceau placé tout au début. | `python-stdtypes` | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 27% |
| | |  | f6 | Return True if the string ends with the specified suffix, otherwise return False. suffix can also be a tuple of suffixes to look for. | 9% |
| 5 | De la même façon, la méthode teste la fin du texte avec un **suffixe** (*suffix*). | `python-stdtypes` | f6 | Return True if the string ends with the specified suffix, otherwise return False. suffix can also be a tuple of suffixes to look for. | 25% |
| | |  | f8 | If sub is empty, returns the number of empty strings between characters which is the length of the string plus one. | 12% |
| 6 | Python renvoie dès que l'un des choix correspond. | `python-stdtypes` | f6 | Return True if the string ends with the specified suffix, otherwise return False. suffix can also be a tuple of suffixes to look for. | 33% |
| | |  | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 17% |
| 7 | Tu peux aussi limiter la recherche à une portion de la chaîne grâce aux arguments optionnels et . | `python-stdtypes` | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 22% |
| | |  | f5 | With optional start, test string beginning at that position. With optional end, stop comparing string at that position. | 22% |
| 8 | La méthode renvoie le nombre d'occurrences d'une sous-chaîne dans le texte. | `python-stdtypes` | f8 | If sub is empty, returns the number of empty strings between characters which is the length of the string plus one. | 50% |
| | |  | f7 | Return the number of non-overlapping occurrences of substring sub in the range [start, end]. Optional arguments start and end are interpreted as in slice notation. | 38% |
| 9 | Python compte uniquement les apparitions qui ne se chevauchent pas. | `python-stdtypes` | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 0% |
| | |  | f5 | With optional start, test string beginning at that position. With optional end, stop comparing string at that position. | 0% |
| 10 | Comme pour , tu peux ajouter et pour compter dans une zone précise. | `python-stdtypes` | f11 | Like find(), but raise ValueError when the substring is not found. | 17% |
| | |  | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 0% |
| 11 | La méthode renvoie la longueur du texte plus un. | `python-stdtypes` | f8 | If sub is empty, returns the number of empty strings between characters which is the length of the string plus one. | 75% |
| | |  | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 25% |
| 12 | En effet, Python compte un espace vide avant chaque caractère, plus un après le dernier. | `python-stdtypes` | f8 | If sub is empty, returns the number of empty strings between characters which is the length of the string plus one. | 10% |
| | |  | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 0% |
| 13 | La méthode renvoie le plus petit indice où la sous-chaîne est trouvée. | `python-stdtypes` | f8 | If sub is empty, returns the number of empty strings between characters which is the length of the string plus one. | 43% |
| | |  | f9 | Return the lowest index in the string where substring sub is found within the slice s[start:end]. Optional arguments start and end are interpreted as in slice notation. Return -1 if sub is not found. | 43% |
| 14 | Elle ne plante pas et renvoie . | `python-stdtypes` | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 50% |
| | |  | f6 | Return True if the string ends with the specified suffix, otherwise return False. suffix can also be a tuple of suffixes to look for. | 50% |
| 15 | Tu peux aussi passer et à pour chercher depuis l'indice inclus jusqu'à l'indice exclu. | `python-stdtypes` | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 11% |
| | |  | f5 | With optional start, test string beginning at that position. With optional end, stop comparing string at that position. | 0% |
| 16 | Elle cherche exactement comme , mais elle lève une **ValueError** si la sous-chaîne n'est pas trouvée. | `python-stdtypes` | f11 | Like find(), but raise ValueError when the substring is not found. | 80% |
| | |  | f10 | The find() method should be used only if you need to know the position of sub. To check if sub is a substring or not, use the in operator: | 20% |
| 17 | Utilise seulement si tu as besoin de connaître la position du texte. | `python-stdtypes` | f10 | The find() method should be used only if you need to know the position of sub. To check if sub is a substring or not, use the in operator: | 50% |
| | |  | f5 | With optional start, test string beginning at that position. With optional end, stop comparing string at that position. | 17% |
| 18 | Pour vérifier simplement si un mot est présent, préfère toujours l'opérateur , beaucoup plus lisible. | `python-stdtypes` | f10 | The find() method should be used only if you need to know the position of sub. To check if sub is a substring or not, use the in operator: | 11% |
| | |  | f4 | Return True if string starts with the prefix, otherwise return False. prefix can also be a tuple of prefixes to look for. | 0% |
| 19 | En effet, oblige à comparer le résultat à , alors que répond directement par ou . | `python-expressions` | f1 | For the string and bytes types, x in y is True if and only if x is a substring of y. | 0% |
| | |  | f2 | The operator not in is defined to have the inverse truth value of in. | 0% |

## Termes en gras absents du glossaire

- sous-chaîne
- préfixe
- suffixe

## Sorties de commande sans date de relevé

- aucune
