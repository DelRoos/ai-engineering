# Tableau des faits — couper-colonnes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Lire ligne par ligne et écrire sur La commande lit chaque ligne d'un ou plusieurs fichiers, l'une après l'autre. | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 42% |
| | |  | f2 | With no FILE, or when FILE is -, read standard input. | 8% |
| 2 | Elle écrit les parties sélectionnées sur la sortie standard (**stdout**). | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 67% |
| | |  | f2 | With no FILE, or when FILE is -, read standard input. | 17% |
| 3 | Si tu ne donnes aucun nom de fichier, ou si tu passes , lit l'entrée standard (**stdin**). | `man-cut` | f2 | With no FILE, or when FILE is -, read standard input. | 56% |
| | |  | f1 | Print selected parts of lines from each FILE to standard output. | 11% |
| 4 | Pour découper une ligne, propose trois modes : pour les octets, pour les caractères et pour les champs. | `man-cut` | f7 | Use one, and only one of -b, -c or -f. | 38% |
| | |  | f10 | complement the set of selected bytes, characters or fields | 38% |
| 5 | Tu dois choisir un seul de ces trois modes à chaque appel. | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 14% |
| | |  | f7 | Use one, and only one of -b, -c or -f. | 14% |
| 6 | Par défaut, considère que ce délimiteur est la tabulation. | `man-cut` | f3 | use DELIM instead of TAB for field delimiter | 75% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 25% |
| 7 | Par défaut, considère que ce délimiteur est la tabulation. | `posix-cut` | f11 | Set the field delimiter to the character delim. The default is the <tab>. | 75% |
| | |  | f12 | Output fields shall be separated by a single occurrence of the field delimiter character. | 25% |
| 8 | Tu dois alors préciser ce séparateur avec l'option (pour *delimiter*). | `man-cut` | f3 | use DELIM instead of TAB for field delimiter | 33% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 33% |
| 9 | L'option n'accepte qu'un seul caractère. | `posix-cut` | f11 | Set the field delimiter to the character delim. The default is the <tab>. | 20% |
| | |  | f12 | Output fields shall be separated by a single occurrence of the field delimiter character. | 20% |
| 10 | Par défaut, l'option affiche cette ligne en entier sans la modifier. | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 33% |
| | |  | f3 | use DELIM instead of TAB for field delimiter | 33% |
| 11 | Pour les masquer, ajoute l'option (pour *only-delimited*). | `man-cut` | f5 | do not print lines not containing delimiters | 60% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 40% |
| 12 | Elle supprime de la sortie toutes les lignes qui ne contiennent pas le délimiteur. | `man-cut` | f5 | do not print lines not containing delimiters | 83% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 33% |
| 13 | ### Choisir des plages, inverser et garder l'ordre Les champs, les caractères et les octets sont toujours numérotés à partir de , jamais à partir de . | `man-cut` | f7 | Use one, and only one of -b, -c or -f. | 33% |
| | |  | f10 | complement the set of selected bytes, characters or fields | 33% |
| 14 | Pour sélectionner plusieurs morceaux, tu sépares leurs numéros par une virgule, comme . | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 12% |
| | |  | f2 | With no FILE, or when FILE is -, read standard input. | 0% |
| 15 | Tu peux aussi demander une **plage** (*range*) continue : - sélectionne du N-ième au M-ième élément inclus, par exemple . | `man-cut` | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 18% |
| | |  | f6 | select only these characters | 9% |
| 16 | - sélectionne du premier élément jusqu'au M-ième inclus, par exemple . | `man-cut` | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 14% |
| | |  | f6 | select only these characters | 14% |
| 17 | - sélectionne du N-ième élément jusqu'à la fin de la ligne, par exemple . | `man-cut` | f8 | Selected input is written in the same order that it is read, and is written exactly once. | 29% |
| | |  | f14 | from N'th to M'th (included) byte, character or field | 29% |
| 18 | Si tu demandes un numéro de colonne qui n'existe pas sur une ligne, ne déclenche aucune erreur. | `posix-cut` | f13 | It shall not be an error to select fields not present in the input line. | 25% |
| | |  | f11 | Set the field delimiter to the character delim. The default is the <tab>. | 0% |
| 19 | écrit toujours les morceaux dans l'ordre d'origine de la ligne, et une seule fois chacun. | `man-cut` | f8 | Selected input is written in the same order that it is read, and is written exactly once. | 56% |
| | |  | f1 | Print selected parts of lines from each FILE to standard output. | 11% |
| 20 | L'option inverse ta sélection : elle affiche tout sauf les champs ou caractères demandés. | `man-cut` | f10 | complement the set of selected bytes, characters or fields | 89% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 44% |
| 21 | L'option remplace le séparateur d'entrée dans le résultat affiché, par exemple pour transformer une virgule en tabulation. | `man-cut` | f9 | use STRING as the output delimiter the default is to use the input delimiter | 30% |
| | |  | f3 | use DELIM instead of TAB for field delimiter | 20% |
| 22 | Dans ce cas, utilise l'option (pour *characters*). | `man-cut` | f6 | select only these characters | 50% |
| | |  | f10 | complement the set of selected bytes, characters or fields | 50% |
| 23 | découpe à chaque occurrence du caractère délimiteur, sans jamais les regrouper. | `posix-cut` | f12 | Output fields shall be separated by a single occurrence of the field delimiter character. | 43% |
| | |  | f11 | Set the field delimiter to the character delim. The default is the <tab>. | 29% |
| 24 | Selon la norme RFC 4180, un champ CSV qui contient une virgule doit être entouré de guillemets doubles. | `rfc-4180` | f15 | Fields containing line breaks (CRLF), double quotes, and commas should be enclosed in double-quotes. | 38% |
| 25 | Sortie relevée le 23 décembre 2026 : **Cause :** Sans , cherche une tabulation sur chaque ligne. | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 22% |
| | |  | f3 | use DELIM instead of TAB for field delimiter | 11% |
| 26 | Comme aucune ligne du CSV ne contient de tabulation, affiche les lignes entières par défaut. | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 20% |
| | |  | f3 | use DELIM instead of TAB for field delimiter | 20% |
| 27 | Sortie relevée le 23 décembre 2026 : **Cause :** réécrit toujours les champs sélectionnés dans l'ordre où ils apparaissent dans la ligne d'origine. | `man-cut` | f8 | Selected input is written in the same order that it is read, and is written exactly once. | 23% |
| | |  | f1 | Print selected parts of lines from each FILE to standard output. | 8% |
| 28 | #### À retenir - extrait des colonnes ou des caractères d'un fichier ou de et les affiche sur dans l'ordre d'origine. | `man-cut` | f1 | Print selected parts of lines from each FILE to standard output. | 33% |
| | |  | f8 | Selected input is written in the same order that it is read, and is written exactly once. | 22% |
| 29 | - Avec , la tabulation est le délimiteur par défaut ; précise un autre caractère unique avec et ignore les lignes sans séparateur avec . | `man-cut` | f3 | use DELIM instead of TAB for field delimiter | 30% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 20% |
| 30 | - Avec , la tabulation est le délimiteur par défaut ; précise un autre caractère unique avec et ignore les lignes sans séparateur avec . | `posix-cut` | f11 | Set the field delimiter to the character delim. The default is the <tab>. | 50% |
| | |  | f12 | Output fields shall be separated by a single occurrence of the field delimiter character. | 20% |
| 31 | - Tu peux sélectionner des listes ( ), des plages ( , , ) ou inverser la sélection avec . | `man-cut` | f10 | complement the set of selected bytes, characters or fields | 17% |
| | |  | f14 | from N'th to M'th (included) byte, character or field | 17% |
| 32 | - Avec , tu coupes par position de caractère, sans délimiteur, ce qui convient aux journaux à largeur fixe. | `man-cut` | f3 | use DELIM instead of TAB for field delimiter | 12% |
| | |  | f4 | select only these fields; also print any line that contains no delimiter character, unless the -s option is specified | 12% |
| 33 | - ne regroupe pas les séparateurs répétés et ne comprend pas les guillemets des fichiers CSV. | `posix-cut` | f11 | Set the field delimiter to the character delim. The default is the <tab>. | 0% |
| | |  | f12 | Output fields shall be separated by a single occurrence of the field delimiter character. | 0% |
| 34 | - ne regroupe pas les séparateurs répétés et ne comprend pas les guillemets des fichiers CSV. | `rfc-4180` | f15 | Fields containing line breaks (CRLF), double quotes, and commas should be enclosed in double-quotes. | 29% |

## Termes en gras absents du glossaire

- délimiteur
- plage

## Sorties de commande sans date de relevé

- aucune
