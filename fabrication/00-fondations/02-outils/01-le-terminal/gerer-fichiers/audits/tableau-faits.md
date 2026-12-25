# Tableau des faits — gerer-fichiers

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Au terminal, la commande ne passe par aucune corbeille : elle efface immédiatement et définitivement. | `ubuntu-ligne-commande-doc` | f20 | Unlike graphical interfaces, rm doesn’t move files to a folder called “trash” or similar. Instead it deletes them totally, utterly and irrevocably. | 25% |
| | |  | f21 | If you’re at all uncertain use the -i (interactive) option to rm, which will prompt you to confirm the deletion of each file; enter Y to delete it, N to keep it, and press Ctrl-C to stop the operation entirely. | 0% |
| 2 | ### Créer des dossiers et des fichiers : et La commande (abréviation de *make directory*) crée un ou plusieurs dossiers dans l'ordre où tu les écris. | `gnu-mkdir` | f1 | mkdir creates each directory name in the order given. It reports an error if name already exists, unless the -p option is given and name is a directory. | 36% |
| | |  | f2 | Make any missing parent directories for each argument, setting their file permission bits to ‘=rwx,u+wx’, that is, with the umask modified by ‘u+wx’. Ignore existing parent directories, and do not change their file perm… | 27% |
| 3 | Si l'un des noms existe déjà, affiche une erreur pour ce nom sans rien écraser. | `gnu-mkdir` | f1 | mkdir creates each directory name in the order given. It reports an error if name already exists, unless the -p option is given and name is a directory. | 33% |
| | |  | f2 | Make any missing parent directories for each argument, setting their file permission bits to ‘=rwx,u+wx’, that is, with the umask modified by ‘u+wx’. Ignore existing parent directories, and do not change their file perm… | 11% |
| 4 | L'option (pour *parents*) demande à de fabriquer tous les dossiers parents manquants sur le chemin. | `gnu-mkdir` | f2 | Make any missing parent directories for each argument, setting their file permission bits to ‘=rwx,u+wx’, that is, with the umask modified by ‘u+wx’. Ignore existing parent directories, and do not change their file perm… | 50% |
| | |  | f1 | mkdir creates each directory name in the order given. It reports an error if name already exists, unless the -p option is given and name is a directory. | 12% |
| 5 | De plus, avec , n'affiche pas d'erreur si un dossier du chemin existe déjà. | `gnu-mkdir` | f1 | mkdir creates each directory name in the order given. It reports an error if name already exists, unless the -p option is given and name is a directory. | 50% |
| | |  | f2 | Make any missing parent directories for each argument, setting their file permission bits to ‘=rwx,u+wx’, that is, with the umask modified by ‘u+wx’. Ignore existing parent directories, and do not change their file perm… | 17% |
| 6 | À l'origine, sert à mettre à jour la date de modification ou d'accès d'un fichier existant. | `gnu-touch` | f3 | touch changes the access and/or modification timestamps of the specified files. | 30% |
| | |  | f4 | Any file argument that does not exist is created empty, unless option --no-create (-c) or --no-dereference (-h) was in effect. | 10% |
| 7 | Mais si le fichier que tu lui donnes n'existe pas encore, le crée automatiquement tout vide. | `gnu-touch` | f4 | Any file argument that does not exist is created empty, unless option --no-create (-c) or --no-dereference (-h) was in effect. | 40% |
| | |  | f3 | touch changes the access and/or modification timestamps of the specified files. | 0% |
| 8 | ### Dupliquer sans toucher à l'original : La commande (*copy*) fabrique une copie d'un fichier ou d'un dossier. | `gnu-cp` | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 30% |
| | |  | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 20% |
| 9 | Cette copie est totalement indépendante de l'original : si tu modifies la copie ensuite, le fichier de départ ne change pas. | `gnu-cp` | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 44% |
| | |  | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 11% |
| 10 | La forme de base prend deux arguments : d'abord la source, ensuite la destination. | `gnu-cp` | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 22% |
| | |  | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 11% |
| 11 | Si la destination est un dossier existant, y place une copie portant le même nom que la source. | `gnu-cp` | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 33% |
| | |  | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 22% |
| 12 | Attention à un piège classique : par défaut, refuse de copier un dossier. | `gnu-cp` | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 29% |
| | |  | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 0% |
| 13 | Pour copier un dossier avec tout ce qu'il contient, tu dois ajouter l'option (pour **récursif**, *recursive*). | `gnu-cp` | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 10% |
| | |  | f7 | When copying a file other than a directory, prompt whether to overwrite an existing destination file, and fail if the response is not affirmative. | 10% |
| 14 | Une action récursive descend automatiquement dans chaque sous-dossier pour copier tout l'arbre d'un seul bloc. | `gnu-cp` | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 8% |
| | |  | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 0% |
| 15 | Pour éviter une mauvaise surprise, ajoute l'option (*interactive*) : te demande confirmation avant d'écraser un fichier existant. | `gnu-cp` | f7 | When copying a file other than a directory, prompt whether to overwrite an existing destination file, and fail if the response is not affirmative. | 58% |
| | |  | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 0% |
| 16 | ### Déplacer ou renommer : La commande (*move*) sert à deux choses : déplacer un élément dans un autre dossier, ou changer son nom. | `gnu-mv` | f10 | If the --target-directory (-t) option is given, or failing that if the last file is a directory and the --no-target-directory (-T) option is not given, mv moves each source file to the specified directory, using the sou… | 17% |
| | |  | f9 | If two file names are given, mv moves the first file to the second. | 8% |
| 17 | Tout dépend de la destination que tu écris en dernier argument : - Si la destination est un *dossier existant*, déplace la ou les sources à l'intérieur, en gardant leurs noms. | `gnu-mv` | f10 | If the --target-directory (-t) option is given, or failing that if the last file is a directory and the --no-target-directory (-T) option is not given, mv moves each source file to the specified directory, using the sou… | 36% |
| | |  | f9 | If two file names are given, mv moves the first file to the second. | 14% |
| 18 | - S'il n'y a qu'une source et que la destination n'est pas un dossier, renomme la source avec ce nouveau nom. | `gnu-mv` | f10 | If the --target-directory (-t) option is given, or failing that if the last file is a directory and the --no-target-directory (-T) option is not given, mv moves each source file to the specified directory, using the sou… | 40% |
| | |  | f8 | mv moves or renames files (or directories). | 10% |
| 19 | Il n'a pas besoin de pour déplacer un dossier. | `gnu-mv` | f10 | If the --target-directory (-t) option is given, or failing that if the last file is a directory and the --no-target-directory (-T) option is not given, mv moves each source file to the specified directory, using the sou… | 25% |
| | |  | f8 | mv moves or renames files (or directories). | 0% |
| 20 | L'option lui fait poser une question de confirmation avant tout écrasement. | `gnu-mv` | f11 | Prompt whether to overwrite each existing destination file, regardless of its permissions, and fail if the response is not affirmative. | 33% |
| | |  | f8 | mv moves or renames files (or directories). | 0% |
| 21 | Au terminal, (*remove*) ne déplace rien dans une corbeille : il efface directement et irrévocablement. | `ubuntu-ligne-commande-doc` | f20 | Unlike graphical interfaces, rm doesn’t move files to a folder called “trash” or similar. Instead it deletes them totally, utterly and irrevocably. | 25% |
| | |  | f21 | If you’re at all uncertain use the -i (interactive) option to rm, which will prompt you to confirm the deletion of each file; enter Y to delete it, N to keep it, and press Ctrl-C to stop the operation entirely. | 0% |
| 22 | Pour supprimer un dossier, tu as deux outils selon le cas : - ne supprime *que les dossiers vides*. | `gnu-rmdir` | f19 | Remove directory, then try to remove each component of directory. So, for example, ‘rmdir -p a/b/c’ is similar to ‘rmdir a/b/c a/b a’. | 44% |
| | |  | f17 | rmdir removes empty directories. | 33% |
| 23 | S'il reste ne serait-ce qu'un fichier ou un sous-dossier dedans, refuse et renvoie une erreur. | `gnu-rmdir` | f18 | If any directory argument does not refer to an existing empty directory, it is an error. | 27% |
| | |  | f19 | Remove directory, then try to remove each component of directory. So, for example, ‘rmdir -p a/b/c’ is similar to ‘rmdir a/b/c a/b a’. | 9% |
| 24 | Avec , il supprime , puis , puis , tant que chacun devient vide. | `gnu-rmdir` | f19 | Remove directory, then try to remove each component of directory. So, for example, ‘rmdir -p a/b/c’ is similar to ‘rmdir a/b/c a/b a’. | 50% |
| | |  | f17 | rmdir removes empty directories. | 17% |
| 25 | - supprime des fichiers, et par défaut il refuse de supprimer un dossier. | `gnu-rm` | f16 | Fail upon any attempt to remove the root directory, /, when used with the --recursive option. This is the default behavior. | 67% |
| | |  | f12 | rm removes each given file. By default, it does not remove directories. | 50% |
| 26 | Pour effacer un dossier et tout son contenu, il faut ajouter ( ). | `gnu-rm` | f13 | Remove the listed directories and their contents recursively. | 17% |
| | |  | f16 | Fail upon any attempt to remove the root directory, /, when used with the --recursive option. This is the default behavior. | 17% |
| 27 | GNU bloque par défaut la suppression de avec . | `gnu-rm` | f12 | rm removes each given file. By default, it does not remove directories. | 25% |
| | |  | f14 | Prompt whether to remove each file. If the response is not affirmative, silently skip the file without failing. | 25% |
| 28 | Avant d'effacer plusieurs fichiers ou un dossier plein, protège-toi avec l'option ou : - demande confirmation avant *chaque* fichier. | `gnu-rm` | f14 | Prompt whether to remove each file. If the response is not affirmative, silently skip the file without failing. | 46% |
| | |  | f15 | Prompt once whether to proceed with the command, if more than three files are named or if a recursive removal is requested. | 31% |
| 29 | Tape pour supprimer, pour garder, ou pour arrêter. | `ubuntu-ligne-commande-doc` | f21 | If you’re at all uncertain use the -i (interactive) option to rm, which will prompt you to confirm the deletion of each file; enter Y to delete it, N to keep it, and press Ctrl-C to stop the operation entirely. | 75% |
| | |  | f20 | Unlike graphical interfaces, rm doesn’t move files to a folder called “trash” or similar. Instead it deletes them totally, utterly and irrevocably. | 0% |
| 30 | Cela arrive si tu supprimes plus de trois fichiers ou avec . | `gnu-rm` | f15 | Prompt once whether to proceed with the command, if more than three files are named or if a recursive removal is requested. | 40% |
| | |  | f12 | rm removes each given file. By default, it does not remove directories. | 20% |
| 31 | **Cause** : par défaut, ne copie que des fichiers simples et ignore les dossiers. | `gnu-cp` | f6 | By default, cp does not copy directories. However, the -R, -a, and -r options cause cp to copy recursively by descending into source directories and copying files to corresponding destination directories. | 57% |
| | |  | f5 | cp copies files (or, optionally, directories). The copy is completely independent of the original. You can either copy one file to another, or copy arbitrarily many files to a destination directory. | 43% |
| 32 | **Correction** : vérifie d'abord le contenu du dossier avec , ou ajoute pour que te demande l'autorisation avant d'écraser : ### À toi de jouer Koffi veut créer un dossier avec deux sous-dossiers : et . | `gnu-mv` | f11 | Prompt whether to overwrite each existing destination file, regardless of its permissions, and fail if the response is not affirmative. | 17% |
| | |  | f8 | mv moves or renames files (or directories). | 6% |

## Termes en gras absents du glossaire

- récursif

## Sorties de commande sans date de relevé

- aucune
