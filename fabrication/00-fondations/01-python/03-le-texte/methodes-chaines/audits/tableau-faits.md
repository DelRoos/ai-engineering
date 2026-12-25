# Tableau des faits — methodes-chaines

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Une **méthode** (*method*) est aussi une fonction, mais elle appartient à un type d'objet précis. | `python-glossary` | f1 | A function which is defined inside a class body. If called as an attribute of an instance of that class, the method will get the instance object as its first argument (which is usually called self). | 33% |
| | |  | f2 | An object with a fixed value. Immutable objects include numbers, strings and tuples. Such an object cannot be altered. A new object has to be created if a different value has to be stored. | 0% |
| 2 | Quand tu l'appelles sur une chaîne avec un point, Python lui passe cette chaîne en premier argument. | `python-glossary` | f1 | A function which is defined inside a class body. If called as an attribute of an instance of that class, the method will get the instance object as its first argument (which is usually called self). | 22% |
| | |  | f2 | An object with a fixed value. Immutable objects include numbers, strings and tuples. Such an object cannot be altered. A new object has to be created if a different value has to be stored. | 0% |
| 3 | ### Une règle clé : la chaîne d'origine ne change jamais En Python, les chaînes de caractères sont des objets **immuables** (*immutable*). | `python-glossary` | f2 | An object with a fixed value. Immutable objects include numbers, strings and tuples. Such an object cannot be altered. A new object has to be created if a different value has to be stored. | 42% |
| | |  | f1 | A function which is defined inside a class body. If called as an attribute of an instance of that class, the method will get the instance object as its first argument (which is usually called self). | 0% |
| 4 | Leur valeur est fixe dès leur création : aucune méthode ne modifie le texte d'origine en place. | `python-glossary` | f2 | An object with a fixed value. Immutable objects include numbers, strings and tuples. Such an object cannot be altered. A new object has to be created if a different value has to be stored. | 36% |
| | |  | f1 | A function which is defined inside a class body. If called as an attribute of an instance of that class, the method will get the instance object as its first argument (which is usually called self). | 9% |
| 5 | Pour garder le résultat transformé, tu dois le ranger dans une variable, nouvelle ou existante. | `python-glossary` | f1 | A function which is defined inside a class body. If called as an attribute of an instance of that class, the method will get the instance object as its first argument (which is usually called self). | 0% |
| | |  | f2 | An object with a fixed value. Immutable objects include numbers, strings and tuples. Such an object cannot be altered. A new object has to be created if a different value has to be stored. | 0% |
| 6 | La méthode renvoie une copie de la chaîne avec toutes les lettres en majuscules. | `python-stdtypes` | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 71% |
| | |  | f6 | Return a copy of the string with all occurrences of substring old replaced by new. If count is given, only the first count occurrences are replaced. | 71% |
| 7 | À l'inverse, renvoie une copie avec toutes les lettres en minuscules. | `python-stdtypes` | f4 | Return a copy of the string with all the cased characters [4] converted to lowercase. | 50% |
| | |  | f6 | Return a copy of the string with all occurrences of substring old replaced by new. If count is given, only the first count occurrences are replaced. | 50% |
| 8 | La méthode renvoie une copie de la chaîne sans les espaces blancs au début ni à la fin. | `python-stdtypes` | f5 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 100% |
| | |  | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 50% |
| 9 | Python retire alors tous ces caractères aux deux extrémités, dans n'importe quel ordre, jusqu'à rencontrer un autre caractère. | `python-stdtypes` | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 14% |
| | |  | f4 | Return a copy of the string with all the cased characters [4] converted to lowercase. | 14% |
| 10 | Il retire chaque lettre , , et isolément aux deux bords. | `python-stdtypes` | f5 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 17% |
| | |  | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 0% |
| 11 | Elle renvoie une copie de la chaîne où chaque apparition de est remplacée par . | `python-stdtypes` | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 50% |
| | |  | f4 | Return a copy of the string with all the cased characters [4] converted to lowercase. | 50% |
| 12 | Python remplace alors seulement les premières apparitions de gauche à droite. | `python-stdtypes` | f6 | Return a copy of the string with all occurrences of substring old replaced by new. If count is given, only the first count occurrences are replaced. | 25% |
| | |  | f10 | Splitting an empty string with a specified separator returns ['']. | 12% |
| 13 | Cette méthode découpe une chaîne autour d'un **séparateur** (*delimiter*), qui marque la frontière entre deux morceaux. | `python-stdtypes` | f7 | Return a list of the words in the string, using sep as the delimiter string. If maxsplit is given, at most maxsplit splits are done (thus, the list will have at most maxsplit+1 elements). | 33% |
| | |  | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 17% |
| 14 | Elle renvoie une liste contenant tous les morceaux trouvés. | `python-stdtypes` | f3 | Return a copy of the string with all the cased characters [4] converted to uppercase. | 33% |
| | |  | f4 | Return a copy of the string with all the cased characters [4] converted to lowercase. | 33% |
| 15 | La méthode fonctionne de deux façons différentes selon l'argument donné : - Sans argument ( ), Python découpe sur toute suite d'espaces blancs : espaces, tabulations ou sauts de ligne. | `python-stdtypes` | f5 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 21% |
| | |  | f7 | Return a list of the words in the string, using sep as the delimiter string. If maxsplit is given, at most maxsplit splits are done (thus, the list will have at most maxsplit+1 elements). | 16% |
| 16 | Il regroupe plusieurs espaces collés en un seul séparateur et ignore les espaces aux extrémités. | `python-stdtypes` | f8 | If sep is not specified or is None, a different splitting algorithm is applied: runs of consecutive whitespace are regarded as a single separator, and the result will contain no empty strings at the start or end if the … | 38% |
| | |  | f5 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 12% |
| 17 | - Avec un séparateur ( ), Python découpe exactement à chaque apparition de ce texte. | `python-stdtypes` | f7 | Return a list of the words in the string, using sep as the delimiter string. If maxsplit is given, at most maxsplit splits are done (thus, the list will have at most maxsplit+1 elements). | 14% |
| | |  | f8 | If sep is not specified or is None, a different splitting algorithm is applied: runs of consecutive whitespace are regarded as a single separator, and the result will contain no empty strings at the start or end if the … | 14% |
| 18 | Si deux virgules se suivent, Python crée une chaîne vide entre elles. | `python-stdtypes` | f8 | If sep is not specified or is None, a different splitting algorithm is applied: runs of consecutive whitespace are regarded as a single separator, and the result will contain no empty strings at the start or end if the … | 25% |
| | |  | f10 | Splitting an empty string with a specified separator returns ['']. | 25% |
| 19 | Tu peux aussi passer un deuxième argument pour limiter le nombre de découpages. | `python-stdtypes` | f5 | Return a copy of the string with the leading and trailing characters removed. The chars argument is a string specifying the set of characters to be removed. If omitted or None, the chars argument defaults to removing wh… | 12% |
| | |  | f7 | Return a list of the words in the string, using sep as the delimiter string. If maxsplit is given, at most maxsplit splits are done (thus, the list will have at most maxsplit+1 elements). | 12% |
| 20 | De même, sur une chaîne vide , renvoie , alors que renvoie une liste vide . | `python-stdtypes` | f10 | Splitting an empty string with a specified separator returns ['']. | 67% |
| | |  | f7 | Return a list of the words in the string, using sep as the delimiter string. If maxsplit is given, at most maxsplit splits are done (thus, the list will have at most maxsplit+1 elements). | 50% |

## Termes en gras absents du glossaire

- méthodes
- méthode
- immuables
- séparateur

## Sorties de commande sans date de relevé

- aucune
