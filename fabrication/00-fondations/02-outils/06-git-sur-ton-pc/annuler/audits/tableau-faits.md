# Tableau des faits — annuler

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ce qui a déjà été enregistré dans un commit peut presque toujours être retrouvé. | `progit-annuler` | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 67% |
| | |  | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 11% |
| 2 | En revanche, une modification locale perdue avant tout commit ne peut pas être récupérée via Git. | `progit-annuler` | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 58% |
| | |  | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 42% |
| 3 | La commande remet le fichier du working tree dans l'état de la staging area. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 50% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 25% |
| 4 | Si la staging area ne contient aucune nouvelle version, elle recopie celle du dernier commit ( ). | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 20% |
| | |  | f3 | Specifying --staged will only restore the index. Specifying both restores both. | 20% |
| 5 | Dans les deux cas, tes modifications locales sur le disque sont écrasées. | `progit-annuler` | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 33% |
| | |  | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 0% |
| 6 | C'est une action irréversible pour les édits non validés. | `progit-annuler` | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 33% |
| | |  | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 0% |
| 7 | Si un fichier suivi manque dans la source de restauration, Git le supprime pour correspondre à cette source. | `git-restore` | f5 | If a path is tracked but does not exist in the restore source, it will be removed to match the source. | 88% |
| | |  | f1 | If neither option is specified, by default the working tree is restored. | 12% |
| 8 | Cette option restaure uniquement la staging area depuis . | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 67% |
| | |  | f3 | Specifying --staged will only restore the index. Specifying both restores both. | 50% |
| 9 | Le working tree n'est pas touché. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 50% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 50% |
| 10 | Git permet aussi de combiner et avec en une seule commande. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 17% |
| | |  | f3 | Specifying --staged will only restore the index. Specifying both restores both. | 17% |
| 11 | Elle servait à changer de branche ( ) ou à restaurer un fichier ( ). | `git-checkout` | f9 | git checkout has two main modes: Switch branches, with git checkout <branch> Restore a different version of a file, for example with git checkout <commit> <filename> or git checkout <filename> | 80% |
| 12 | Depuis la version 2.23, Git propose pour restaurer des fichiers de façon claire. | `git-restore` | f4 | Restore the working tree files with the content from the given tree. It is common to specify the source tree by naming a commit, branch or tag associated with it. | 38% |
| | |  | f1 | If neither option is specified, by default the working tree is restored. | 25% |
| 13 | Le livre officiel Pro Git recommande désormais et pour annuler des actions courantes. | `progit-annuler` | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 11% |
| | |  | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 11% |
| 14 | Elle calcule ensuite l'opération inverse et enregistre un **nouveau commit** par-dessus . | `git-revert` | f10 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. | 12% |
| | |  | f11 | This requires your working tree to be clean (no modifications from the HEAD commit). | 12% |
| 15 | Par défaut dans un terminal, ouvre ton éditeur de texte pour modifier le message du nouveau commit. | `git-revert` | f13 | With this option, git revert will not start the commit message editor. | 67% |
| | |  | f11 | This requires your working tree to be clean (no modifications from the HEAD commit). | 11% |
| 16 | Pour garder le message par défaut sans ouvrir l'éditeur, ajoute . | `git-revert` | f13 | With this option, git revert will not start the commit message editor. | 50% |
| | |  | f10 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. | 0% |
| 17 | L'option ( ) applique l'annulation dans le working tree et la staging area sans créer de commit. | `git-revert` | f14 | This flag applies the changes necessary to revert the named commits to your working tree and the index, but does not make the commits. | 67% |
| | |  | f11 | This requires your working tree to be clean (no modifications from the HEAD commit). | 33% |
| 18 | exige un working tree propre, sans modification non validée par rapport à . | `git-revert` | f11 | This requires your working tree to be clean (no modifications from the HEAD commit). | 75% |
| | |  | f14 | This flag applies the changes necessary to revert the named commits to your working tree and the index, but does not make the commits. | 25% |
| 19 | De plus, si des commits récents ont touché les mêmes lignes, peut provoquer un conflit de fusion. | `git-revert` | f12 | Reverting a commit may result in a merge conflict. | 44% |
| | |  | f10 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. | 11% |
| 20 | Avec , Git écrase directement le fichier sur le disque sans aucune copie de secours. | `progit-annuler` | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 38% |
| | |  | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 25% |
| 21 | Sans , remplace le fichier du working tree par la version indexée ou validée. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 29% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 29% |
| 22 | Sans , remplace le fichier du working tree par la version indexée ou validée. | `progit-annuler` | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 71% |
| | |  | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 0% |
| 23 | Utilise pour désindexer en conservant tes modifications locales. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 0% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 0% |
| 24 | demande un répertoire de travail propre par rapport à . | `git-revert` | f11 | This requires your working tree to be clean (no modifications from the HEAD commit). | 80% |
| | |  | f14 | This flag applies the changes necessary to revert the named commits to your working tree and the index, but does not make the commits. | 40% |
| 25 | Raisonnement : La première commande retire de la staging area en le remettant à l'état de . | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 25% |
| | |  | f3 | Specifying --staged will only restore the index. Specifying both restores both. | 25% |
| 26 | La seconde recopie cette version propre vers le working tree, ce qui efface les édits locaux. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 20% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 20% |
| 27 | (En une seule commande, produit le même résultat.) #### À retenir - annule les modifications non indexées dans le working tree et les écrase définitivement. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 14% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 14% |
| 28 | (En une seule commande, produit le même résultat.) #### À retenir - annule les modifications non indexées dans le working tree et les écrase définitivement. | `progit-annuler` | f6 | Toute modification locale à ce fichier va être perdue — Git remplace ce fichier par la version la plus récemment validée. | 29% |
| | |  | f7 | Cependant, tout ce que vous perdez avant de l’avoir validé n’a aucune chance d’être récupérable via Git. | 0% |
| 29 | - retire un fichier de la staging area tout en conservant tes modifications sur le disque. | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 25% |
| | |  | f3 | Specifying --staged will only restore the index. Specifying both restores both. | 25% |
| 30 | - remplace l'ancien usage ambigu de . | `git-restore` | f1 | If neither option is specified, by default the working tree is restored. | 0% |
| | |  | f2 | By default, if --staged is given, the contents are restored from HEAD, otherwise from the index. | 0% |
| 31 | - remplace l'ancien usage ambigu de . | `git-checkout` | f9 | git checkout has two main modes: Switch branches, with git checkout <branch> Restore a different version of a file, for example with git checkout <commit> <filename> or git checkout <filename> | 0% |
| 32 | - crée un nouveau commit qui applique l'inverse d'un commit passé, sans réécrire l'historique. | `git-revert` | f12 | Reverting a commit may result in a merge conflict. | 22% |
| | |  | f14 | This flag applies the changes necessary to revert the named commits to your working tree and the index, but does not make the commits. | 22% |

## Termes en gras absents du glossaire

- working tree
- HEAD
- revert
- nouveau commit

## Sorties de commande sans date de relevé

- aucune
