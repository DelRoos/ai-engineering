# Tableau des faits — lire-chercher

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | La commande lit un ou plusieurs fichiers et envoie tout leur texte vers la sortie standard, c'est-à-dire ton écran. | `man-cat` | f1 | Concatenate FILE(s) to standard output. | 43% |
| | |  | f2 | -n, --number number all output lines | 7% |
| 2 | Son nom vient de l'anglais *concatenate* (concaténer), car elle sait aussi coller plusieurs fichiers bout à bout. | `man-cat` | f1 | Concatenate FILE(s) to standard output. | 25% |
| | |  | f2 | -n, --number number all output lines | 0% |
| 3 | Pour afficher les numéros de ligne devant chaque ligne du fichier, tu ajoutes l'option . | `man-cat` | f2 | -n, --number number all output lines | 12% |
| | |  | f1 | Concatenate FILE(s) to standard output. | 0% |
| 4 | La commande affiche le début du fichier dans le terminal et attend tes ordres au clavier. | `man-less` | f3 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 50% |
| | |  | f4 | Search forward in the file for the N-th line containing the pattern. N defaults to 1. | 12% |
| 5 | Contrairement à un éditeur complet, n'a pas besoin de charger tout le fichier avant de s'ouvrir. | `man-less` | f3 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 30% |
| | |  | f4 | Search forward in the file for the N-th line containing the pattern. N defaults to 1. | 0% |
| 6 | Dans , tu descends avec Espace ou Entrée, et tu remontes avec . | `man-less` | f4b | Scroll forward N lines, default one window | 50% |
| | |  | f3 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 0% |
| 7 | La commande saute alors vers l'avant jusqu'à la première ligne correspondante. | `man-less` | f4 | Search forward in the file for the N-th line containing the pattern. N defaults to 1. | 44% |
| | |  | f4b | Scroll forward N lines, default one window | 22% |
| 8 | Par défaut, cette recherche distingue les majuscules des minuscules. | `man-less` | f4d | By default, searching is case-sensitive (uppercase and lowercase are considered different); | 100% |
| | |  | f3 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 0% |
| 9 | Quand tu as fini ta lecture, appuie simplement sur pour quitter et retrouver l'invite du terminal. | `man-less` | f3 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 11% |
| | |  | f5 | q or Q or :q or :Q or ZZ Exits less. | 11% |
| 10 | La syntaxe générale s'écrit . | `gnu-grep-invoking` | f6b | grep [option]... [patterns] [file]... | 67% |
| | |  | f6 | Typically patterns should be quoted when grep is used in a shell command. | 0% |
| 11 | Il est recommandé de toujours placer le motif entre guillemets dans le terminal. | `gnu-grep-invoking` | f6 | Typically patterns should be quoted when grep is used in a shell command. | 57% |
| | |  | f6b | grep [option]... [patterns] [file]... | 0% |
| 12 | Lorsque tu cherches dans plusieurs fichiers à la fois, affiche automatiquement le nom du fichier devant chaque ligne trouvée. | `gnu-grep-prefix` | f11 | This is the default when there is more than one file to search. | 54% |
| | |  | f10 | Prefix each line of output with the 1-based line number within its input file. | 31% |
| 13 | ### Les options essentielles de Pour adapter la recherche à chaque situation, propose des options courtes que tu peux combiner ensemble : - ignore la différence entre majuscules et minuscules : , et correspondent tous a… | `gnu-grep-matching` | f7 | Ignore case distinctions in patterns and input data, so that characters that differ only in case match each other. | 25% |
| | |  | f8 | Invert the sense of matching, to select non-matching lines. | 10% |
| 14 | - ajoute au début de chaque ligne trouvée son numéro de ligne dans le fichier, en commençant à . | `gnu-grep-prefix` | f10 | Prefix each line of output with the 1-based line number within its input file. | 62% |
| | |  | f11 | This is the default when there is more than one file to search. | 50% |
| 15 | - parcourt récursivement tous les fichiers d'un dossier et de ses sous-dossiers. | `gnu-grep-files` | f12 | For each directory operand, read and process all files in that directory, recursively. | 62% |
| | |  | f12b | Note that if no file operand is given, grep searches the working directory. | 12% |
| 16 | Si tu ne donnes aucun fichier avec , fouille le dossier de travail courant. | `gnu-grep-files` | f12b | Note that if no file operand is given, grep searches the working directory. | 86% |
| | |  | f12 | For each directory operand, read and process all files in that directory, recursively. | 0% |
| 17 | - inverse le filtre : garde uniquement les lignes sans le motif. | `gnu-grep-matching` | f8 | Invert the sense of matching, to select non-matching lines. | 50% |
| | |  | f7 | Ignore case distinctions in patterns and input data, so that characters that differ only in case match each other. | 17% |
| 18 | - remplace l'affichage des lignes par un simple compteur : il indique combien de lignes correspondent dans chaque fichier. | `gnu-grep-output` | f9 | Suppress normal output; instead print a count of matching lines for each input file. | 40% |
| 19 | Dans les motifs de base de , quatre symboles te suffisent pour couvrir la majorité des besoins : - Le point remplace n'importe quel caractère unique. | `gnu-grep-regex` | f13 | The period ‘.’ matches any single character. | 36% |
| | |  | f13b | The preceding item is matched zero or more times. | 0% |
| 20 | - L'étoile répète l'élément qui la précède zéro fois ou plus. | `gnu-grep-regex` | f13b | The preceding item is matched zero or more times. | 67% |
| | |  | f13 | The period ‘.’ matches any single character. | 0% |
| 21 | - L'accent circonflexe force le motif à correspondre au tout début de la ligne. | `gnu-grep-anchoring` | f14 | The caret ‘^’ and the dollar sign ‘$’ are special characters that respectively match the empty string at the beginning and end of a line. | 50% |
| 22 | - Le dollar force le motif à correspondre à la toute fin de la ligne. | `gnu-grep-anchoring` | f14 | The caret ‘^’ and the dollar sign ‘$’ are special characters that respectively match the empty string at the beginning and end of a line. | 43% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
