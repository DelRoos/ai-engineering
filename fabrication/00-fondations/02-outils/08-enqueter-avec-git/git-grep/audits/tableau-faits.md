# Tableau des faits — git-grep

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Ce que grep -r regarde dans un dépôt Rappel : avec , lit tous les fichiers du dossier donné, puis ceux de chaque sous-dossier. | `gnu-grep-files` | f24 | For each directory operand, read and process all files in that directory, recursively. Follow symbolic links on the command line, but skip symlinks that are encountered recursively. Note that if no file operand is given… | 46% |
| 2 | cherche dans chaque **fichier suivi** (*tracked file*) du working tree. | `doc-git-grep` | f2 | Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. | 62% |
| | |  | f17 | Instead of searching tracked files in the working tree, search blobs in the given trees. | 50% |
| 3 | Par défaut, lit le contenu actuel de ces fichiers sur le disque. | `pro-git-recherche` | f3 | Git est livré avec une commande appelée grep qui permet de rechercher facilement une chaîne de caractères ou une expression régulière dans une arborescence validée ou dans le répertoire de travail. | 17% |
| | |  | f4 | Par défaut, git grep recherche dans le répertoire de travail. Vous pouvez passer l’option -n pour afficher les numéros des lignes des correspondances. | 17% |
| 4 | Le livre Pro Git lui reconnaît aussi un avantage sur : il est vraiment rapide. | `pro-git-recherche` | f20 | La commande git grep a quelques avantages sur les commandes de recherche normales telles que grep et ack. Le premier est qu’elle est vraiment rapide | 44% |
| | |  | f19 | le second est qu’elle vous permet de rechercher dans n’importe quelle arborescence Git, pas seulement la copie de travail. Comme nous l’avons vu dans l’exemple ci-dessus, nous avons cherché des termes dans une version a… | 22% |
| 5 | Chaque ligne trouvée commence par le nom de son fichier. | `doc-git-grep` | f5 | By default, the command shows the filename for each match. | 83% |
| | |  | f6 | Prefix the line number to matching lines. | 50% |
| 6 | \| Option \| Ce qu'elle change \| \| --- \| --- \| \| \| Ajoute le numéro de ligne \| \| \| Ignore la différence entre majuscules et minuscules \| \| \| Affiche, pour chaque fichier, le nombre de lignes trouvées \| \| \… | `doc-git-grep` | f10 | Instead of showing every matched line, show only the names of files that contain (or do not contain) matches. | 20% |
| | |  | f5 | By default, the command shows the filename for each match. | 17% |
| 7 | Il doit finir de la même façon. | `doc-git-grep` | f1 | git-grep - Print lines matching a pattern | 0% |
| | |  | f2 | Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. | 0% |
| 8 | Si tu n'as rien réglé, Git demande à de quitter seul quand tout tient sur un écran. | `doc-git-config` | f27 | Text viewer for use by Git commands (e.g., less). The value is meant to be interpreted by the shell. The order of preference is the $GIT_PAGER environment variable, then core.pager configuration, then $PAGER, and then t… | 64% |
| | |  | f28 | will deactivate the F option specified by the environment from the command-line, deactivating the "quit if one screen" behavior of less. | 36% |
| 9 | C'est un motif qui limite les chemins traités par une commande Git, comme ou . | `doc-gitglossary` | f14 | Pattern used to limit paths in Git commands. | 75% |
| | |  | f15 | Paths relative to the directory prefix will be matched against that pattern using fnmatch(3); in particular, * and ? can match directory separators. For example, Documentation/*.jpg will match all .jpg files in the Docu… | 38% |
| 10 | Il peut être un dossier, comme , ou un motif avec jokers, comme . | `doc-git-grep` | f13 | If given, limit the search to paths matching at least one pattern. Both leading paths match and glob(7) patterns are supported. | 33% |
| | |  | f23 | Search files in the current directory that is not managed by Git, or by ignoring that the current directory is managed by Git. This is rather similar to running the regular grep(1) utility with its -r option specified | 33% |
| 11 | Et pour Git, peut traverser les dossiers. | `doc-gitglossary` | f15 | Paths relative to the directory prefix will be matched against that pattern using fnmatch(3); in particular, * and ? can match directory separators. For example, Documentation/*.jpg will match all .jpg files in the Docu… | 50% |
| | |  | f18 | Dereferencing a commit object yields the tree object corresponding to the revision's top directory. | 50% |
| 12 | La documentation donne le même usage pour chercher dans tous les fichiers et suivis, sous-dossiers compris. | `doc-git-grep` | f16 | Looks for time_t in all tracked .c and .h files in the working directory and its subdirectories. | 55% |
| | |  | f2 | Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. | 18% |
| 13 | Il peut chercher dans n'importe quelle version enregistrée, pas seulement dans tes fichiers actuels. | `pro-git-recherche` | f19 | le second est qu’elle vous permet de rechercher dans n’importe quelle arborescence Git, pas seulement la copie de travail. Comme nous l’avons vu dans l’exemple ci-dessus, nous avons cherché des termes dans une version a… | 67% |
| | |  | f3 | Git est livré avec une commande appelée grep qui permet de rechercher facilement une chaîne de caractères ou une expression régulière dans une arborescence validée ou dans le répertoire de travail. | 22% |
| 14 | Git lit alors les fichiers tels qu'ils étaient dans cette version, à la place de ceux du disque. | `doc-git-grep` | f2 | Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. | 18% |
| | |  | f10 | Instead of showing every matched line, show only the names of files that contain (or do not contain) matches. | 18% |
| 15 | En revanche, les fichiers ignorés par restent de côté : il faudrait une autre option pour les inclure. | `doc-git-grep` | f22 | Also search in ignored files by not honoring the .gitignore mechanism. Only useful with --untracked. | 33% |
| | |  | f23 | Search files in the current directory that is not managed by Git, or by ignoring that the current directory is managed by Git. This is rather similar to running the regular grep(1) utility with its -r option specified | 22% |
| 16 | L'option de Git fait à peu près le même travail, mais te suffit. | `doc-git-grep` | f1 | git-grep - Print lines matching a pattern | 11% |
| | |  | f2 | Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. | 11% |
| 17 | ne cherche que dans les fichiers suivis. | `doc-git-grep` | f2 | Look for specified patterns in the tracked files in the work tree, blobs registered in the index file, or blobs in given tree objects. | 100% |
| | |  | f16 | Looks for time_t in all tracked .c and .h files in the working directory and its subdirectories. | 100% |
| 18 | **Correction :** Relance la même recherche avec , qui inclut les fichiers non suivis : Avec , sort aussi, mais pas : un fichier ignoré reste de côté (relevé du même jour). | `doc-git-grep` | f21 | In addition to searching in the tracked files in the working tree, search also in untracked files. | 24% |
| | |  | f22 | Also search in ignored files by not honoring the .gitignore mechanism. Only useful with --untracked. | 18% |
| 19 | Git reçoit alors tel quel, et son traverse les dossiers : **Symptôme :** Koffi vient de travailler dans le dossier . | `doc-gitglossary` | f15 | Paths relative to the directory prefix will be matched against that pattern using fnmatch(3); in particular, * and ? can match directory separators. For example, Documentation/*.jpg will match all .jpg files in the Docu… | 17% |
| | |  | f18 | Dereferencing a commit object yields the tree object corresponding to the revision's top directory. | 17% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
