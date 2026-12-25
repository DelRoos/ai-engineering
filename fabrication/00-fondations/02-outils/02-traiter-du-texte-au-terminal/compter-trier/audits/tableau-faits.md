# Tableau des faits — compter-trier

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Compter lignes, mots, caractères et octets avec La commande (pour *word count*) mesure la taille d'un fichier texte. | `man-wc` | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 31% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 23% |
| 2 | Par défaut, elle affiche trois nombres : sauts de ligne, mots et octets. | `man-wc` | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 50% |
| | |  | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 50% |
| 3 | Le nom du fichier suit ces trois compteurs. | `man-wc` | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 20% |
| | |  | f3 | With no FILE, or when FILE is -, read standard input. | 20% |
| 4 | Avec plusieurs fichiers, elle ajoute une ligne de total à la fin. | `man-wc` | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 67% |
| | |  | f2 | A word is a nonempty sequence of non white space delimited by white space characters or by start or end of input. | 17% |
| 5 | Sans argument, ou avec , lit l'entrée standard (**stdin**). | `man-wc` | f3 | With no FILE, or when FILE is -, read standard input. | 80% |
| | |  | f2 | A word is a nonempty sequence of non white space delimited by white space characters or by start or end of input. | 20% |
| 6 | Pour , un mot est une suite non vide de caractères sans espace blanc. | `man-wc` | f2 | A word is a nonempty sequence of non white space delimited by white space characters or by start or end of input. | 100% |
| | |  | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 14% |
| 7 | Il est délimité par des espaces, des tabulations ou des sauts de ligne. | `man-wc` | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 40% |
| | |  | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 40% |
| 8 | Des **options** sélectionnent le compteur affiché : - (*lines*) affiche le nombre de sauts de ligne. | `man-wc` | f5 | -l, --lines print the newline counts | 56% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 44% |
| 9 | - (*words*) affiche le nombre de mots. | `man-wc` | f6 | -w, --words print the word counts | 100% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 75% |
| 10 | - (*bytes*) affiche la taille en octets. | `man-wc` | f7 | -c, --bytes print the byte counts -m, --chars print the character counts | 50% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 25% |
| 11 | - (*chars*) affiche le nombre de caractères. | `man-wc` | f7 | -c, --bytes print the byte counts -m, --chars print the character counts | 100% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 50% |
| 12 | Si tu combines plusieurs options, garde toujours un ordre fixe. | `man-wc` | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 29% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 14% |
| 13 | Elle affiche d'abord les sauts de ligne, puis les mots, les caractères, les octets et la longueur maximale. | `man-wc` | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 70% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 40% |
| 14 | ### Trier des lignes et des colonnes avec La commande trie les lignes d'un ou plusieurs fichiers. | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 12% |
| | |  | f11 | -u, --unique output only the first of lines with equal keys | 12% |
| 15 | Elle écrit le résultat sur la sortie standard (**stdout**). | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 80% |
| | |  | f10 | -r, --reverse reverse the result of comparisons | 20% |
| 16 | Comme , elle lit sans fichier ou avec . | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 67% |
| | |  | f12 | -t, --field-separator=SEP use SEP instead of non-blank to blank transition | 33% |
| 17 | Par défaut, compare les lignes entières caractère par caractère. | `man-sort` | f9 | -n, --numeric-sort compare according to string numerical value | 20% |
| | |  | f11 | -u, --unique output only the first of lines with equal keys | 20% |
| 18 | Utilise ces options pour adapter le tri : - (*numeric-sort*) compare selon la valeur numérique ( avant , puis ). | `man-sort` | f9 | -n, --numeric-sort compare according to string numerical value | 50% |
| | |  | f13 | KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. | 25% |
| 19 | - (*reverse*) inverse l'ordre du tri, du plus grand au plus petit ou de Z à A. | `man-sort` | f10 | -r, --reverse reverse the result of comparisons | 33% |
| | |  | f15 | The locale specified by the environment affects sort order. Set LC_ALL=C to get the traditional sort order that uses native byte values. | 33% |
| 20 | - (*unique*) ne garde que la première des lignes ayant des clés égales. | `man-sort` | f11 | -u, --unique output only the first of lines with equal keys | 86% |
| | |  | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| 21 | L'option (*field-separator*) fixe le **séparateur** de colonnes, par exemple . | `man-sort` | f12 | -t, --field-separator=SEP use SEP instead of non-blank to blank transition | 57% |
| | |  | f13 | KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. | 29% |
| 22 | Sans , découpe les champs au passage d'un caractère non blanc à un blanc. | `man-sort` | f12 | -t, --field-separator=SEP use SEP instead of non-blank to blank transition | 71% |
| | |  | f14 | If neither -t nor -b is in effect, characters in a field are counted from the beginning of the preceding whitespace. | 14% |
| 23 | L'option (*key*) désigne ensuite la **clé de tri** en comptant les colonnes depuis . | `man-sort` | f13 | KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. | 33% |
| | |  | f14 | If neither -t nor -b is in effect, characters in a field are counted from the beginning of the preceding whitespace. | 22% |
| 24 | Sa syntaxe complète s'écrit . | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| | |  | f9 | -n, --numeric-sort compare according to string numerical value | 0% |
| 25 | Pour trier uniquement sur la colonne 3 en mode numérique, écris . | `man-sort` | f9 | -n, --numeric-sort compare according to string numerical value | 17% |
| | |  | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| 26 | Le borne la clé à la troisième colonne seule. | `man-sort` | f13 | KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. | 20% |
| | |  | f14 | If neither -t nor -b is in effect, characters in a field are counted from the beginning of the preceding whitespace. | 20% |
| 27 | Sans borne de fin ( ), continuerait la comparaison jusqu'à la fin de la ligne. | `man-sort` | f13 | KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. | 17% |
| | |  | f14 | If neither -t nor -b is in effect, characters in a field are counted from the beginning of the preceding whitespace. | 17% |
| 28 | L'ordre de tri de dépend de la **locale** (réglage régional de l'environnement). | `man-sort` | f15 | The locale specified by the environment affects sort order. Set LC_ALL=C to get the traditional sort order that uses native byte values. | 57% |
| | |  | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| 29 | Pour obtenir l'ordre traditionnel par octets bruts (majuscules ASCII avant minuscules), préfixe par . | `man-sort` | f15 | The locale specified by the environment affects sort order. Set LC_ALL=C to get the traditional sort order that uses native byte values. | 20% |
| | |  | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| 30 | ### Filtrer et compter les répétitions avec La commande lit une entrée (fichier ou ) et filtre les lignes identiques **adjacentes**. | `man-uniq` | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 36% |
| | |  | f17 | 'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort -u' without 'uniq'. | 18% |
| 31 | Par défaut, elle ne garde que la première occurrence de chaque suite. | `man-uniq` | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 50% |
| | |  | f18 | -c, --count prefix lines by the number of occurrences | 17% |
| 32 | Le mot « adjacentes » est capital : compare chaque ligne uniquement à la ligne précédente. | `man-uniq` | f18 | -c, --count prefix lines by the number of occurrences | 25% |
| | |  | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 12% |
| 33 | Si apparaît en ligne 1 et en ligne 3, séparé par , garde les deux . | `man-uniq` | f18 | -c, --count prefix lines by the number of occurrences | 20% |
| | |  | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 0% |
| 34 | C'est pourquoi on place presque toujours avant . | `man-uniq` | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 0% |
| | |  | f17 | 'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort -u' without 'uniq'. | 0% |
| 35 | Si tu veux seulement retirer les doublons, remplace directement . | `man-uniq` | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 0% |
| | |  | f17 | 'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort -u' without 'uniq'. | 0% |
| 36 | L'atout de réside dans ses options de comptage et de filtrage : - (*count*) préfixe chaque ligne par son nombre d'occurrences. | `man-uniq` | f18 | -c, --count prefix lines by the number of occurrences | 55% |
| | |  | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 9% |
| 37 | - (*repeated*) n'affiche que les lignes répétées, une fois par groupe. | `man-uniq` | f19 | -d, --repeated only print duplicate lines, one for each group | 83% |
| | |  | f17 | 'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort -u' without 'uniq'. | 50% |
| 38 | - (*unique*) n'affiche que les lignes qui apparaissent une seule fois. | `man-uniq` | f19 | -d, --repeated only print duplicate lines, one for each group | 50% |
| | |  | f20 | -u, --unique only print unique lines | 50% |
| 39 | **Cause :** Par défaut, compare les textes caractère par caractère. | `man-sort` | f9 | -n, --numeric-sort compare according to string numerical value | 20% |
| | |  | f12 | -t, --field-separator=SEP use SEP instead of non-blank to blank transition | 20% |
| 40 | **Correction :** Ajoute (ou dans ) pour activer le tri numérique : **Symptôme :** Tu lances sur un fichier CSV séparé par , mais le tri ne bouge pas. | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 8% |
| | |  | f9 | -n, --numeric-sort compare according to string numerical value | 8% |
| 41 | **Cause :** Sans , découpe les colonnes sur les espaces blancs. | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| | |  | f9 | -n, --numeric-sort compare according to string numerical value | 0% |
| 42 | **Correction :** Précise toujours le séparateur avec et borne la colonne avec : **Symptôme :** Tu lances et apparaît avec à trois endroits différents. | `man-sort` | f12 | -t, --field-separator=SEP use SEP instead of non-blank to blank transition | 8% |
| | |  | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| 43 | **Cause :** ne détecte que les lignes identiques consécutives. | `man-uniq` | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 40% |
| | |  | f17 | 'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort -u' without 'uniq'. | 40% |
| 44 | **Correction :** Trie toujours les données avec avant d'appeler : Le fichier commence par une ligne d'en-tête ( ). | `man-uniq` | f18 | -c, --count prefix lines by the number of occurrences | 9% |
| | |  | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 0% |
| 45 | #### À retenir - compte sauts de ligne ( ), mots ( ), caractères ( ) et octets ( ) sur un fichier ou . | `man-wc` | f4 | The options below may be used to select which counts are printed, always in the following order: newline, word, character, byte, maximum line length. | 62% |
| | |  | f1 | Print newline, word, and byte counts for each FILE, and a total line if more than one FILE is specified. | 50% |
| 46 | - trie selon la locale ( trie par octets bruts). | `man-sort` | f13 | KEYDEF is F[.C][OPTS][,F[.C][OPTS]] for start and stop position, where F is a field number and C a character position in the field; both are origin 1, and the stop position defaults to the line's end. | 40% |
| | |  | f9 | -n, --numeric-sort compare according to string numerical value | 20% |
| 47 | Ajoute pour les nombres, pour inverser, et pour une colonne. | `man-sort` | f8 | Write sorted concatenation of all FILE(s) to standard output. With no FILE, or when FILE is -, read standard input. | 0% |
| | |  | f9 | -n, --numeric-sort compare according to string numerical value | 0% |
| 48 | - ne fusionne que les lignes adjacentes : trie avec avant ou , ou utilise . | `man-uniq` | f16 | Filter adjacent matching lines from INPUT (or standard input), writing to OUTPUT (or standard output). With no options, matching lines are merged to the first occurrence. | 33% |
| | |  | f17 | 'uniq' does not detect repeated lines unless they are adjacent. You may want to sort the input first, or use 'sort -u' without 'uniq'. | 33% |

## Termes en gras absents du glossaire

- pipes
- options
- locale
- adjacentes

## Sorties de commande sans date de relevé

- aucune
