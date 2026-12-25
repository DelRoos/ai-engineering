# Tableau des faits — path

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Lorsqu'un programme démarre, le système lui remet un tableau de paires appelé environnement. | `bash-env` | f1 | When a program is invoked it is given an array of strings called the environment. This is a list of name-value pairs, of the form name=value. | 60% |
| | |  | f2 | Executed commands inherit the environment. The export, ‘declare -x’, and unset commands modify the environment by adding and deleting parameters and functions. | 0% |
| 2 | Les commandes lancées par Bash héritent de cet environnement. | `bash-env` | f2 | Executed commands inherit the environment. The export, ‘declare -x’, and unset commands modify the environment by adding and deleting parameters and functions. | 33% |
| | |  | f1 | When a program is invoked it is given an array of strings called the environment. This is a list of name-value pairs, of the form name=value. | 17% |
| 3 | La commande interne marque une variable shell pour l'ajouter à cet environnement partagé. | `bash-builtins-bourne` | f7 | The -n option means to unexport each name: no longer mark it for export. | 22% |
| | |  | f5 | Mark each name to be passed to subsequently executed commands in the environment. | 11% |
| 4 | Tu peux aussi tout faire en une ligne avec . | `bash-builtins-bourne` | f5 | Mark each name to be passed to subsequently executed commands in the environment. | 0% |
| | |  | f6 | export allows the value of a variable to be set at the same time it is exported or unexported by following the variable name with =value. | 0% |
| 5 | Si tu modifies une variable déjà exportée, la nouvelle valeur remplace l'ancienne dans l'environnement. | `bash-env` | f3 | If the value of a parameter in the environment is modified, the new value automatically becomes part of the environment, replacing the old. | 78% |
| | |  | f4 | If any parameter assignment statements, as described in Shell Parameters, appear before a simple command, the variable assignments are part of that command’s environment for as long as it executes. These assignment stat… | 22% |
| 6 | À l'inverse, la retire de l'environnement tout en la gardant dans le shell. | `bash-builtins-bourne` | f7 | The -n option means to unexport each name: no longer mark it for export. | 33% |
| | |  | f5 | Mark each name to be passed to subsequently executed commands in the environment. | 17% |
| 7 | La variable entre alors dans l'environnement uniquement pendant l'exécution de . | `bash-env` | f4 | If any parameter assignment statements, as described in Shell Parameters, appear before a simple command, the variable assignments are part of that command’s environment for as long as it executes. These assignment stat… | 43% |
| | |  | f3 | If the value of a parameter in the environment is modified, the new value automatically becomes part of the environment, replacing the old. | 29% |
| 8 | Sans argument, affiche tout l'environnement courant. | `man-env` | f19 | If no COMMAND, print the resulting environment. | 80% |
| | |  | f18 | Set each NAME to VALUE in the environment and run COMMAND. | 0% |
| 9 | Elle lance aussi un programme avec une variable temporaire via . | `man-env` | f18 | Set each NAME to VALUE in the environment and run COMMAND. | 0% |
| | |  | f19 | If no COMMAND, print the resulting environment. | 0% |
| 10 | De son côté, sans argument affiche toutes les variables d'environnement. | `coreutils-printenv` | f20 | If no variables are specified, printenv prints the value of every environment variable. Otherwise, it prints the value of each variable that is set, and nothing for those that are not set. | 83% |
| | |  | f21 | 0 if all variables specified were found 1 if at least one specified variable was not found | 33% |
| 11 | Si tu passes un nom comme , elle affiche sa valeur si elle existe. | `coreutils-printenv` | f20 | If no variables are specified, printenv prints the value of every environment variable. Otherwise, it prints the value of each variable that is set, and nothing for those that are not set. | 67% |
| | |  | f21 | 0 if all variables specified were found 1 if at least one specified variable was not found | 0% |
| 12 | Elle renvoie le **code de sortie** si la variable existe, et sinon. | `coreutils-printenv` | f21 | 0 if all variables specified were found 1 if at least one specified variable was not found | 67% |
| | |  | f20 | If no variables are specified, printenv prints the value of every environment variable. Otherwise, it prints the value of each variable that is set, and nothing for those that are not set. | 33% |
| 13 | La variable contient une liste de dossiers séparés par deux-points ( ). | `bash-vars` | f8 | A colon-separated list of directories in which the shell looks for commands. | 71% |
| | |  | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 29% |
| 14 | Une valeur courante est . | `bash-vars` | f8 | A colon-separated list of directories in which the shell looks for commands. | 0% |
| | |  | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 0% |
| 15 | Quand tu tapes une commande sans slash ( ), comme ou , Bash suit un ordre précis : 1. | `bash-search` | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 33% |
| | |  | f12 | Bash uses a hash table to remember the full pathnames of executable files to avoid multiple PATH searches (see the description of hash in Bourne Shell Builtins). | 11% |
| 16 | Il vérifie d'abord s'il existe une fonction shell de ce nom. | `bash-search` | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 43% |
| | |  | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 29% |
| 17 | Sinon, il regarde dans la liste des **builtins** (commandes internes à Bash, comme ou ). | `bash-search` | f12 | Bash uses a hash table to remember the full pathnames of executable files to avoid multiple PATH searches (see the description of hash in Bourne Shell Builtins). | 25% |
| | |  | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 25% |
| 18 | Sinon, il parcourt les dossiers de , de gauche à droite, pour trouver un fichier exécutable. | `bash-search` | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 50% |
| | |  | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 12% |
| 19 | Dès que Bash trouve un exécutable dans un dossier de , il s'arrête et le lance. | `bash-search` | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 43% |
| | |  | f12 | Bash uses a hash table to remember the full pathnames of executable files to avoid multiple PATH searches (see the description of hash in Bourne Shell Builtins). | 14% |
| 20 | Pour éviter de relire le disque à chaque appel, Bash garde le chemin complet en mémoire. | `bash-search` | f12 | Bash uses a hash table to remember the full pathnames of executable files to avoid multiple PATH searches (see the description of hash in Bourne Shell Builtins). | 70% |
| | |  | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 20% |
| 21 | Il exécute directement le fichier indiqué. | `bash-search` | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 25% |
| | |  | f12 | Bash uses a hash table to remember the full pathnames of executable files to avoid multiple PATH searches (see the description of hash in Bourne Shell Builtins). | 0% |
| 22 | La commande cherche dans l'exécutable correspondant au nom donné et affiche son chemin. | `man-which` | f22 | It does this by searching the PATH for executable files matching the names of the arguments. | 38% |
| | |  | f23 | print all matching pathnames of each argument | 12% |
| 23 | Avec , affiche tous les exécutables trouvés dans , pas seulement le premier. | `man-which` | f23 | print all matching pathnames of each argument | 83% |
| | |  | f22 | It does this by searching the PATH for executable files matching the names of the arguments. | 33% |
| 24 | Il affiche en un mot le chemin de l'exécutable ou le nom du builtin utilisé. | `bash-builtins` | f15 | The -v option displays a single word indicating the command or file name used to invoke command; the -V option produces a more verbose description. | 57% |
| | |  | f16 | In this case, the return status is zero if command is found, and non-zero if not. | 0% |
| 25 | Pour une phrase détaillée, précise s'il s'agit d'un builtin ou d'un fichier. | `bash-builtins` | f15 | The -v option displays a single word indicating the command or file name used to invoke command; the -V option produces a more verbose description. | 12% |
| | |  | f16 | In this case, the return status is zero if command is found, and non-zero if not. | 0% |
| 26 | Avec comme avec , renvoie si la commande existe, et une valeur non nulle sinon. | `bash-builtins` | f16 | In this case, the return status is zero if command is found, and non-zero if not. | 75% |
| | |  | f15 | The -v option displays a single word indicating the command or file name used to invoke command; the -V option produces a more verbose description. | 12% |
| 27 | La recherche échoue alors. | `bash-search` | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 67% |
| | |  | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 0% |
| 28 | Bash cherche ensuite une fonction spéciale nommée . | `bash-search` | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 50% |
| | |  | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 33% |
| 29 | Si cette fonction manque, Bash affiche et renvoie le code de sortie . | `bash-search` | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 86% |
| | |  | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 29% |
| 30 | La variable contient ton **dossier personnel** (par exemple ). | `bash-vars` | f10 | The current user’s home directory; the default for the cd builtin command. | 60% |
| | |  | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 20% |
| 31 | Les deux-points séparent le nouveau dossier de l'ancienne liste . | `bash-vars` | f8 | A colon-separated list of directories in which the shell looks for commands. | 43% |
| | |  | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 43% |
| 32 | Quand tu ouvres un terminal sous Ubuntu, Bash lit et exécute s'il existe. | `bash-startup` | f17 | When Bash runs as an interactive shell that is not a login shell, it reads and executes commands from ~/.bashrc, if that file exists. | 90% |
| 33 | Pour garder l'ajout, écris à la fin de . | `bash-startup` | f17 | When Bash runs as an interactive shell that is not a login shell, it reads and executes commands from ~/.bashrc, if that file exists. | 0% |
| 34 | Dans Bash, un élément vide dans désigne le dossier courant. | `bash-vars` | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 67% |
| | |  | f10 | The current user’s home directory; the default for the cd builtin command. | 33% |
| 35 | Bash ne trouve plus les outils de base dans ou . | `bash-vars` | f8 | A colon-separated list of directories in which the shell looks for commands. | 0% |
| | |  | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 0% |
| 36 | **Cause :** modifie uniquement la session Bash ouverte et ses programmes enfants. | `bash-env` | f1 | When a program is invoked it is given an array of strings called the environment. This is a list of name-value pairs, of the form name=value. | 0% |
| | |  | f2 | Executed commands inherit the environment. The export, ‘declare -x’, and unset commands modify the environment by adding and deleting parameters and functions. | 0% |
| 37 | Un nouveau terminal démarre avec un environnement neuf lu depuis ses fichiers de démarrage. | `bash-startup` | f17 | When Bash runs as an interactive shell that is not a login shell, it reads and executes commands from ~/.bashrc, if that file exists. | 25% |
| 38 | **Correction :** Ajoute la ligne à la fin de , puis recharge-le : Koffi ouvre son terminal et tape sans . | `bash-startup` | f17 | When Bash runs as an interactive shell that is not a login shell, it reads and executes commands from ~/.bashrc, if that file exists. | 10% |
| 39 | La ligne exacte à mettre dans pour garder les dossiers existants est : #### À retenir - Une variable shell ( ) reste locale ; la place dans l'environnement transmis aux programmes lancés. | `bash-env` | f4 | If any parameter assignment statements, as described in Shell Parameters, appear before a simple command, the variable assignments are part of that command’s environment for as long as it executes. These assignment stat… | 19% |
| | |  | f2 | Executed commands inherit the environment. The export, ‘declare -x’, and unset commands modify the environment by adding and deleting parameters and functions. | 12% |
| 40 | La ligne exacte à mettre dans pour garder les dossiers existants est : #### À retenir - Une variable shell ( ) reste locale ; la place dans l'environnement transmis aux programmes lancés. | `bash-builtins-bourne` | f5 | Mark each name to be passed to subsequently executed commands in the environment. | 12% |
| | |  | f7 | The -n option means to unexport each name: no longer mark it for export. | 12% |
| 41 | - et affichent les variables d'environnement exportées. | `man-env` | f18 | Set each NAME to VALUE in the environment and run COMMAND. | 0% |
| | |  | f19 | If no COMMAND, print the resulting environment. | 0% |
| 42 | - et affichent les variables d'environnement exportées. | `coreutils-printenv` | f20 | If no variables are specified, printenv prints the value of every environment variable. Otherwise, it prints the value of each variable that is set, and nothing for those that are not set. | 50% |
| | |  | f21 | 0 if all variables specified were found 1 if at least one specified variable was not found | 25% |
| 43 | - liste des dossiers séparés par , lus de gauche à droite après les fonctions et les builtins. | `bash-vars` | f8 | A colon-separated list of directories in which the shell looks for commands. | 33% |
| | |  | f9 | A zero-length (null) directory name in the value of PATH indicates the current directory. A null directory name may appear as two adjacent colons, or as an initial or trailing colon. | 0% |
| 44 | - liste des dossiers séparés par , lus de gauche à droite après les fonctions et les builtins. | `bash-search` | f12 | Bash uses a hash table to remember the full pathnames of executable files to avoid multiple PATH searches (see the description of hash in Bourne Shell Builtins). | 11% |
| | |  | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 0% |
| 45 | - et localisent une commande ; si elle manque, Bash renvoie et le code . | `man-which` | f22 | It does this by searching the PATH for executable files matching the names of the arguments. | 0% |
| | |  | f23 | print all matching pathnames of each argument | 0% |
| 46 | - et localisent une commande ; si elle manque, Bash renvoie et le code . | `bash-builtins` | f16 | In this case, the return status is zero if command is found, and non-zero if not. | 33% |
| | |  | f15 | The -v option displays a single word indicating the command or file name used to invoke command; the -V option produces a more verbose description. | 17% |
| 47 | - et localisent une commande ; si elle manque, Bash renvoie et le code . | `bash-search` | f13 | If the search is unsuccessful, the shell searches for a defined shell function named command_not_found_handle. | 50% |
| | |  | f11 | If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of $PATH for a directory containing an executable file by that name. | 33% |
| 48 | - Ajoute un dossier dans avec , sans oublier . | `bash-startup` | f17 | When Bash runs as an interactive shell that is not a login shell, it reads and executes commands from ~/.bashrc, if that file exists. | 0% |

## Termes en gras absents du glossaire

- variable shell
- variable d'environnement
- builtins

## Sorties de commande sans date de relevé

- aucune
