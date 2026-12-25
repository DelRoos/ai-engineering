# Tableau des faits — pipes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | La commande y lit ses données. | `bash-redirections` | f8 | if the file descriptor number is omitted, and the first character of the redirection operator is ‘<’, the redirection refers to the standard input (file descriptor 0). | 0% |
| | |  | f9 | If the first character of the redirection operator is ‘>’, the redirection refers to the standard output (file descriptor 1). | 0% |
| 2 | Elle y écrit son résultat normal. | `bash-redirections` | f8 | if the file descriptor number is omitted, and the first character of the redirection operator is ‘<’, the redirection refers to the standard input (file descriptor 0). | 0% |
| | |  | f9 | If the first character of the redirection operator is ‘>’, the redirection refers to the standard output (file descriptor 1). | 0% |
| 3 | Il sert principalement aux messages d'erreur et diagnostics. | `bash-redirections` | f18 | directs both standard output (file descriptor 1) and standard error (file descriptor 2) to the file dirlist | 20% |
| | |  | f8 | if the file descriptor number is omitted, and the first character of the redirection operator is ‘<’, the redirection refers to the standard input (file descriptor 0). | 0% |
| 4 | Mais quand tu places la barre verticale entre deux commandes, tu crées un **pipe** (en français : tube). | `bash-pipelines` | f1 | A pipeline is a sequence of one or more commands separated by one of the control operators ‘\|’ or ‘\|&’. | 8% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 8% |
| 5 | Une suite de commandes reliées par forme un **pipeline**. | `bash-pipelines` | f1 | A pipeline is a sequence of one or more commands separated by one of the control operators ‘\|’ or ‘\|&’. | 60% |
| | |  | f5 | Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process | 40% |
| 6 | Avant d'appliquer d'éventuelles redirections de , le shell crée un tube entre les deux commandes. | `bash-pipelines` | f3 | This connection is performed before any redirections specified by command1. | 20% |
| | |  | f5 | Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process | 20% |
| 7 | La seconde commande lit ainsi ce que la première produit. | `bash-pipelines` | f3 | This connection is performed before any redirections specified by command1. | 33% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 17% |
| 8 | Le shell lance chaque commande du pipeline dans son propre sous-shell, donc dans un processus séparé. | `bash-pipelines` | f5 | Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process | 80% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 30% |
| 9 | Si le pipeline tourne au premier plan, le shell attend que toutes les commandes se terminent. | `bash-pipelines` | f7 | If a pipeline is not executed asynchronously (see Lists of Commands), the shell waits for all commands in the pipeline to complete. | 78% |
| | |  | f5 | Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process | 33% |
| 10 | Pourtant, leur destination est très différente : \| Opérateur \| Destination de \| Effet sur la suite \| Exemple \| \| --- \| --- \| --- \| --- \| \| \| Vers le d'une autre commande \| Enchaîne un traitement sans créer … | `bash-pipelines` | f1 | A pipeline is a sequence of one or more commands separated by one of the control operators ‘\|’ or ‘\|&’. | 6% |
| | |  | f4 | If ‘\|&’ is the pipeline operator, command1’s standard error, in addition to its standard output, is connected to command2’s standard input through the pipe; it is shorthand for 2>&1 \|. | 6% |
| 11 | Pourtant, leur destination est très différente : \| Opérateur \| Destination de \| Effet sur la suite \| Exemple \| \| --- \| --- \| --- \| --- \| \| \| Vers le d'une autre commande \| Enchaîne un traitement sans créer … | `bash-redirections` | f10 | Redirecting output opens the file whose name results from the expansion of word for writing on file descriptor n, or the standard output (file descriptor 1) if n is not specified. If the file does not exist it is create… | 11% |
| | |  | f11 | Redirecting output in this fashion opens the file whose name results from the expansion of word for appending on file descriptor n, or the standard output (file descriptor 1) if n is not specified. If the file does not … | 11% |
| 12 | Attention à l'ordre : la connexion du pipe se fait avant les redirections de . | `bash-pipelines` | f3 | This connection is performed before any redirections specified by command1. | 57% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 14% |
| 13 | Elle lit et copie le texte à la fois dans un fichier et sur . | `man-tee` | f12 | Copy standard input to each FILE, and also to standard output. | 40% |
| | |  | f13 | append to the given FILEs, do not overwrite | 0% |
| 14 | Avec l'option , elle ajoute les lignes à la fin sans rien effacer. | `man-tee` | f13 | append to the given FILEs, do not overwrite | 33% |
| | |  | f12 | Copy standard input to each FILE, and also to standard output. | 0% |
| 15 | Sans nom de fichier en mode non récursif, lit directement . | `man-grep` | f15 | If no FILE is given, recursive searches examine the working directory, and nonrecursive searches read standard input. | 71% |
| | |  | f14 | grep prints each line that matches a pattern. | 0% |
| 16 | Ensuite, n'affiche que les deux lignes qui contiennent le motif. | `man-grep` | f14 | grep prints each line that matches a pattern. | 17% |
| | |  | f15 | If no FILE is given, recursive searches examine the working directory, and nonrecursive searches read standard input. | 0% |
| 17 | Koffi utilise pour parcourir l'arborescence depuis le dossier courant . | `man-find` | f17 | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 14% |
| 18 | Contrairement à un éditeur, démarre sans charger toute l'entrée, ce qui le rend rapide sur les gros flux. | `man-less` | f16 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 40% |
| 19 | Il utilise ensuite pour sauvegarder la liste dans tout en l'affichant à l'écran. | `man-tee` | f12 | Copy standard input to each FILE, and also to standard output. | 0% |
| | |  | f13 | append to the given FILEs, do not overwrite | 0% |
| 20 | Le shell interprète comme une redirection de vers un fichier. | `bash-redirections` | f8 | if the file descriptor number is omitted, and the first character of the redirection operator is ‘<’, the redirection refers to the standard input (file descriptor 0). | 33% |
| | |  | f9 | If the first character of the redirection operator is ‘>’, the redirection refers to the standard output (file descriptor 1). | 33% |
| 21 | Il crée (ou écrase) un fichier appelé pour y écrire la sortie de . | `bash-redirections` | f9 | If the first character of the redirection operator is ‘>’, the redirection refers to the standard output (file descriptor 1). | 33% |
| | |  | f18 | directs both standard output (file descriptor 1) and standard error (file descriptor 2) to the file dirlist | 33% |
| 22 | **Cause :** L'opérateur ne relie que (flux 1) à (flux 0). | `bash-pipelines` | f1 | A pipeline is a sequence of one or more commands separated by one of the control operators ‘\|’ or ‘\|&’. | 25% |
| | |  | f4 | If ‘\|&’ is the pipeline operator, command1’s standard error, in addition to its standard output, is connected to command2’s standard input through the pipe; it is shorthand for 2>&1 \|. | 25% |
| 23 | De plus, le code de retour d'un pipeline est celui de sa dernière commande, sauf avec . | `bash-pipelines` | f6 | The exit status of a pipeline is the exit status of the last command in the pipeline, unless the pipefail option is enabled | 75% |
| | |  | f5 | Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process | 38% |
| 24 | C'est un raccourci pour : ### À toi de pratiquer Tu es dans le dossier . | `bash-pipelines` | f1 | A pipeline is a sequence of one or more commands separated by one of the control operators ‘\|’ or ‘\|&’. | 0% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 0% |
| 25 | liste tous les fichiers de l'arborescence sur . | `man-find` | f17 | GNU find searches the directory tree rooted at each given starting-point by evaluating the given expression from left to right | 25% |
| 26 | Le premier envoie cette liste vers de , qui filtre les chemins. | `man-grep` | f14 | grep prints each line that matches a pattern. | 0% |
| | |  | f15 | If no FILE is given, recursive searches examine the working directory, and nonrecursive searches read standard input. | 0% |
| 27 | Le second transmet ces lignes à pour les lire page par page. | `man-less` | f16 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 20% |
| 28 | extrait les lignes correspondantes. | `man-grep` | f14 | grep prints each line that matches a pattern. | 0% |
| | |  | f15 | If no FILE is given, recursive searches examine the working directory, and nonrecursive searches read standard input. | 0% |
| 29 | Ensuite, ajoute ces lignes à la fin de sans l'écraser, tout en les recopiant sur . | `man-tee` | f13 | append to the given FILEs, do not overwrite | 14% |
| | |  | f12 | Copy standard input to each FILE, and also to standard output. | 0% |
| 30 | Enfin, transmet ce même flux à pour l'affichage page par page. | `man-less` | f16 | Less does not have to read the entire input file before starting, so with large input files it starts up faster than text editors like vi(1). | 17% |
| 31 | #### À retenir - Le **pipe** connecte (flux 1) d'une commande à (flux 0) de la suivante, sans fichier intermédiaire. | `bash-pipelines` | f4 | If ‘\|&’ is the pipeline operator, command1’s standard error, in addition to its standard output, is connected to command2’s standard input through the pipe; it is shorthand for 2>&1 \|. | 44% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 33% |
| 32 | - Chaque commande du pipeline tourne dans son propre sous-shell et lit les données au fil de l'eau. | `bash-pipelines` | f5 | Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process | 55% |
| | |  | f2 | The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. | 27% |
| 33 | - écrit dans un fichier (et l'écrase), alors que envoie vers une autre commande. | `bash-redirections` | f8 | if the file descriptor number is omitted, and the first character of the redirection operator is ‘<’, the redirection refers to the standard input (file descriptor 0). | 12% |
| | |  | f9 | If the first character of the redirection operator is ‘>’, the redirection refers to the standard output (file descriptor 1). | 12% |
| 34 | - copie à la fois dans un fichier et sur pour continuer la chaîne ( ajoute sans écraser). | `man-tee` | f13 | append to the given FILEs, do not overwrite | 29% |
| | |  | f12 | Copy standard input to each FILE, and also to standard output. | 14% |
| 35 | - ne capture pas ; utilise si tu dois aussi traiter les erreurs dans le pipeline. | `bash-pipelines` | f4 | If ‘\|&’ is the pipeline operator, command1’s standard error, in addition to its standard output, is connected to command2’s standard input through the pipe; it is shorthand for 2>&1 \|. | 29% |
| | |  | f1 | A pipeline is a sequence of one or more commands separated by one of the control operators ‘\|’ or ‘\|&’. | 14% |

## Termes en gras absents du glossaire

- stdin
- pipe

## Sorties de commande sans date de relevé

- lecon.mdx:53
- lecon.mdx:70
- lecon.mdx:87
