# Tableau des faits — sed

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | est un **stream editor** (en français : éditeur de flux). | `man-sed` | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 80% |
| | |  | f11 | Match the last line. | 20% |
| 2 | Il lit du texte depuis un fichier ou depuis l'entrée standard (**stdin**) via un **pipe** ( ). | `man-sed` | f5 | All remaining arguments are names of input files; if no input files are specified, then the standard input is read. | 33% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 22% |
| 3 | Il applique des transformations simples sur ce flux, puis écrit le résultat sur la sortie standard (**stdout**). | `man-sed` | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 20% |
| | |  | f5 | All remaining arguments are names of input files; if no input files are specified, then the standard input is read. | 10% |
| 4 | Contrairement à un éditeur classique, lit l'entrée ligne par ligne en une seule passe. | `man-sed` | f2 | sed works by making only one pass over the input(s), and is consequently more efficient. | 38% |
| | |  | f6 | Delete pattern space. Start next cycle. | 25% |
| 5 | Cette méthode le rend rapide, même sur de gros fichiers. | `man-sed` | f2 | sed works by making only one pass over the input(s), and is consequently more efficient. | 17% |
| | |  | f4 | edit files in place (makes backup if SUFFIX supplied) | 17% |
| 6 | Il copie la ligne courante dans une mémoire temporaire appelée **pattern space** (espace de motif). | `man-sed` | f6 | Delete pattern space. Start next cycle. | 30% |
| | |  | f3 | suppress automatic printing of pattern space | 20% |
| 7 | Il vérifie si la ligne correspond à l'**adresse** demandée (un numéro, une plage ou un motif). | `man-sed` | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 25% |
| | |  | f11 | Match the last line. | 25% |
| 8 | Si oui, il exécute la commande sur le **pattern space** (remplacer, supprimer ou afficher). | `man-sed` | f6 | Delete pattern space. Start next cycle. | 38% |
| | |  | f7 | Print the current pattern space. | 38% |
| 9 | Par défaut, il affiche le contenu final du **pattern space** sur . | `ss64-bash-sed` | f16 | By default, SED will print out the pattern space at then end of each cycle through the script. These options disable this automatic printing, and SED will only produce output when explicitly told to via the 'p' command. | 67% |
| | |  | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 0% |
| 10 | Puis il vide cette mémoire et passe à la ligne suivante. | `man-sed` | f6 | Delete pattern space. Start next cycle. | 50% |
| | |  | f2 | sed works by making only one pass over the input(s), and is consequently more efficient. | 17% |
| 11 | Il affiche seulement le texte transformé à l'écran. | `ss64-bash-sed` | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 20% |
| | |  | f16 | By default, SED will print out the pattern space at then end of each cycle through the script. These options disable this automatic printing, and SED will only produce output when explicitly told to via the 'p' command. | 20% |
| 12 | Sans option ni , le premier argument non optionnel est le script . | `man-sed` | f5 | All remaining arguments are names of input files; if no input files are specified, then the standard input is read. | 67% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 0% |
| 13 | Les arguments suivants sont les fichiers à lire. | `man-sed` | f5 | All remaining arguments are names of input files; if no input files are specified, then the standard input is read. | 75% |
| | |  | f4 | edit files in place (makes backup if SUFFIX supplied) | 25% |
| 14 | Pour corriger toutes les occurrences sur chaque ligne, ajoute le **flag** (indicateur d'option) (*global*). | `ss64-bash-sed` | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 40% |
| | |  | f15 | Match REGEXP in a case-insensitive manner. This is a GNU extension. | 10% |
| 15 | En GNU , le flag rend le motif insensible à la casse. | `ss64-bash-sed` | f15 | Match REGEXP in a case-insensitive manner. This is a GNU extension. | 50% |
| | |  | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 33% |
| 16 | Sur macOS, les flags et jouent ce rôle. | `ss64-mac-sed` | f18 | i or I Match the regular expression in a case-insensitive way. | 50% |
| | |  | f17 | sed [-Ealnru] command [-I extension] [-i extension] [file ...] | 25% |
| 17 | ### Changer de délimiteur avec Dans , le caractère sert de **délimiteur** (*delimiter*). | `posix-sed` | f12 | Any character other than <backslash> or <newline> can be used instead of a <slash> to delimit the BRE and the replacement. Within the BRE and the replacement, the BRE delimiter itself can be used as a literal character … | 60% |
| | |  | f13 | An <ampersand> ( '&' ) appearing in the replacement shall be replaced by the string matching the BRE. | 20% |
| 18 | Il sépare le motif à chercher, le texte de remplacement et les flags. | `posix-sed` | f13 | An <ampersand> ( '&' ) appearing in the replacement shall be replaced by the string matching the BRE. | 50% |
| | |  | f12 | Any character other than <backslash> or <newline> can be used instead of a <slash> to delimit the BRE and the replacement. Within the BRE and the replacement, the BRE delimiter itself can be used as a literal character … | 17% |
| 19 | La norme autorise presque n'importe quel caractère juste après comme délimiteur. | `posix-sed` | f12 | Any character other than <backslash> or <newline> can be used instead of a <slash> to delimit the BRE and the replacement. Within the BRE and the replacement, the BRE delimiter itself can be used as a literal character … | 30% |
| | |  | f13 | An <ampersand> ( '&' ) appearing in the replacement shall be replaced by the string matching the BRE. | 10% |
| 20 | Seuls le backslash et le retour à la ligne sont interdits. | `posix-sed` | f12 | Any character other than <backslash> or <newline> can be used instead of a <slash> to delimit the BRE and the replacement. Within the BRE and the replacement, the BRE delimiter itself can be used as a literal character … | 60% |
| | |  | f13 | An <ampersand> ( '&' ) appearing in the replacement shall be replaced by the string matching the BRE. | 0% |
| 21 | Le caractère (barre verticale) ou est très lisible pour les URL : Autre astuce utile : le caractère dans le remplacement représente tout le texte trouvé. | `posix-sed` | f12 | Any character other than <backslash> or <newline> can be used instead of a <slash> to delimit the BRE and the replacement. Within the BRE and the replacement, the BRE delimiter itself can be used as a literal character … | 21% |
| | |  | f13 | An <ampersand> ( '&' ) appearing in the replacement shall be replaced by the string matching the BRE. | 21% |
| 22 | ### Cibler des lignes, supprimer ( ) et extraire ( ) Par défaut, une commande s'applique à toutes les lignes du flux. | `man-sed` | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 44% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 11% |
| 23 | Tu peux la restreindre en plaçant une **adresse** juste avant la commande : - **Un numéro de ligne** : applique la commande (*delete*) à la ligne 4 uniquement. | `man-sed` | f6 | Delete pattern space. Start next cycle. | 25% |
| | |  | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 17% |
| 24 | La commande vide le **pattern space** et passe à la ligne suivante. | `man-sed` | f6 | Delete pattern space. Start next cycle. | 86% |
| | |  | f7 | Print the current pattern space. | 43% |
| 25 | - **Un motif entre slashs** : supprime toutes les lignes qui contiennent . | `man-sed` | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 43% |
| | |  | f3 | suppress automatic printing of pattern space | 14% |
| 26 | - **Une plage de lignes** : désigne toutes les lignes de la 1 à la 5 incluse. | `man-sed` | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 60% |
| | |  | f9 | the syntax is addr1,addr2 (i.e., the addresses are separated by a comma) | 20% |
| 27 | L'adresse désigne la dernière ligne du flux. | `man-sed` | f11 | Match the last line. | 80% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 20% |
| 28 | Pour extraire seulement une plage de lignes, combine l'option et la commande (*print*). | `man-sed` | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 38% |
| | |  | f7 | Print the current pattern space. | 25% |
| 29 | Pour extraire seulement une plage de lignes, combine l'option et la commande (*print*). | `ss64-bash-sed` | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 12% |
| | |  | f16 | By default, SED will print out the pattern space at then end of each cycle through the script. These options disable this automatic printing, and SED will only produce output when explicitly told to via the 'p' command. | 12% |
| 30 | L'option coupe l'affichage automatique de fin de cycle. | `man-sed` | f3 | suppress automatic printing of pattern space | 83% |
| | |  | f4 | edit files in place (makes backup if SUFFIX supplied) | 17% |
| 31 | La commande affiche explicitement le **pattern space**. | `man-sed` | f7 | Print the current pattern space. | 80% |
| | |  | f6 | Delete pattern space. Start next cycle. | 60% |
| 32 | Ainsi, n'affiche que les lignes 1 à 5. | `ss64-bash-sed` | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 0% |
| | |  | f15 | Match REGEXP in a case-insensitive manner. This is a GNU extension. | 0% |
| 33 | Tu peux aussi enchaîner plusieurs instructions en une seule passe avec l'option (*expression*). | `man-sed` | f2 | sed works by making only one pass over the input(s), and is consequently more efficient. | 22% |
| | |  | f3 | suppress automatic printing of pattern space | 11% |
| 34 | Sans fichier en argument, lit . | `man-sed` | f5 | All remaining arguments are names of input files; if no input files are specified, then the standard input is read. | 67% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 33% |
| 35 | Pour enregistrer les modifications directement dans le fichier d'origine, utilise plutôt l'option (*in-place*). | `man-sed` | f4 | edit files in place (makes backup if SUFFIX supplied) | 22% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 11% |
| 36 | En GNU , modifie le fichier et crée une copie juste à côté. | `man-sed` | f4 | edit files in place (makes backup if SUFFIX supplied) | 29% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 14% |
| 37 | Sur macOS ( ), exige toujours un argument d'extension. | `ss64-mac-sed` | f17 | sed [-Ealnru] command [-I extension] [-i extension] [file ...] | 60% |
| | |  | f18 | i or I Match the regular expression in a case-insensitive way. | 20% |
| 38 | Écris sans sauvegarde, ou pour garder une copie. | `ss64-mac-sed` | f17 | sed [-Ealnru] command [-I extension] [-i extension] [file ...] | 25% |
| | |  | f18 | i or I Match the regular expression in a case-insensitive way. | 0% |
| 39 | **Cause :** En GNU , le suffixe après est optionnel. | `man-sed` | f4 | edit files in place (makes backup if SUFFIX supplied) | 20% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 0% |
| 40 | Sur macOS, la version BSD exige toujours une extension après . | `ss64-mac-sed` | f17 | sed [-Ealnru] command [-I extension] [-i extension] [file ...] | 57% |
| | |  | f18 | i or I Match the regular expression in a case-insensitive way. | 14% |
| 41 | #### À retenir - est un **stream editor** qui lit un fichier ou ligne par ligne dans un **pattern space**. | `man-sed` | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 38% |
| | |  | f6 | Delete pattern space. Start next cycle. | 38% |
| 42 | - (ou sur macOS) remplace toutes les occurrences sur chaque ligne sans tenir compte de la casse. | `ss64-bash-sed` | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 33% |
| | |  | f15 | Match REGEXP in a case-insensitive manner. This is a GNU extension. | 33% |
| 43 | - (ou sur macOS) remplace toutes les occurrences sur chaque ligne sans tenir compte de la casse. | `ss64-mac-sed` | f18 | i or I Match the regular expression in a case-insensitive way. | 22% |
| | |  | f17 | sed [-Ealnru] command [-I extension] [-i extension] [file ...] | 11% |
| 44 | - Quand le texte contient des slashs , utilise un autre **délimiteur** juste après , comme . | `posix-sed` | f12 | Any character other than <backslash> or <newline> can be used instead of a <slash> to delimit the BRE and the replacement. Within the BRE and the replacement, the BRE delimiter itself can be used as a literal character … | 30% |
| | |  | f13 | An <ampersand> ( '&' ) appearing in the replacement shall be replaced by the string matching the BRE. | 10% |
| 45 | - Place une adresse avant une commande : ou supprime des lignes, et affiche les lignes 1 à 5. | `man-sed` | f8 | Sed commands can be given with no addresses, in which case the command will be executed for all input lines; with one address, in which case the command will only be executed for input lines which match that address; or… | 43% |
| | |  | f6 | Delete pattern space. Start next cycle. | 29% |
| 46 | - Place une adresse avant une commande : ou supprime des lignes, et affiche les lignes 1 à 5. | `ss64-bash-sed` | f16 | By default, SED will print out the pattern space at then end of each cycle through the script. These options disable this automatic printing, and SED will only produce output when explicitly told to via the 'p' command. | 14% |
| | |  | f14 | Apply the replacement to *all* matches to the REGEXP, not just the first. | 0% |
| 47 | - Teste toujours sans d'abord ; en GNU , sauvegarde, et sur macOS exige une extension ( ou ). | `man-sed` | f4 | edit files in place (makes backup if SUFFIX supplied) | 12% |
| | |  | f1 | Sed is a stream editor. A stream editor is used to perform basic text transformations on an input stream (a file or input from a pipeline). | 0% |
| 48 | - Teste toujours sans d'abord ; en GNU , sauvegarde, et sur macOS exige une extension ( ou ). | `ss64-mac-sed` | f17 | sed [-Ealnru] command [-I extension] [-i extension] [file ...] | 62% |
| | |  | f18 | i or I Match the regular expression in a case-insensitive way. | 12% |

## Termes en gras absents du glossaire

- stream editor
- pattern space
- adresse
- première
- délimiteur
- Un numéro de ligne
- Un motif entre slashs
- Une plage de lignes
- toujours

## Sorties de commande sans date de relevé

- aucune
