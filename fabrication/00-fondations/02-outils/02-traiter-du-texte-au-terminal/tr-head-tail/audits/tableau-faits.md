# Tableau des faits — tr-head-tail

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Transformer des caractères sur avec La commande (pour *translate*) lit uniquement l'entrée standard (**stdin**). | `man-tr` | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 78% |
| | |  | f2 | delete characters in ARRAY1, do not translate | 22% |
| 2 | Elle écrit son résultat sur la sortie standard (**stdout**). | `man-tr` | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 80% |
| | |  | f2 | delete characters in ARRAY1, do not translate | 0% |
| 3 | Son fonctionnement repose sur une table entre deux chaînes de caractères : . | `man-tr` | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 14% |
| | |  | f2 | delete characters in ARRAY1, do not translate | 14% |
| 4 | Si oui, il le remplace par le caractère placé au même rang dans . | `man-tr` | f3 | replace each sequence of a repeated character that is listed in the last specified ARRAY, with a single occurrence of that character | 17% |
| | |  | f7 | ARRAY2 is extended to length of ARRAY1 by repeating its last character as necessary. | 17% |
| 5 | Pour éviter d'écrire tout l'alphabet, utilise une plage ordonnée comme ou . | `man-tr` | f8 | Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running LC_… | 12% |
| | |  | f9 | use the complement of ARRAY1 | 12% |
| 6 | Tu peux aussi utiliser des classes par paires, comme . | `man-tr` | f5 | while translating, [:lower:] and [:upper:] may be used in pairs to specify case conversion. | 33% |
| | |  | f8 | Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running LC_… | 17% |
| 7 | Si est plus courte que , répète son dernier caractère pour combler l'écart. | `man-tr` | f7 | ARRAY2 is extended to length of ARRAY1 by repeating its last character as necessary. | 33% |
| | |  | f3 | replace each sequence of a repeated character that is listed in the last specified ARRAY, with a single occurrence of that character | 17% |
| 8 | À l'inverse, si est plus longue que , les caractères en trop sont ignorés. | `man-tr` | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 20% |
| | |  | f2 | delete characters in ARRAY1, do not translate | 20% |
| 9 | Trois options rendent très utile pour nettoyer des exports bruts : - L'option (*delete*) supprime les caractères listés dans , sans remplacement. | `man-tr` | f2 | delete characters in ARRAY1, do not translate | 36% |
| | |  | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 14% |
| 10 | - L'option (*squeeze-repeats*) compresse chaque suite de caractères identiques et consécutifs en un seul caractère. | `man-tr` | f3 | replace each sequence of a repeated character that is listed in the last specified ARRAY, with a single occurrence of that character | 55% |
| | |  | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 18% |
| 11 | Si tu combines avec une traduction ou une suppression, la compression s'exécute après. | `man-tr` | f6 | Squeezing occurs after translation or deletion. | 67% |
| | |  | f5 | while translating, [:lower:] and [:upper:] may be used in pairs to specify case conversion. | 17% |
| 12 | - L'option (*complement*) inverse pour viser tous les caractères absents de la liste. | `man-tr` | f2 | delete characters in ARRAY1, do not translate | 25% |
| | |  | f3 | replace each sequence of a repeated character that is listed in the last specified ARRAY, with a single occurrence of that character | 25% |
| 13 | ne gère pleinement que les encodages à un octet par caractère. | `man-tr` | f8 | Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running LC_… | 80% |
| | |  | f7 | ARRAY2 is extended to length of ARRAY1 by repeating its last character as necessary. | 20% |
| 14 | Pire, une suppression ciblée peut découper un caractère multi-octet. | `man-tr` | f8 | Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running LC_… | 50% |
| | |  | f6 | Squeezing occurs after translation or deletion. | 12% |
| 15 | La commande affiche par défaut les 10 premières lignes d'un fichier sur . | `man-head` | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 71% |
| | |  | f12 | print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file | 43% |
| 16 | À l'inverse, affiche par défaut les 10 dernières lignes. | `man-tail` | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 80% |
| | |  | f15 | output the last NUM lines, instead of the last 10; or use -n +NUM to skip NUM-1 lines at the start | 60% |
| 17 | Si tu passes plusieurs fichiers, un **en-tête** indique le nom de chaque fichier. | `man-head` | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 62% |
| | |  | f11 | With no FILE, or when FILE is -, read standard input. | 12% |
| 18 | Si tu passes plusieurs fichiers, un **en-tête** indique le nom de chaque fichier. | `man-tail` | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 62% |
| | |  | f14 | With no FILE, or when FILE is -, read standard input. | 12% |
| 19 | L'option (*quiet*) masque ces en-têtes si tu veux une sortie brute. | `man-head` | f12 | print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file | 14% |
| | |  | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 0% |
| 20 | L'option (*quiet*) masque ces en-têtes si tu veux une sortie brute. | `man-tail` | f15 | output the last NUM lines, instead of the last 10; or use -n +NUM to skip NUM-1 lines at the start | 14% |
| | |  | f16 | output appended data as the file grows; | 14% |
| 21 | Sans fichier (ou avec ), elles lisent . | `man-head` | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 50% |
| | |  | f11 | With no FILE, or when FILE is -, read standard input. | 50% |
| 22 | Sans fichier (ou avec ), elles lisent . | `man-tail` | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 50% |
| | |  | f14 | With no FILE, or when FILE is -, read standard input. | 50% |
| 23 | De plus, et peuvent aussi compter en octets avec l'option (*bytes*). | `man-head` | f12 | print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file | 17% |
| | |  | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 0% |
| 24 | De plus, et peuvent aussi compter en octets avec l'option (*bytes*). | `man-tail` | f15 | output the last NUM lines, instead of the last 10; or use -n +NUM to skip NUM-1 lines at the start | 17% |
| | |  | f16 | output appended data as the file grows; | 17% |
| 25 | L'option fixe exactement le nombre de lignes à afficher : - affiche les 5 premières lignes. | `man-head` | f12 | print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file | 50% |
| | |  | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 38% |
| 26 | L'option fixe exactement le nombre de lignes à afficher : - affiche les 5 premières lignes. | `man-tail` | f15 | output the last NUM lines, instead of the last 10; or use -n +NUM to skip NUM-1 lines at the start | 50% |
| | |  | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 25% |
| 27 | Avec un signe moins ( ), affiche tout sauf les 2 dernières lignes. | `man-head` | f12 | print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file | 71% |
| | |  | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 29% |
| 28 | Avec un signe plus ( ), commence à la ligne 2. | `man-tail` | f15 | output the last NUM lines, instead of the last 10; or use -n +NUM to skip NUM-1 lines at the start | 67% |
| | |  | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 0% |
| 29 | Il utilise alors l'option (*follow*). | `man-tail` | f16 | output appended data as the file grows; | 50% |
| | |  | f17 | With --follow (-f), tail defaults to following the file descriptor, which means that even if a tail'ed file is renamed, tail will continue to track its end. | 50% |
| 30 | Ensuite, elle reste active et affiche chaque nouvelle ligne écrite à la fin du fichier. | `man-tail` | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 30% |
| | |  | f16 | output appended data as the file grows; | 30% |
| 31 | Même si le fichier est renommé, continue à le lire. | `man-tail` | f17 | With --follow (-f), tail defaults to following the file descriptor, which means that even if a tail'ed file is renamed, tail will continue to track its end. | 60% |
| | |  | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 20% |
| 32 | Utilise alors ou pour suivre le nom du fichier. | `man-tail` | f17 | With --follow (-f), tail defaults to following the file descriptor, which means that even if a tail'ed file is renamed, tail will continue to track its end. | 60% |
| | |  | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 20% |
| 33 | Elle attend et , et lit ses données depuis . | `man-tr` | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 25% |
| | |  | f2 | delete characters in ARRAY1, do not translate | 0% |
| 34 | De plus, ne gère pleinement que les locales à un octet par caractère. | `man-tr` | f8 | Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running LC_… | 100% |
| | |  | f7 | ARRAY2 is extended to length of ARRAY1 by repeating its last character as necessary. | 20% |
| 35 | #### À retenir - lit uniquement (via ou ) pour remplacer ( ), supprimer ( ) ou compresser ( ). | `man-tr` | f1 | Translate, squeeze, and/or delete characters from standard input, writing to standard output. STRING1 and STRING2 specify arrays of characters ARRAY1 and ARRAY2 that control the action. | 29% |
| | |  | f2 | delete characters in ARRAY1, do not translate | 0% |
| 36 | - travaille octet par octet : évite-le pour changer la casse de lettres accentuées en UTF-8. | `man-tr` | f8 | Full support is available only for safe single-byte locales, in which every possible input byte represents a single character. The C locale is safe in GNU systems, so you can avoid this issue in the shell by running LC_… | 25% |
| | |  | f5 | while translating, [:lower:] and [:upper:] may be used in pairs to specify case conversion. | 12% |
| 37 | - affiche les 10 premières lignes d'un fichier ou de ( règle le nombre). | `man-head` | f10 | Print the first 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 57% |
| | |  | f12 | print the first NUM lines instead of the first 10; with the leading '-', print all but the last NUM lines of each file | 43% |
| 38 | - affiche les 10 dernières lignes ( saute la première ligne). | `man-tail` | f15 | output the last NUM lines, instead of the last 10; or use -n +NUM to skip NUM-1 lines at the start | 67% |
| | |  | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 50% |
| 39 | - suit un fichier en direct jusqu'à . | `man-tail` | f17 | With --follow (-f), tail defaults to following the file descriptor, which means that even if a tail'ed file is renamed, tail will continue to track its end. | 50% |
| | |  | f13 | Print the last 10 lines of each FILE to standard output. With more than one FILE, precede each with a header giving the file name. | 25% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
