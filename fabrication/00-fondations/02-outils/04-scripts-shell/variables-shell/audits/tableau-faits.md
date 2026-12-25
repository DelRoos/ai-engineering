# Tableau des faits — variables-shell

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Affecter une variable sans espace Une **variable shell** (*shell variable*) associe un nom à une valeur gardée en mémoire. | `bash-params` | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 44% |
| | |  | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 44% |
| 2 | Pour lui donner une valeur, écris le nom, le signe , puis la valeur. | `bash-params` | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 29% |
| | |  | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 29% |
| 3 | Attention à la règle d'or en bash : ne mets aucun espace autour du signe . | `bash-params` | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 22% |
| | |  | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 0% |
| 4 | Sans espace autour de , bash reconnaît aussitôt une affectation. | `bash-params` | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 33% |
| | |  | f3 | Word splitting and filename expansion are not performed. | 17% |
| 5 | Si tu laisses la droite du signe vide ( ), la variable reçoit une chaîne vide. | `bash-params` | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 14% |
| | |  | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 14% |
| 6 | Lors d'une affectation, bash ne découpe pas la valeur sur les espaces et ne développe pas les jokers. | `bash-params` | f3 | Word splitting and filename expansion are not performed. | 44% |
| | |  | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 11% |
| 7 | ### Lire une variable et éviter le découpage sur espaces Pour lire la valeur enregistrée dans , place le caractère devant son nom. | `bash-param-exp` | f5 | The parameter name or symbol to be expanded may be enclosed in braces, which are optional but serve to protect the variable to be expanded from characters immediately following it which could be interpreted as part of t… | 18% |
| | |  | f4 | The ‘$’ character introduces parameter expansion, command substitution, or arithmetic expansion. | 0% |
| 8 | Le shell remplace alors par son contenu avant d'exécuter la commande. | `bash-param-exp` | f4 | The ‘$’ character introduces parameter expansion, command substitution, or arithmetic expansion. | 14% |
| | |  | f5 | The parameter name or symbol to be expanded may be enclosed in braces, which are optional but serve to protect the variable to be expanded from characters immediately following it which could be interpreted as part of t… | 0% |
| 9 | Ce remplacement s'appelle une expansion de paramètre. | `bash-param-exp` | f4 | The ‘$’ character introduces parameter expansion, command substitution, or arithmetic expansion. | 50% |
| | |  | f5 | The parameter name or symbol to be expanded may be enclosed in braces, which are optional but serve to protect the variable to be expanded from characters immediately following it which could be interpreted as part of t… | 0% |
| 10 | Entoure alors le nom d'accolades : . | `bash-param-exp` | f5 | The parameter name or symbol to be expanded may be enclosed in braces, which are optional but serve to protect the variable to be expanded from characters immediately following it which could be interpreted as part of t… | 25% |
| | |  | f4 | The ‘$’ character introduces parameter expansion, command substitution, or arithmetic expansion. | 0% |
| 11 | Les accolades restent optionnelles, mais elles isolent proprement le nom de la variable des caractères qui suivent. | `bash-param-exp` | f5 | The parameter name or symbol to be expanded may be enclosed in braces, which are optional but serve to protect the variable to be expanded from characters immediately following it which could be interpreted as part of t… | 70% |
| | |  | f4 | The ‘$’ character introduces parameter expansion, command substitution, or arithmetic expansion. | 0% |
| 12 | Si tu écris sans guillemets, bash applique le **word splitting** (en français : découpage en mots). | `bash-word-splitting` | f6 | The shell scans the results of parameter expansion, command substitution, and arithmetic expansion that did not occur within double quotes for word splitting. | 44% |
| | |  | f7 | If IFS is unset, word splitting behaves as if its value were <space><tab><newline>, and treats these characters as IFS whitespace. | 44% |
| 13 | Il parcourt le résultat de l'expansion et le coupe à chaque caractère séparateur défini dans . | `bash-word-splitting` | f6 | The shell scans the results of parameter expansion, command substitution, and arithmetic expansion that did not occur within double quotes for word splitting. | 12% |
| | |  | f7 | If IFS is unset, word splitting behaves as if its value were <space><tab><newline>, and treats these characters as IFS whitespace. | 12% |
| 14 | Par défaut, contient l'espace, la tabulation et le saut de ligne. | `bash-word-splitting` | f7 | If IFS is unset, word splitting behaves as if its value were <space><tab><newline>, and treats these characters as IFS whitespace. | 83% |
| | |  | f6 | The shell scans the results of parameter expansion, command substitution, and arithmetic expansion that did not occur within double quotes for word splitting. | 67% |
| 15 | Pour bloquer ce découpage, entoure toujours tes variables de guillemets doubles : . | `bash-double-quotes` | f10 | The characters ‘$’ and ‘`’ retain their special meaning within double quotes (see Shell Expansions). | 57% |
| | |  | f9 | Enclosing characters in double quotes (‘"’) preserves the literal value of all characters within the quotes, with the exception of ‘$’, ‘`’, ‘\’, and, when history expansion is enabled, ‘!’. | 29% |
| 16 | - Les guillemets simples ( ) figent tout le texte à l'intérieur. | `bash-single-quotes` | f8 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. A single quote may not occur between single quotes, even when preceded by a backslash. | 50% |
| 17 | Chaque caractère garde sa valeur littérale, même . | `bash-single-quotes` | f8 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. A single quote may not occur between single quotes, even when preceded by a backslash. | 67% |
| 18 | Tu ne peux même pas mettre un autre guillemet simple à l'intérieur, même précédé d'un . | `bash-single-quotes` | f8 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. A single quote may not occur between single quotes, even when preceded by a backslash. | 33% |
| 19 | - Les guillemets doubles ( ) protègent les espaces et la plupart des caractères spéciaux, mais laissent actif. | `bash-double-quotes` | f9 | Enclosing characters in double quotes (‘"’) preserves the literal value of all characters within the quotes, with the exception of ‘$’, ‘`’, ‘\’, and, when history expansion is enabled, ‘!’. | 30% |
| | |  | f10 | The characters ‘$’ and ‘`’ retain their special meaning within double quotes (see Shell Expansions). | 30% |
| 20 | Bash remplace donc par sa valeur, tout en gardant le texte entier en un seul bloc. | `bash-double-quotes` | f9 | Enclosing characters in double quotes (‘"’) preserves the literal value of all characters within the quotes, with the exception of ‘$’, ‘`’, ‘\’, and, when history expansion is enabled, ‘!’. | 10% |
| | |  | f10 | The characters ‘$’ and ‘`’ retain their special meaning within double quotes (see Shell Expansions). | 10% |
| 21 | Elle remplace par sa sortie standard (**stdout**), en retirant les sauts de ligne à la fin. | `bash-cmd-sub` | f11 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 62% |
| | |  | f12 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 0% |
| 22 | Tu peux ensuite ranger ce texte dans une variable : Là encore, entoure de guillemets doubles si tu l'utilises directement dans un argument de commande. | `bash-cmd-sub` | f12 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 23% |
| | |  | f11 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 8% |
| 23 | Bash ne découpera alors pas la sortie sur les espaces. | `bash-cmd-sub` | f11 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 40% |
| | |  | f12 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 20% |
| 24 | Tu croiseras parfois d'anciens scripts avec des accents graves ( ), mais la forme est la syntaxe standard moderne. | `bash-cmd-sub` | f11 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 9% |
| | |  | f12 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 0% |
| 25 | Bash range automatiquement ces valeurs dans des **paramètres positionnels** (*positional parameters*), numérotés à partir de 1. | `bash-pos-params` | f13 | A positional parameter is a parameter denoted by one or more digits, other than the single digit 0. Positional parameters are assigned from the shell’s arguments when it is invoked, and may be reassigned using the set b… | 60% |
| | |  | f14 | When a positional parameter consisting of more than a single digit is expanded, it must be enclosed in braces. | 20% |
| 26 | - contient le nom du script tel qu'il a été lancé. | `bash-special-params` | f15 | ($0) Expands to the name of the shell or shell script. | 29% |
| | |  | f16 | ($#) Expands to the number of positional parameters in decimal. | 0% |
| 27 | - à contiennent les neuf premiers arguments. | `bash-pos-params` | f13 | A positional parameter is a parameter denoted by one or more digits, other than the single digit 0. Positional parameters are assigned from the shell’s arguments when it is invoked, and may be reassigned using the set b… | 25% |
| | |  | f14 | When a positional parameter consisting of more than a single digit is expanded, it must be enclosed in braces. | 0% |
| 28 | À partir du dixième argument, les accolades deviennent obligatoires : . | `bash-pos-params` | f13 | A positional parameter is a parameter denoted by one or more digits, other than the single digit 0. Positional parameters are assigned from the shell’s arguments when it is invoked, and may be reassigned using the set b… | 17% |
| | |  | f14 | When a positional parameter consisting of more than a single digit is expanded, it must be enclosed in braces. | 17% |
| 29 | - donne le nombre total d'arguments reçus par le script. | `bash-special-params` | f15 | ($0) Expands to the name of the shell or shell script. | 17% |
| | |  | f16 | ($#) Expands to the number of positional parameters in decimal. | 17% |
| 30 | - développe tous les arguments reçus un par un, chacun protégé par des guillemets doubles ( ). | `bash-special-params` | f17 | When the expansion occurs within double quotes, and word splitting is performed, each parameter expands to a separate word. That is, "$@" is equivalent to "$1" "$2" …. | 25% |
| | |  | f15 | ($0) Expands to the name of the shell or shell script. | 12% |
| 31 | L'écriture est précieuse pour garder les espaces intacts. | `bash-special-params` | f17 | When the expansion occurs within double quotes, and word splitting is performed, each parameter expands to a separate word. That is, "$@" is equivalent to "$1" "$2" …. | 20% |
| | |  | f15 | ($0) Expands to the name of the shell or shell script. | 0% |
| 32 | Si un argument vaut , ne le coupe pas en deux. | `bash-special-params` | f15 | ($0) Expands to the name of the shell or shell script. | 0% |
| | |  | f16 | ($#) Expands to the number of positional parameters in decimal. | 0% |
| 33 | S'il n'y a aucun argument, disparaît sans laisser d'argument vide. | `bash-special-params` | f15 | ($0) Expands to the name of the shell or shell script. | 0% |
| | |  | f16 | ($#) Expands to the number of positional parameters in decimal. | 0% |
| 34 | La commande interne ( ) lit une ligne depuis **stdin** (l'entrée standard). | `bash-builtins` | f18 | Read one line from the standard input, or from the file descriptor fd supplied as an argument to the -u option, split it into words as described above in Word Splitting, and assign the first word to the first name, the … | 75% |
| | |  | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 12% |
| 35 | Elle range ensuite cette ligne dans une variable. | `bash-builtins` | f18 | Read one line from the standard input, or from the file descriptor fd supplied as an argument to the -u option, split it into words as described above in Word Splitting, and assign the first word to the first name, the … | 25% |
| | |  | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 25% |
| 36 | L'option affiche le message d'invite sans retour à la ligne, uniquement si l'entrée vient d'un terminal. | `bash-builtins` | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 64% |
| | |  | f18 | Read one line from the standard input, or from the file descriptor fd supplied as an argument to the -u option, split it into words as described above in Word Splitting, and assign the first word to the first name, the … | 9% |
| 37 | L'option empêche (le **caractère d'échappement**, *escape character*) d'interpréter le caractère suivant. | `bash-builtins` | f20 | If this option is given, backslash does not act as an escape character. The backslash is considered to be part of the line. | 50% |
| | |  | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 12% |
| 38 | Si tu donnes plusieurs variables à , bash découpe la ligne selon . | `bash-builtins` | f18 | Read one line from the standard input, or from the file descriptor fd supplied as an argument to the -u option, split it into words as described above in Word Splitting, and assign the first word to the first name, the … | 57% |
| | |  | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 14% |
| 39 | Le reste de la ligne va dans la dernière variable. | `bash-builtins` | f18 | Read one line from the standard input, or from the file descriptor fd supplied as an argument to the -u option, split it into words as described above in Word Splitting, and assign the first word to the first name, the … | 25% |
| | |  | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 25% |
| 40 | **Cause :** Bash interprète tout mot suivi d'un espace comme le nom d'une commande à exécuter. | `bash-params` | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 15% |
| | |  | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 8% |
| 41 | **Cause :** Sans guillemets doubles, bash découpe le résultat de sur l'espace (*word splitting*) et passe deux arguments à . | `bash-word-splitting` | f6 | The shell scans the results of parameter expansion, command substitution, and arithmetic expansion that did not occur within double quotes for word splitting. | 50% |
| | |  | f7 | If IFS is unset, word splitting behaves as if its value were <space><tab><newline>, and treats these characters as IFS whitespace. | 25% |
| 42 | #### À retenir - Écris toujours sans aucun espace autour du signe . | `bash-params` | f2 | A variable is assigned to using a statement of the form name=[value] If value is not given, the variable is assigned the null string. | 29% |
| | |  | f1 | A variable is a parameter denoted by a name. A variable has a value and zero or more attributes. | 0% |
| 43 | - Entoure tes variables de guillemets doubles ( , , ) pour éviter le découpage sur espaces. | `bash-word-splitting` | f6 | The shell scans the results of parameter expansion, command substitution, and arithmetic expansion that did not occur within double quotes for word splitting. | 29% |
| | |  | f7 | If IFS is unset, word splitting behaves as if its value were <space><tab><newline>, and treats these characters as IFS whitespace. | 14% |
| 44 | - Entoure tes variables de guillemets doubles ( , , ) pour éviter le découpage sur espaces. | `bash-double-quotes` | f10 | The characters ‘$’ and ‘`’ retain their special meaning within double quotes (see Shell Expansions). | 71% |
| | |  | f9 | Enclosing characters in double quotes (‘"’) preserves the literal value of all characters within the quotes, with the exception of ‘$’, ‘`’, ‘\’, and, when history expansion is enabled, ‘!’. | 29% |
| 45 | - Les guillemets simples ( ) laissent tout texte littéral, tandis que autorise l'expansion de . | `bash-single-quotes` | f8 | Enclosing characters in single quotes (‘'’) preserves the literal value of each character within the quotes. A single quote may not occur between single quotes, even when preceded by a backslash. | 22% |
| 46 | - Les guillemets simples ( ) laissent tout texte littéral, tandis que autorise l'expansion de . | `bash-double-quotes` | f10 | The characters ‘$’ and ‘`’ retain their special meaning within double quotes (see Shell Expansions). | 33% |
| | |  | f9 | Enclosing characters in double quotes (‘"’) preserves the literal value of all characters within the quotes, with the exception of ‘$’, ‘`’, ‘\’, and, when history expansion is enabled, ‘!’. | 22% |
| 47 | - Utilise pour capturer la sortie standard d'une commande dans une variable. | `bash-cmd-sub` | f11 | Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. | 43% |
| | |  | f12 | If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results. | 14% |
| 48 | - Lis les arguments d'un script avec , , , ( donne le nom du script). | `bash-pos-params` | f13 | A positional parameter is a parameter denoted by one or more digits, other than the single digit 0. Positional parameters are assigned from the shell’s arguments when it is invoked, and may be reassigned using the set b… | 33% |
| | |  | f14 | When a positional parameter consisting of more than a single digit is expanded, it must be enclosed in braces. | 0% |
| 49 | - Lis les arguments d'un script avec , , , ( donne le nom du script). | `bash-special-params` | f15 | ($0) Expands to the name of the shell or shell script. | 33% |
| | |  | f17 | When the expansion occurs within double quotes, and word splitting is performed, each parameter expands to a separate word. That is, "$@" is equivalent to "$1" "$2" …. | 17% |
| 50 | - Lis une saisie clavier sur avec . | `bash-builtins` | f18 | Read one line from the standard input, or from the file descriptor fd supplied as an argument to the -u option, split it into words as described above in Word Splitting, and assign the first word to the first name, the … | 0% |
| | |  | f19 | Display prompt, without a trailing newline, before attempting to read any input, but only if input is coming from a terminal. | 0% |

## Termes en gras absents du glossaire

- word splitting
- substitution de commande
- paramètres positionnels
- caractère d'échappement

## Sorties de commande sans date de relevé

- aucune
