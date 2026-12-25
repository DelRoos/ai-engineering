# Tableau des faits — jokers

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ils servent à décrire un **motif** (*pattern*) pour sélectionner plusieurs fichiers à la fois. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 25% |
| | |  | f4 | When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set. | 25% |
| 2 | C'est , ton **shell**, qui lit le motif et cherche les fichiers correspondants dans le dossier. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 25% |
| | |  | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 25% |
| 3 | Il remplace ensuite le motif par la liste triée des vrais noms de fichiers. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 62% |
| | |  | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 12% |
| 4 | Cette opération porte le nom d'**expansion des noms de fichiers** (*filename expansion*). | `bash-filename-expansion` | f4 | When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set. | 43% |
| | |  | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 29% |
| 5 | Tu tapes une commande contenant un caractère spécial non protégé ( , ou ). | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 14% |
| | |  | f5 | When matching a filename, the slash character must always be matched explicitly by a slash in the pattern | 14% |
| 6 | Juste après avoir découpé ta ligne en mots, inspecte le dossier ciblé. | `bash-shell-expansions` | f2 | The order of expansions is: brace expansion; tilde expansion, parameter and variable expansion, arithmetic expansion, and command substitution (done in a left-to-right fashion); word splitting; filename expansion; and q… | 33% |
| 7 | Il remplace le mot contenant le joker par la liste triée des fichiers qui correspondent. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 62% |
| | |  | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 0% |
| 8 | Seulement ensuite, lance la commande ( , , ou ) avec cette liste d'arguments. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 17% |
| | |  | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 0% |
| 9 | D'abord, l'assistant n'ouvre pas les tiroirs fermés : ne traverse jamais les sous-dossiers. | `bash-filename-expansion` | f5 | When matching a filename, the slash character must always be matched explicitly by a slash in the pattern | 22% |
| | |  | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 0% |
| 10 | Les fichiers commençant par un point sont ignorés par défaut. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 20% |
| | |  | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 20% |
| 11 | ### Les quatre jokers de base Pour construire tes motifs, reconnaît trois mécanismes principaux, déclinés en quatre formes courantes ci-dessous. | `bash-pattern-matching` | f11 | A backslash escapes the following character; the escaping backslash is discarded when matching. The special pattern characters must be quoted if they are to be matched literally. | 8% |
| | |  | f6 | Matches any string, including the null string. | 0% |
| 12 | \| Joker \| Ce qu'il remplace \| Exemple \| Correspond à \| Ne correspond pas à \| \| --- \| --- \| --- \| --- \| --- \| \| \| Zéro, un ou plusieurs caractères \| \| , , \| , \| \| \| Exactement un caractère \| \| , \| … | `bash-pattern-matching` | f6 | Matches any string, including the null string. | 56% |
| | |  | f7 | Matches any single character. | 22% |
| 13 | Le joker est plus strict : il exige *exactement un caractère* à cet endroit. | `bash-pattern-matching` | f7 | Matches any single character. | 43% |
| | |  | f6 | Matches any string, including the null string. | 29% |
| 14 | Les crochets sélectionnent *un seul caractère* pris dans la liste écrite entre les crochets. | `bash-pattern-matching` | f8 | Matches any one of the characters enclosed between the brackets. | 50% |
| | |  | f9 | A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, using the current locale’s collating sequence and character set, matches. If the f… | 25% |
| 15 | Tu peux lister les caractères un par un ( ) ou définir une plage ( , ). | `bash-pattern-matching` | f9 | A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, using the current locale’s collating sequence and character set, matches. If the f… | 40% |
| | |  | f6 | Matches any string, including the null string. | 20% |
| 16 | Un juste après le crochet ouvrant ( ) inverse la règle : il exclut ces caractères. | `bash-pattern-matching` | f9 | A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, using the current locale’s collating sequence and character set, matches. If the f… | 25% |
| | |  | f6 | Matches any string, including the null string. | 12% |
| 17 | L'ordre des caractères dépend de la langue configurée sur ton système. | `bash-pattern-matching` | f9 | A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, using the current locale’s collating sequence and character set, matches. If the f… | 33% |
| | |  | f6 | Matches any string, including the null string. | 17% |
| 18 | Dans beaucoup de configurations système (locales), le tri mélange minuscules et majuscules ( , , , , …). | `bash-pattern-matching` | f10 | Many locales sort characters in dictionary order, and in these locales ‘[a-dx-z]’ is typically not equivalent to ‘[abcdxyz]’; it might be equivalent to ‘[aBbCcDdxYyZz]’, for example. | 25% |
| | |  | f6 | Matches any string, including the null string. | 0% |
| 19 | Le motif peut donc inclure ou . | `bash-pattern-matching` | f10 | Many locales sort characters in dictionary order, and in these locales ‘[a-dx-z]’ is typically not equivalent to ‘[abcdxyz]’; it might be equivalent to ‘[aBbCcDdxYyZz]’, for example. | 50% |
| | |  | f6 | Matches any string, including the null string. | 0% |
| 20 | Le séparateur doit toujours être écrit explicitement dans le motif. | `bash-filename-expansion` | f5 | When matching a filename, the slash character must always be matched explicitly by a slash in the pattern | 86% |
| | |  | f4 | When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set. | 71% |
| 21 | Ensuite, les fichiers cachés dont le nom commence par un point (comme ) sont ignorés par ou . | `bash-filename-expansion` | f4 | When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set. | 22% |
| | |  | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 11% |
| 22 | Pour les inclure, le point initial doit apparaître au début du motif, par exemple . | `bash-filename-expansion` | f4 | When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set. | 50% |
| | |  | f5 | When matching a filename, the slash character must always be matched explicitly by a slash in the pattern | 25% |
| 23 | Il laisse le motif tel quel dans la commande. | `bash-filename-expansion` | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 80% |
| | |  | f4 | When a pattern is used for filename expansion, the character ‘.’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option dotglob is set. | 20% |
| 24 | ### Guillemets et espaces dans les noms de fichiers Les guillemets doubles ( ) protègent un texte pour que n'interprète pas les jokers. | `bash-double-quotes` | f12 | Enclosing characters in double quotes (‘"’) preserves the literal value of all characters within the quotes, with the exception of ‘$’, ‘`’, ‘\’, and, when history expansion is enabled, ‘!’. | 56% |
| 25 | Si tu entoures un joker de guillemets, comme , tu désactives l'expansion. | `bash-filename-expansion` | f1 | Bash scans each word for the characters ‘*’, ‘?’, and ‘[’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern | 17% |
| | |  | f3 | If no matching filenames are found, and the shell option nullglob is disabled, the word is left unchanged. | 0% |
| 26 | C'est alors la commande ( ) qui cherche un vrai fichier nommé littéralement . | `bash-pattern-matching` | f11 | A backslash escapes the following character; the escaping backslash is discarded when matching. The special pattern characters must be quoted if they are to be matched literally. | 12% |
| | |  | f6 | Matches any string, including the null string. | 0% |
| 27 | Quand tu tapes sans guillemets, fait l'expansion *après* avoir découpé la ligne en mots. | `bash-shell-expansions` | f2 | The order of expansions is: brace expansion; tilde expansion, parameter and variable expansion, arithmetic expansion, and command substitution (done in a left-to-right fashion); word splitting; filename expansion; and q… | 40% |
| 28 | Il n'existe pas de corbeille ni de commande pour annuler une suppression. | `tlcl-manipulating-files` | f13 | Linux does not have an undelete command. Once you delete something with rm, it's gone. You can inflict terrific damage on your system with rm if you are not careful, particularly with wildcards. | 80% |
| | |  | f14 | Before you use rm with wildcards, try this helpful trick: construct your command using ls instead. By doing this, you can see the effect of your wildcards before you delete files. | 20% |
| 29 | Combiner avec un joker comme peut donc effacer tout un dossier en un instant. | `tlcl-manipulating-files` | f13 | Linux does not have an undelete command. Once you delete something with rm, it's gone. You can inflict terrific damage on your system with rm if you are not careful, particularly with wildcards. | 22% |
| | |  | f14 | Before you use rm with wildcards, try this helpful trick: construct your command using ls instead. By doing this, you can see the effect of your wildcards before you delete files. | 11% |
| 30 | Tape d'abord la commande avec à la place de . | `tlcl-manipulating-files` | f14 | Before you use rm with wildcards, try this helpful trick: construct your command using ls instead. By doing this, you can see the effect of your wildcards before you delete files. | 50% |
| | |  | f13 | Linux does not have an undelete command. Once you delete something with rm, it's gone. You can inflict terrific damage on your system with rm if you are not careful, particularly with wildcards. | 25% |
| 31 | Si la liste est exacte, rappelle la ligne avec la flèche haut et remplace par . | `tlcl-manipulating-files` | f14 | Before you use rm with wildcards, try this helpful trick: construct your command using ls instead. By doing this, you can see the effect of your wildcards before you delete files. | 29% |
| | |  | f13 | Linux does not have an undelete command. Once you delete something with rm, it's gone. You can inflict terrific damage on your system with rm if you are not careful, particularly with wildcards. | 0% |

## Termes en gras absents du glossaire

- jokers
- expansion des noms de fichiers
- globbing

## Sorties de commande sans date de relevé

- aucune
