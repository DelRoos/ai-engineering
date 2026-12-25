# Tableau des faits — conditions-shell

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Chaque commande exécutée renvoie un **code de retour** (*exit status*), un nombre entier entre et . | `bash-exit-status` | f26 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 36% |
| | |  | f25 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 27% |
| 2 | Par convention, le code signifie que la commande a réussi (vrai). | `bash-exit-status` | f26 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 17% |
| | |  | f25 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 0% |
| 3 | Tout autre nombre, comme ou , signale un échec (faux). | `bash-exit-status` | f26 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 14% |
| | |  | f25 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 0% |
| 4 | La structure s'appuie directement sur ce code de retour. | `bash-cond-constructs` | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 20% |
| | |  | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 20% |
| 5 | Elle suit la syntaxe suivante : Bash exécute d'abord la commande placée après . | `bash-cond-constructs` | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 22% |
| | |  | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 11% |
| 6 | Si son code de retour est , le bloc s'exécute, puis bash saute directement après . | `bash-cond-constructs` | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 11% |
| | |  | f4 | If ‘else alternate-consequents’ is present, and the final command in the final if or elif clause has a non-zero exit status, then alternate-consequents is executed. | 11% |
| 7 | Sinon, bash teste chaque (contraction de *else if*) dans l'ordre, jusqu'à trouver un code . | `bash-cond-constructs` | f3 | If test-commands returns a non-zero status, each elif list is executed in turn, and if its exit status is zero, the corresponding more-consequents is executed and the command completes. | 20% |
| | |  | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 10% |
| 8 | Si tous les tests échouent, le bloc prend le relais. | `bash-cond-constructs` | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 0% |
| | |  | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 0% |
| 9 | Le mot-clé ( à l'envers) ferme toujours la structure. | `bash-cond-constructs` | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 17% |
| | |  | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 0% |
| 10 | Chaque point-virgule avant peut être remplacé par un saut de ligne. | `bash-loops` | f21 | Note that wherever a ‘;’ appears in the description of a command’s syntax, it may be replaced with one or more newlines. | 78% |
| | |  | f19 | Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. | 11% |
| 11 | La syntaxe est un autre nom de la commande interne . | `bash-builtins` | f10 | When using the [ form, the last argument to the command must be a ]. | 20% |
| | |  | f9 | Evaluate a conditional expression expr and return a status of 0 (true) or 1 (false). Each operator and operand must be a separate argument. | 0% |
| 12 | Comme est une commande, chaque élément qui suit doit être séparé par une espace. | `bash-builtins` | f9 | Evaluate a conditional expression expr and return a status of 0 (true) or 1 (false). Each operator and operand must be a separate argument. | 44% |
| | |  | f10 | When using the [ form, the last argument to the command must be a ]. | 33% |
| 13 | De plus, le dernier argument doit obligatoirement être . | `bash-builtins` | f10 | When using the [ form, the last argument to the command must be a ]. | 80% |
| | |  | f9 | Evaluate a conditional expression expr and return a status of 0 (true) or 1 (false). Each operator and operand must be a separate argument. | 60% |
| 14 | En bash, la construction est une version plus moderne et plus sûre. | `bash-cond-constructs` | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 0% |
| | |  | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 0% |
| 15 | Il ne déploie pas non plus les jokers de noms de fichiers. | `bash-cond-constructs` | f6 | The words between the [[ and ]] do not undergo word splitting and filename expansion. | 40% |
| | |  | f3 | If test-commands returns a non-zero status, each elif list is executed in turn, and if its exit status is zero, the corresponding more-consequents is executed and the command completes. | 20% |
| 16 | De plus, permet de combiner plusieurs tests avec (ET), (OU) et (négation). | `bash-cond-constructs` | f8 | Expressions may be combined using the following operators, listed in decreasing order of precedence: ( expression ) Returns the value of expression. This may be used to override the normal precedence of operators. ! exp… | 40% |
| | |  | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 0% |
| 17 | Les anciens opérateurs et sont ambigus et déconseillés. | `man-test` | f27 | NOTE: Binary -a and -o are inherently ambiguous. Use 'test EXPR1 && test EXPR2' or 'test EXPR1 \|\| test EXPR2' instead. | 50% |
| 18 | ### Tester des fichiers, des chaînes et des nombres Dans comme dans , bash fournit des opérateurs spécialisés selon le type de donnée vérifié. | `bash-cond-expr` | f24 | When used with [[, the ‘<’ and ‘>’ operators sort lexicographically using the current locale. The test command uses ASCII ordering. | 15% |
| | |  | f14 | True if the strings are equal. When used with the [[ command, this performs pattern matching as described above (see Conditional Constructs). ‘=’ should be used with the test command for POSIX conformance. | 8% |
| 19 | Pour vérifier les fichiers et dossiers, utilise ces tests unaires (qui ne prennent qu'un chemin) : - : vrai si l'élément existe, quel que soit son type. | `bash-cond-expr` | f11 | True if file exists and is a directory. | 13% |
| | |  | f12 | True if file exists. | 13% |
| 20 | - : vrai si l'élément existe et est un fichier régulier (pas un dossier). | `bash-cond-expr` | f13 | True if file exists and is a regular file. | 67% |
| | |  | f11 | True if file exists and is a directory. | 50% |
| 21 | - : vrai si l'élément existe et est un dossier. | `bash-cond-expr` | f11 | True if file exists and is a directory. | 75% |
| | |  | f12 | True if file exists. | 50% |
| 22 | - : vrai si le fichier existe et a une taille supérieure à zéro octet. | `bash-cond-expr` | f23 | True if file exists and has a size greater than zero. | 71% |
| | |  | f13 | True if file exists and is a regular file. | 43% |
| 23 | Pour les chaînes de caractères, utilise (ou dans ) pour l'égalité, et pour la différence. | `bash-cond-expr` | f14 | True if the strings are equal. When used with the [[ command, this performs pattern matching as described above (see Conditional Constructs). ‘=’ should be used with the test command for POSIX conformance. | 60% |
| | |  | f15 | True if the strings are not equal. | 20% |
| 24 | Le test est vrai si la chaîne est vide. | `bash-cond-expr` | f17 | True if the length of string is zero. -n string string True if the length of string is non-zero. | 75% |
| | |  | f11 | True if file exists and is a directory. | 25% |
| 25 | À l'inverse, est vrai si elle contient au moins un caractère. | `bash-cond-expr` | f11 | True if file exists and is a directory. | 20% |
| | |  | f12 | True if file exists. | 20% |
| 26 | Dans , un joker sans guillemets à droite de (comme ) teste un motif. | `bash-cond-constructs` | f7 | When the ‘==’ and ‘!=’ operators are used, the string to the right of the operator is considered a pattern and matched according to the rules described below in Pattern Matching, as if the extglob shell option were enab… | 67% |
| | |  | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 0% |
| 27 | Pour les nombres entiers, bash utilise des opérateurs en deux lettres précédés d'un tiret : - (*equal*) : égal à. | `bash-cond-expr` | f16 | OP is one of ‘-eq’, ‘-ne’, ‘-lt’, ‘-le’, ‘-gt’, or ‘-ge’. These arithmetic binary operators return true if arg1 is equal to, not equal to, less than, less than or equal to, greater than, or greater than or equal to arg2… | 42% |
| | |  | f14 | True if the strings are equal. When used with the [[ command, this performs pattern matching as described above (see Conditional Constructs). ‘=’ should be used with the test command for POSIX conformance. | 17% |
| 28 | Les opérateurs , et forcent une comparaison arithmétique sur des entiers. | `bash-cond-expr` | f16 | OP is one of ‘-eq’, ‘-ne’, ‘-lt’, ‘-le’, ‘-gt’, or ‘-ge’. These arithmetic binary operators return true if arg1 is equal to, not equal to, less than, less than or equal to, greater than, or greater than or equal to arg2… | 40% |
| | |  | f11 | True if file exists and is a directory. | 0% |
| 29 | Bash propose deux boucles principales : et . | `bash-loops` | f21 | Note that wherever a ‘;’ appears in the description of a command’s syntax, it may be replaced with one or more newlines. | 20% |
| | |  | f18 | for name [ [in words ...] ; ] do commands; done | 0% |
| 30 | La boucle parcourt une liste de mots déjà connue : Bash déploie d'abord la liste après (ici, tous les fichiers du dossier ). | `bash-loops` | f19 | Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. | 29% |
| | |  | f18 | for name [ [in words ...] ; ] do commands; done | 7% |
| 31 | Ensuite, il affecte chaque élément tour à tour à la variable et exécute les commandes entre et . | `bash-loops` | f19 | Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. | 33% |
| | |  | f20 | Execute consequent-commands as long as test-commands has an exit status of zero. | 11% |
| 32 | La boucle sert quand tu ne connais pas à l'avance le nombre de tours. | `bash-loops` | f18 | for name [ [in words ...] ; ] do commands; done | 14% |
| | |  | f22 | Use the break and continue builtins (see Bourne Shell Builtins) to control loop execution. | 14% |
| 33 | Elle répète le bloc tant que la commande de test renvoie un code de retour égal à . | `bash-loops` | f20 | Execute consequent-commands as long as test-commands has an exit status of zero. | 44% |
| | |  | f18 | for name [ [in words ...] ; ] do commands; done | 0% |
| 34 | Dans les deux boucles, permet de sortir immédiatement de la boucle, et passe directement au tour suivant. | `bash-loops` | f22 | Use the break and continue builtins (see Bourne Shell Builtins) to control loop execution. | 20% |
| | |  | f18 | for name [ [in words ...] ; ] do commands; done | 10% |
| 35 | Sortie relevée le 23 décembre 2026 : La commande lit une ligne depuis l'entrée redirigée par ( garde les antislashs tels quels). | `bash-builtins-extra` | f29 | The exit status is zero, unless end-of-file is encountered, read times out (in which case the status is greater than 128), a variable assignment error (such as assigning to a readonly variable) occurs, or an invalid fil… | 7% |
| | |  | f28 | If this option is given, backslash does not act as an escape character. | 0% |
| 36 | Tant qu'il reste une ligne à lire, renvoie le code et la boucle continue. | `bash-builtins-extra` | f29 | The exit status is zero, unless end-of-file is encountered, read times out (in which case the status is greater than 128), a variable assignment error (such as assigning to a readonly variable) occurs, or an invalid fil… | 11% |
| | |  | f28 | If this option is given, backslash does not act as an escape character. | 0% |
| 37 | À la fin du fichier, renvoie un code non nul et la boucle s'arrête proprement. | `bash-builtins-extra` | f29 | The exit status is zero, unless end-of-file is encountered, read times out (in which case the status is greater than 128), a variable assignment error (such as assigning to a readonly variable) occurs, or an invalid fil… | 33% |
| | |  | f28 | If this option is given, backslash does not act as an escape character. | 0% |
| 38 | **Cause :** est une commande qui attend comme dernier argument séparé. | `bash-builtins` | f10 | When using the [ form, the last argument to the command must be a ]. | 43% |
| | |  | f9 | Evaluate a conditional expression expr and return a status of 0 (true) or 1 (false). Each operator and operand must be a separate argument. | 29% |
| 39 | **Cause :** Les opérateurs , , et comparent des chaînes en ordre alphabétique, pas des nombres. | `bash-cond-expr` | f16 | OP is one of ‘-eq’, ‘-ne’, ‘-lt’, ‘-le’, ‘-gt’, or ‘-ge’. These arithmetic binary operators return true if arg1 is equal to, not equal to, less than, less than or equal to, greater than, or greater than or equal to arg2… | 29% |
| | |  | f24 | When used with [[, the ‘<’ and ‘>’ operators sort lexicographically using the current locale. The test command uses ASCII ordering. | 29% |
| 40 | **Correction :** Utilise toujours les opérateurs arithmétiques , , , , et pour comparer des entiers : Écris un bloc en bash qui teste une variable . | `bash-cond-expr` | f16 | OP is one of ‘-eq’, ‘-ne’, ‘-lt’, ‘-le’, ‘-gt’, or ‘-ge’. These arithmetic binary operators return true if arg1 is equal to, not equal to, less than, less than or equal to, greater than, or greater than or equal to arg2… | 17% |
| | |  | f11 | True if file exists and is a directory. | 0% |
| 41 | #### À retenir - En shell, et testent le **code de retour** d'une commande. | `bash-cond-constructs` | f2 | The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. | 14% |
| | |  | f7 | When the ‘==’ and ‘!=’ operators are used, the string to the right of the operator is considered a pattern and matched according to the rules described below in Pattern Matching, as if the extglob shell option were enab… | 14% |
| 42 | #### À retenir - En shell, et testent le **code de retour** d'une commande. | `bash-loops` | f22 | Use the break and continue builtins (see Bourne Shell Builtins) to control loop execution. | 29% |
| | |  | f19 | Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. | 14% |
| 43 | Le code signifie vrai, tout autre code signifie faux. | `bash-exit-status` | f26 | So while an exit status of zero indicates success, a non-zero exit status indicates failure. | 17% |
| | |  | f25 | Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. | 0% |
| 44 | - Préfère à en bash : il évite le découpage des espaces et accepte , et . | `bash-cond-constructs` | f6 | The words between the [[ and ]] do not undergo word splitting and filename expansion. | 17% |
| | |  | f1 | if test-commands; then consequent-commands; [elif more-test-commands; then more-consequents;] [else alternate-consequents;] fi | 0% |
| 45 | - Choisis l'opérateur adapté : , , , pour les fichiers. | `bash-cond-expr` | f11 | True if file exists and is a directory. | 0% |
| | |  | f12 | True if file exists. | 0% |
| 46 | Utilise , , , pour les chaînes, et , , , , , pour les entiers. | `bash-cond-expr` | f14 | True if the strings are equal. When used with the [[ command, this performs pattern matching as described above (see Conditional Constructs). ‘=’ should be used with the test command for POSIX conformance. | 33% |
| | |  | f15 | True if the strings are not equal. | 33% |
| 47 | - Utilise pour parcourir une liste connue, et tant qu'un test reste vrai. | `bash-loops` | f20 | Execute consequent-commands as long as test-commands has an exit status of zero. | 22% |
| | |  | f19 | Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. | 11% |

## Termes en gras absents du glossaire

- condition
- code de retour

## Sorties de commande sans date de relevé

- aucune
