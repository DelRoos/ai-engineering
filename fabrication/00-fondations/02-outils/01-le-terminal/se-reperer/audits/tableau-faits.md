# Tableau des faits — se-reperer

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### et : les deux repères de chaque dossier Sous Linux, montre deux entrées spéciales dans chaque dossier : et . | `ubuntu-man-tree` | f20 | In no event does tree print the file system constructs `.' (current directory) and `..' (previous directory). | 33% |
| | |  | f13 | Tree is a recursive directory listing program that produces a depth indented listing of files, which is colorized ala dircolors if the LS_COLORS environment variable is set and output is to tty. | 0% |
| 2 | Le point désigne le dossier courant, ton dossier de travail (*working directory*). | `ubuntu-man-tree` | f20 | In no event does tree print the file system constructs `.' (current directory) and `..' (previous directory). | 43% |
| | |  | f13 | Tree is a recursive directory listing program that produces a depth indented listing of files, which is colorized ala dircolors if the LS_COLORS environment variable is set and output is to tty. | 14% |
| 3 | Les deux points désignent le dossier parent. | `ubuntu-ligne-commande-doc` | f19 | To go up to the parent directory, in this case back to /, use the special syntax of two dots (..) when changing directory. | 40% |
| | |  | f2 | In fact any path that starts with a forward slash is an absolute path. | 20% |
| 4 | Elle demande de chercher à partir du dossier courant. | `ubuntu-man-find` | f11 | If no starting-point is specified, `.' is assumed. | 40% |
| | |  | f12 | Descend at most levels (a non-negative integer) levels of directories below the starting-points. | 0% |
| 5 | Sous Linux, le séparateur est toujours la barre oblique , jamais le de Windows. | `ubuntu-ligne-commande-doc` | f1 | The directory separator is a forward slash (/), not the backslash that you may be used to from Windows or DOS systems (\). | 75% |
| | |  | f2 | In fact any path that starts with a forward slash is an absolute path. | 0% |
| 6 | Par défaut, ignore tous les noms qui commencent par un point. | `gnu-ls-which` | f4 | In directories, do not ignore file names that start with ‘.’. | 67% |
| | |  | f3 | By default, ls lists files and the contents of any directories on the command line, except that in directories it ignores files whose names start with ‘.’. | 50% |
| 7 | Pour tout afficher, on ajoute des options à : - (*all*, tout) affiche chaque élément, y compris les noms commençant par , ainsi que et . | `gnu-ls-which` | f4 | In directories, do not ignore file names that start with ‘.’. | 17% |
| | |  | f5 | In directories, do not ignore all file names that start with ‘.’; ignore only . and ... The --all (-a) option overrides this option. | 17% |
| 8 | - (*almost all*, presque tout) affiche les fichiers cachés, mais masque et . | `gnu-ls-which` | f5 | In directories, do not ignore all file names that start with ‘.’; ignore only . and ... The --all (-a) option overrides this option. | 56% |
| | |  | f3 | By default, ls lists files and the contents of any directories on the command line, except that in directories it ignores files whose names start with ‘.’. | 11% |
| 9 | - (format long) affiche le type, les droits, les liens, le propriétaire, le groupe, la taille et la date. | `gnu-ls-what` | f6 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp (see Formatting file timestamps), normally the modification timestamp (the mti… | 100% |
| | |  | f7 | Append a size letter to each size, such as ‘M’ for mebibytes. | 0% |
| 10 | - (*human-readable*, lisible) ajoute une lettre d'unité ( , ) aux tailles. | `gnu-ls-what` | f7 | Append a size letter to each size, such as ‘M’ for mebibytes. | 86% |
| | |  | f6 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp (see Formatting file timestamps), normally the modification timestamp (the mti… | 0% |
| 11 | Elle vaut pour un dossier (*directory*), pour un fichier ordinaire, et pour un lien symbolique. | `gnu-ls-what` | f6 | In addition to the name of each file, print the file type, file mode bits, number of hard links, owner name, group name, size, and timestamp (see Formatting file timestamps), normally the modification timestamp (the mti… | 14% |
| | |  | f7 | Append a size letter to each size, such as ‘M’ for mebibytes. | 0% |
| 12 | contient le dossier de travail actuel, et contient le dossier précédent. | `gnu-bash-builtins` | f8 | If directory is ‘-’, it is converted to $OLDPWD before attempting the directory change. | 40% |
| | |  | f10 | If cd uses a non-empty directory name from CDPATH, or if ‘-’ is the first argument, and the directory change is successful, cd writes the absolute pathname of the new working directory to the standard output. | 40% |
| 13 | À chaque fois que réussit, met à jour ces deux variables. | `gnu-bash-builtins` | f9 | If the directory change is successful, cd sets the value of the PWD environment variable to the new directory name, and sets the OLDPWD environment variable to the value of the current working directory before the chang… | 43% |
| | |  | f10 | If cd uses a non-empty directory name from CDPATH, or if ‘-’ is the first argument, and the directory change is successful, cd writes the absolute pathname of the new working directory to the standard output. | 14% |
| 14 | Quand tu tapes , remplace par et change de dossier. | `gnu-bash-builtins` | f8 | If directory is ‘-’, it is converted to $OLDPWD before attempting the directory change. | 60% |
| | |  | f9 | If the directory change is successful, cd sets the value of the PWD environment variable to the new directory name, and sets the OLDPWD environment variable to the value of the current working directory before the chang… | 60% |
| 15 | Si le changement réussit, affiche aussi le path absolu du nouveau dossier. | `gnu-bash-builtins` | f10 | If cd uses a non-empty directory name from CDPATH, or if ‘-’ is the first argument, and the directory change is successful, cd writes the absolute pathname of the new working directory to the standard output. | 50% |
| | |  | f8 | If directory is ‘-’, it is converted to $OLDPWD before attempting the directory change. | 38% |
| 16 | L'outil dessine une liste indentée des dossiers et des fichiers. | `ubuntu-man-tree` | f13 | Tree is a recursive directory listing program that produces a depth indented listing of files, which is colorized ala dircolors if the LS_COLORS environment variable is set and output is to tty. | 50% |
| | |  | f14 | Max display depth of the directory tree. | 0% |
| 17 | Avec , tu limites l'affichage à deux niveaux de profondeur. | `ubuntu-man-tree` | f14 | Max display depth of the directory tree. | 20% |
| | |  | f13 | Tree is a recursive directory listing program that produces a depth indented listing of files, which is colorized ala dircolors if the LS_COLORS environment variable is set and output is to tty. | 0% |
| 18 | Avec , tu inclus aussi les fichiers cachés. | `ubuntu-man-tree` | f13 | Tree is a recursive directory listing program that produces a depth indented listing of files, which is colorized ala dircolors if the LS_COLORS environment variable is set and output is to tty. | 50% |
| | |  | f14 | Max display depth of the directory tree. | 0% |
| 19 | Si tu ne veux rien installer, utilise deux outils déjà présents sur tout système Linux : - : part de par défaut, et limite à deux niveaux. | `ubuntu-man-find` | f12 | Descend at most levels (a non-negative integer) levels of directories below the starting-points. | 13% |
| | |  | f11 | If no starting-point is specified, `.' is assumed. | 7% |
| 20 | - : l'option (*recursive*) affiche le contenu de chaque sous-dossier à la suite. | `gnu-ls-which` | f5 | In directories, do not ignore all file names that start with ‘.’; ignore only . and ... The --all (-a) option overrides this option. | 25% |
| | |  | f4 | In directories, do not ignore file names that start with ‘.’. | 12% |
| 21 | Mais tu accèdes aussi à tes fichiers Windows via , le disque monté dans Linux. | `ms-wsl-filesystems` | f16 | Lorsque vous voyez /mnt/ dans le chemin d’accès au fichier d’une ligne de commande WSL, cela signifie que vous travaillez à partir d’un lecteur monté. | 33% |
| | |  | f17 | Les systèmes de fichiers Windows et Linux gèrent la sensibilité de la casse de différentes manières : Windows est insensible à la casse et Linux est sensible à la casse. | 33% |
| 22 | Ainsi, les commandes dans Ubuntu tournent plus vite. | `ms-wsl-filesystems` | f15 | Pour accélérer les performances, stockez vos fichiers dans le système de fichiers WSL si vous travaillez dans une ligne de commande Linux (Ubuntu, OpenSUSE, etc.). | 20% |
| | |  | f16 | Lorsque vous voyez /mnt/ dans le chemin d’accès au fichier d’une ligne de commande WSL, cela signifie que vous travaillez à partir d’un lecteur monté. | 0% |
| 23 | En plus, Windows ignore la **casse** (*case*, majuscules et minuscules), alors que Linux y est sensible. | `ms-wsl-filesystems` | f17 | Les systèmes de fichiers Windows et Linux gèrent la sensibilité de la casse de différentes manières : Windows est insensible à la casse et Linux est sensible à la casse. | 67% |
| | |  | f16 | Lorsque vous voyez /mnt/ dans le chemin d’accès au fichier d’une ligne de commande WSL, cela signifie que vous travaillez à partir d’un lecteur monté. | 22% |
| 24 | **Symptôme** : tu tapes et répond . | `ubuntu-ligne-commande-doc` | f1 | The directory separator is a forward slash (/), not the backslash that you may be used to from Windows or DOS systems (\). | 0% |
| | |  | f2 | In fact any path that starts with a forward slash is an absolute path. | 0% |
| 25 | **Cause** : Linux distingue les majuscules des minuscules. | `ms-wsl-filesystems` | f17 | Les systèmes de fichiers Windows et Linux gèrent la sensibilité de la casse de différentes manières : Windows est insensible à la casse et Linux est sensible à la casse. | 60% |
| | |  | f15 | Pour accélérer les performances, stockez vos fichiers dans le système de fichiers WSL si vous travaillez dans une ligne de commande Linux (Ubuntu, OpenSUSE, etc.). | 20% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- lecon.mdx:88
