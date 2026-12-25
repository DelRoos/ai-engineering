# Tableau des faits — trouver-fichiers

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle entre dans un dossier, examine chaque élément, puis plonge dans chaque sous-dossier trouvé. | `gnu-findutils` | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 11% |
| | |  | f8 | True if the file is of type c: | 11% |
| 2 | Sans dossier de départ, démarre dans le dossier courant . | `gnu-findutils` | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 75% |
| | |  | f8 | True if the file is of type c: | 25% |
| 3 | À chaque entrée rencontrée, évalue tes critères de gauche à droite. | `gnu-findutils` | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 29% |
| | |  | f2 | You can omit the operator between two primaries; it defaults to ‘-and’. | 14% |
| 4 | Deux critères placés côte à côte sont reliés par un ET logique implicite. | `gnu-findutils` | f2 | You can omit the operator between two primaries; it defaults to ‘-and’. | 86% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 0% |
| 5 | Par défaut, il affiche le chemin trouvé grâce à l'action implicite . | `gnu-findutils` | f3 | The ‘-print’ action is performed on all files for which the entire expression is true (see Print File Name), unless the expression contains an action other than ‘-prune’ or ‘-quit’. | 29% |
| | |  | f2 | You can omit the operator between two primaries; it defaults to ‘-and’. | 14% |
| 6 | ### Filtrer par nom sans piéger le shell Pour chercher un fichier par son nom, tu utilises le test suivi d'un **motif** (*pattern*). | `gnu-findutils` | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 42% |
| | |  | f5 | Notice that the wildcard must be enclosed in quotes in order to protect it from expansion by the shell. | 17% |
| 7 | Il s'applique uniquement au nom final du fichier, sans les dossiers parents. | `gnu-findutils` | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 57% |
| | |  | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 14% |
| 8 | Attention : tient compte de la casse, c'est-à-dire de la différence entre majuscules et minuscules. | `gnu-findutils` | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 20% |
| | |  | f14 | True if the file was last accessed (or its status changed, or it was modified) n*24 hours ago. The number of 24-hour periods since the file’s timestamp is always rounded down; therefore 0 means “less than 24 hours ago”,… | 10% |
| 9 | Pour ignorer la casse, utilise à la place de . | `gnu-findutils` | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 25% |
| | |  | f10 | Options take effect immediately, rather than being evaluated for each file when their place in the expression is reached. Therefore, for clarity, it is best to place them at the beginning of the expression. | 25% |
| 10 | Dès qu'un motif contient un joker, entoure-le de guillemets simples ou doubles, par exemple . | `gnu-findutils` | f5 | Notice that the wildcard must be enclosed in quotes in order to protect it from expansion by the shell. | 30% |
| | |  | f3 | The ‘-print’ action is performed on all files for which the entire expression is true (see Print File Name), unless the expression contains an action other than ‘-prune’ or ‘-quit’. | 10% |
| 11 | Sans guillemets, le shell lit l'étoile avant même de lancer . | `gnu-bash` | f6 | If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 14% |
| | |  | f7 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. | 14% |
| 12 | Il la remplace alors par les fichiers du dossier courant qui correspondent au motif. | `gnu-bash` | f6 | If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 57% |
| | |  | f7 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. | 0% |
| 13 | Les guillemets simples bloquent cette transformation : reçoit ainsi le motif intact. | `gnu-bash` | f7 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. | 25% |
| | |  | f6 | If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 12% |
| 14 | Le test permet de ne garder qu'une sorte d'entrée : - sélectionne uniquement les fichiers ordinaires ; - sélectionne uniquement les dossiers ; - sélectionne uniquement les liens symboliques. | `gnu-findutils` | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 15% |
| | |  | f3 | The ‘-print’ action is performed on all files for which the entire expression is true (see Print File Name), unless the expression contains an action other than ‘-prune’ or ‘-quit’. | 8% |
| 15 | L'option suivie d'un entier positif ou nul limite la descente sous le point de départ. | `gnu-findutils` | f9 | Descend at most levels (a non-negative integer) levels of directories below the command line arguments. | 36% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 18% |
| 16 | Comme est une option globale, place-la de préférence juste après le point de départ, avant tes tests. | `gnu-findutils` | f10 | Options take effect immediately, rather than being evaluated for each file when their place in the expression is reached. Therefore, for clarity, it is best to place them at the beginning of the expression. | 36% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 18% |
| 17 | Le test filtre les fichiers selon leur taille. | `gnu-findutils` | f8 | True if the file is of type c: | 33% |
| | |  | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 33% |
| 18 | Utilise pour les mébioctets ( ) et pour les gibioctets ( ). | `gnu-findutils` | f12 | True if the file uses n units of space, rounding up. The units are 512-byte blocks by default, but they can be changed by adding a one-character suffix to n: | 67% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 0% |
| 19 | Sans lettre d'unité, compte en blocs de 512 octets. | `gnu-findutils` | f12 | True if the file uses n units of space, rounding up. The units are 512-byte blocks by default, but they can be changed by adding a one-character suffix to n: | 50% |
| | |  | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 17% |
| 20 | Tu ajoutes devant le nombre pour « plus grand que », ou pour « plus petit que ». | `gnu-findutils` | f11 | Numeric arguments can be specified as +n for greater than n, -n for less than n, n for exactly n. | 20% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 0% |
| 21 | Sans signe, le test cherche une valeur exacte. | `gnu-findutils` | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 20% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 0% |
| 22 | Attention à l'arrondi : arrondit toujours la taille réelle vers l'unité supérieure avant de comparer. | `gnu-findutils` | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 45% |
| | |  | f5 | Notice that the wildcard must be enclosed in quotes in order to protect it from expansion by the shell. | 9% |
| 23 | Un fichier de 100 octets pèse donc 1 MiB arrondi et échoue au test . | `gnu-findutils` | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 44% |
| | |  | f14 | True if the file was last accessed (or its status changed, or it was modified) n*24 hours ago. The number of 24-hour periods since the file’s timestamp is always rounded down; therefore 0 means “less than 24 hours ago”,… | 22% |
| 24 | Pour suivre les fichiers récents, tu utilises suivi d'un nombre de jours, comptés par tranches de 24 heures. | `gnu-findutils` | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 9% |
| | |  | f3 | The ‘-print’ action is performed on all files for which the entire expression is true (see Print File Name), unless the expression contains an action other than ‘-prune’ or ‘-quit’. | 9% |
| 25 | Ce nombre est arrondi vers le bas : signifie moins de 24 heures, entre 24 et 48 heures. | `gnu-findutils` | f14 | True if the file was last accessed (or its status changed, or it was modified) n*24 hours ago. The number of 24-hour periods since the file’s timestamp is always rounded down; therefore 0 means “less than 24 hours ago”,… | 62% |
| | |  | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 38% |
| 26 | Avec , trouve les fichiers modifiés il y a moins de 7 jours. | `gnu-findutils` | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 60% |
| | |  | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 20% |
| 27 | Avec , trouve les fichiers modifiés il y a plus de 30 jours. | `gnu-findutils` | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 50% |
| | |  | f1b | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 25% |
| 28 | Dès que voit , il n'applique plus l'affichage par défaut . | `gnu-findutils` | f3 | The ‘-print’ action is performed on all files for which the entire expression is true (see Print File Name), unless the expression contains an action other than ‘-prune’ or ‘-quit’. | 20% |
| | |  | f1 | If no starting-point is specified, the current directory ‘.’ is assumed. | 0% |
| 29 | Dans , tu écris la commande à lancer, puis là où insère le chemin trouvé. | `posix-find` | f15 | If the primary expression is punctuated by a <semicolon>, the utility utility_name shall be invoked once for each pathname and the primary shall evaluate as true if the utility returns a zero value as exit status. | 43% |
| 30 | Tu termines l'action par ou par . | `posix-find` | f15 | If the primary expression is punctuated by a <semicolon>, the utility utility_name shall be invoked once for each pathname and the primary shall evaluate as true if the utility returns a zero value as exit status. | 0% |
| 31 | Il empêche le shell de couper la ligne au point-virgule avant que ne le lise. | `gnu-bash` | f6 | If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 0% |
| | |  | f7 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. | 0% |
| 32 | La différence entre et change la vitesse d'exécution : - avec , lance la commande une fois séparément pour chaque fichier trouvé ; - avec , groupe un maximum de chemins dans un seul appel. | `posix-find` | f15 | If the primary expression is punctuated by a <semicolon>, the utility utility_name shall be invoked once for each pathname and the primary shall evaluate as true if the utility returns a zero value as exit status. | 35% |
| 33 | La différence entre et change la vitesse d'exécution : - avec , lance la commande une fois séparément pour chaque fichier trouvé ; - avec , groupe un maximum de chemins dans un seul appel. | `gnu-findutils` | f14 | True if the file was last accessed (or its status changed, or it was modified) n*24 hours ago. The number of 24-hour periods since the file’s timestamp is always rounded down; therefore 0 means “less than 24 hours ago”,… | 12% |
| | |  | f16b | Only one ‘{}’ is allowed within the command, and it must appear at the end, immediately before the ‘+’. | 12% |
| 34 | Pour utiliser , le bloc doit être placé tout à la fin, juste avant le . | `gnu-findutils` | f16b | Only one ‘{}’ is allowed within the command, and it must appear at the end, immediately before the ‘+’. | 78% |
| | |  | f16 | The ‘-execdir’ and ‘-exec’ actions have variants that build command lines containing as many matched files as possible. | 44% |
| 35 | Le shell a remplacé par avant de lancer , ce qui casse la commande. | `gnu-findutils` | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 33% |
| | |  | f5 | Notice that the wildcard must be enclosed in quotes in order to protect it from expansion by the shell. | 33% |
| 36 | Le shell a remplacé par avant de lancer , ce qui casse la commande. | `gnu-bash` | f6 | If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 0% |
| | |  | f7 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. | 0% |
| 37 | **Cause** : arrondit la taille de chaque fichier à l'unité supérieure avant de tester. | `gnu-findutils` | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 56% |
| | |  | f4 | True if the base of the file name (the path with the leading directories removed) matches shell pattern pattern. For ‘-iname’, the match is case-insensitive. | 11% |
| 38 | Comme exige moins de 1 MiB, seul un fichier vide (0 octet) passe. | `gnu-findutils` | f13 | Bear in mind that the size is rounded up to the next unit. Therefore ‘-size -1M’ is not equivalent to ‘-size -1048576c’. The former only matches empty files, the latter matches files from 0 to 1,048,575 bytes. | 56% |
| | |  | f14 | True if the file was last accessed (or its status changed, or it was modified) n*24 hours ago. The number of 24-hour periods since the file’s timestamp is always rounded down; therefore 0 means “less than 24 hours ago”,… | 22% |

## Termes en gras absents du glossaire

- caractère d'échappement

## Sorties de commande sans date de relevé

- aucune
