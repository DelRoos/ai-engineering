# Tableau des faits — reset

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Cette branche pointe vers le dernier commit enregistré. | `pro-git-reset` | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 83% |
| | |  | f4 | reset déplace la branche que HEAD pointe. | 50% |
| 2 | La **staging area** (ou *index*) contient l'instantané préparé pour le prochain commit. | `pro-git-reset` | f2 | L’index est votre prochain commit proposé. | 50% |
| | |  | f6 | La chose suivante que reset réalise est de mettre à jour l’index avec le contenu de l’instantané pointé par HEAD. | 25% |
| 3 | Le **working tree** (en français : dossier de travail) est le dossier réel sur ton disque. | `pro-git-reset` | f3 | Il faut penser à la copie de travail comme un bac à sable où vous pouvez essayer vos modifications avant de les transférer dans votre index puis le valider dans votre historique. | 14% |
| | |  | f8 | La troisième chose que reset va faire est de faire correspondre la copie de travail avec l’index. | 14% |
| 4 | C'est ton bac à sable dans VS Code. | `pro-git-reset` | f3 | Il faut penser à la copie de travail comme un bac à sable où vous pouvez essayer vos modifications avant de les transférer dans votre index puis le valider dans votre historique. | 50% |
| | |  | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 25% |
| 5 | La commande fait le chemin inverse, par étapes. | `pro-git-reset` | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 20% |
| | |  | f9 | Il est important de noter que cette option (--hard) est le seul moyen de rendre la commande reset dangereuse et est un des très rares cas où Git va réellement détruire de la donnée. | 20% |
| 6 | ### Comment agit en trois étapes Lorsque tu lances vers un commit cible, Git suit toujours le même ordre. | `pro-git-reset` | f4 | reset déplace la branche que HEAD pointe. | 21% |
| | |  | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 14% |
| 7 | Le mode choisi ( , ou ) indique à Git où s'arrêter. | `pro-git-reset` | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 40% |
| | |  | f9 | Il est important de noter que cette option (--hard) est le seul moyen de rendre la commande reset dangereuse et est un des très rares cas où Git va réellement détruire de la donnée. | 40% |
| 8 | Avant d'agir, Git note toujours l'ancienne position de la branche dans . | `doc-git-reset` | f13 | Before the operation, ORIG_HEAD is set to the tip of the current branch. | 62% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 25% |
| 9 | **Étape 1 : déplacer la branche ( )** D'abord, déplace la branche pointée par vers le commit choisi. | `pro-git-reset` | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 33% |
| | |  | f4 | reset déplace la branche que HEAD pointe. | 33% |
| 10 | **Étape 1 : déplacer la branche ( )** D'abord, déplace la branche pointée par vers le commit choisi. | `doc-git-reset` | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 44% |
| | |  | f13 | Before the operation, ORIG_HEAD is set to the tip of the current branch. | 22% |
| 11 | Il fait bien reculer la branche courante elle-même. | `pro-git-reset` | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 33% |
| | |  | f4 | reset déplace la branche que HEAD pointe. | 33% |
| 12 | Avec , Git s'arrête juste après cette première étape. | `pro-git-reset` | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 67% |
| | |  | f11 | Si vous spécifiez un chemin, reset sautera la première étape et limitera la suite de ses actions à un fichier spécifique ou à un ensemble de fichiers. | 50% |
| 13 | Ta staging area et ton working tree restent intacts. | `doc-git-reset` | f14 | Leave your working tree files and the index unchanged. | 67% |
| | |  | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 33% |
| 14 | Tu as annulé le dernier , mais tes fichiers restent prêts pour un nouveau commit. | `pro-git-reset` | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 25% |
| | |  | f2 | L’index est votre prochain commit proposé. | 12% |
| 15 | Il met à jour la staging area pour l'aligner sur le nouveau . | `pro-git-reset` | f2 | L’index est votre prochain commit proposé. | 33% |
| | |  | f6 | La chose suivante que reset réalise est de mettre à jour l’index avec le contenu de l’instantané pointé par HEAD. | 33% |
| 16 | Il met à jour la staging area pour l'aligner sur le nouveau . | `doc-git-reset` | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 33% |
| | |  | f15 | Leave your working directory unchanged. Update the index to match the new HEAD, so nothing will be staged. | 17% |
| 17 | En revanche, ton working tree sur le disque ne change pas. | `doc-git-reset` | f14 | Leave your working tree files and the index unchanged. | 40% |
| | |  | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 40% |
| 18 | Si tu tapes sans option, Git exécute les étapes 1 et 2, puis s'arrête. | `pro-git-reset` | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 43% |
| | |  | f9 | Il est important de noter que cette option (--hard) est le seul moyen de rendre la commande reset dangereuse et est un des très rares cas où Git va réellement détruire de la donnée. | 29% |
| 19 | Tu reviens exactement avant ton et ton . | `pro-git-reset` | f3 | Il faut penser à la copie de travail comme un bac à sable où vous pouvez essayer vos modifications avant de les transférer dans votre index puis le valider dans votre historique. | 33% |
| | |  | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 0% |
| 20 | Il aligne aussi ton working tree sur la staging area et le nouveau . | `pro-git-reset` | f2 | L’index est votre prochain commit proposé. | 29% |
| | |  | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 14% |
| 21 | Il aligne aussi ton working tree sur la staging area et le nouveau . | `doc-git-reset` | f14 | Leave your working tree files and the index unchanged. | 29% |
| | |  | f15 | Leave your working directory unchanged. Update the index to match the new HEAD, so nothing will be staged. | 29% |
| 22 | Concrètement, Git remplace les fichiers suivis sur ton disque par leur version du commit cible. | `doc-git-reset` | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 50% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 20% |
| 23 | Les fichiers suivis créés après ce commit sont supprimés. | `doc-git-reset` | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 67% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 17% |
| 24 | De plus, peut écraser un fichier **untracked** (non suivi) s'il entre en conflit avec le commit cible. | `doc-git-reset` | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 45% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 9% |
| 25 | est l'un des rares cas où Git détruit des données de façon définitive. | `pro-git-reset` | f9 | Il est important de noter que cette option (--hard) est le seul moyen de rendre la commande reset dangereuse et est un des très rares cas où Git va réellement détruire de la donnée. | 50% |
| | |  | f7 | C’est aussi le comportement par défaut, donc si vous ne spécifiez aucune option (juste git reset HEAD~ dans notre cas), c’est ici que la commande s’arrêtera. | 25% |
| 26 | Si un fichier modifié ou ajouté avec n'a jamais été commité, l'écrase sans récupération possible. | `pro-git-reset` | f10 | si nous ne l’avions pas validé, Git aurait tout de même écrasé les fichiers et rien n’aurait pu être récupéré. | 10% |
| | |  | f11 | Si vous spécifiez un chemin, reset sautera la première étape et limitera la suite de ses actions à un fichier spécifique ou à un ensemble de fichiers. | 10% |
| 27 | Dans ce cas, Git saute la première étape : et la branche ne bougent pas. | `pro-git-reset` | f11 | Si vous spécifiez un chemin, reset sautera la première étape et limitera la suite de ses actions à un fichier spécifique ou à un ensemble de fichiers. | 43% |
| | |  | f4 | reset déplace la branche que HEAD pointe. | 29% |
| 28 | Git copie la version du fichier depuis vers la staging area. | `pro-git-reset` | f2 | L’index est votre prochain commit proposé. | 25% |
| | |  | f4 | reset déplace la branche que HEAD pointe. | 25% |
| 29 | Sur ton PC, remplace les modifications non commitées sans copie de secours. | `pro-git-reset` | f3 | Il faut penser à la copie de travail comme un bac à sable où vous pouvez essayer vos modifications avant de les transférer dans votre index puis le valider dans votre historique. | 33% |
| | |  | f10 | si nous ne l’avions pas validé, Git aurait tout de même écrasé les fichiers et rien n’aurait pu être récupéré. | 33% |
| 30 | En revanche, la documentation officielle avertit de ne pas l'utiliser sur des commits déjà partagés. | `doc-git-reset` | f17 | Do not do this if you have already given these commits to somebody else. | 38% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 0% |
| 31 | Elle crée un *nouveau* commit qui applique les modifications inverses du commit fautif. | `doc-git-revert` | f18 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit… | 29% |
| | |  | f19 | git revert is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). | 0% |
| 32 | Ton working tree doit être propre avant de lancer . | `doc-git-revert` | f18 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit… | 43% |
| | |  | f19 | git revert is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). | 0% |
| 33 | \| Critère \| \| \| \| --- \| --- \| --- \| \| Effet sur l'historique \| Recule la branche (réécrit l'histoire) \| Ajoute un nouveau commit inverse \| \| Usage conseillé \| Commits locaux non partagés \| Commits déjà pa… | `pro-git-reset` | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 6% |
| | |  | f10 | si nous ne l’avions pas validé, Git aurait tout de même écrasé les fichiers et rien n’aurait pu être récupéré. | 6% |
| 34 | \| Critère \| \| \| \| --- \| --- \| --- \| \| Effet sur l'historique \| Recule la branche (réécrit l'histoire) \| Ajoute un nouveau commit inverse \| \| Usage conseillé \| Commits locaux non partagés \| Commits déjà pa… | `doc-git-revert` | f18 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit… | 22% |
| | |  | f19 | git revert is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). | 6% |
| 35 | \| Critère \| \| \| \| --- \| --- \| --- \| \| Effet sur l'historique \| Recule la branche (réécrit l'histoire) \| Ajoute un nouveau commit inverse \| \| Usage conseillé \| Commits locaux non partagés \| Commits déjà pa… | `doc-git-reset` | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 12% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 9% |
| 36 | **Cause :** L'option écrase le working tree pour l'aligner sur le commit cible. | `doc-git-reset` | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 50% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 25% |
| 37 | Tout changement non commité est détruit. | `pro-git-reset` | f10 | si nous ne l’avions pas validé, Git aurait tout de même écrasé les fichiers et rien n’aurait pu être récupéré. | 20% |
| | |  | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 0% |
| 38 | **Cause :** déplace la branche et réécrit l'historique local. | `pro-git-reset` | f4 | reset déplace la branche que HEAD pointe. | 33% |
| | |  | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 17% |
| 39 | **Correction :** Réserve aux commits restés sur ton PC. | `doc-git-reset` | f17 | Do not do this if you have already given these commits to somebody else. | 25% |
| | |  | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 0% |
| 40 | Sur un commit déjà partagé, lance . | `doc-git-revert` | f18 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit… | 25% |
| | |  | f19 | git revert is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). | 0% |
| 41 | #### À retenir - déplace la branche pointée par et note l'ancien sommet dans . | `pro-git-reset` | f4 | reset déplace la branche que HEAD pointe. | 29% |
| | |  | f5 | Avec reset --soft, il n’ira pas plus loin. | 29% |
| 42 | #### À retenir - déplace la branche pointée par et note l'ancien sommet dans . | `doc-git-reset` | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 29% |
| | |  | f13 | Before the operation, ORIG_HEAD is set to the tip of the current branch. | 14% |
| 43 | - s'arrête à ; (défaut) vide la staging area mais garde le working tree. | `doc-git-reset` | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 22% |
| | |  | f14 | Leave your working tree files and the index unchanged. | 22% |
| 44 | - écrase la staging area et le working tree : les changements non commités sont perdus. | `pro-git-reset` | f2 | L’index est votre prochain commit proposé. | 22% |
| | |  | f10 | si nous ne l’avions pas validé, Git aurait tout de même écrasé les fichiers et rien n’aurait pu être récupéré. | 11% |
| 45 | - écrase la staging area et le working tree : les changements non commités sont perdus. | `doc-git-reset` | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 33% |
| | |  | f14 | Leave your working tree files and the index unchanged. | 22% |
| 46 | - désindexe un fichier sans déplacer . | `pro-git-reset` | f11 | Si vous spécifiez un chemin, reset sautera la première étape et limitera la suite de ses actions à un fichier spécifique ou à un ensemble de fichiers. | 67% |
| | |  | f1 | HEAD est un pointeur sur la référence de la branche actuelle, qui est à son tour un pointeur sur le dernier commit réalisé sur cette branche. | 0% |
| 47 | - Sur un commit déjà partagé, utilise au lieu de . | `doc-git-reset` | f12 | Set the current branch head (HEAD) to point at <commit>. Depending on <mode>, also update the working directory and/or index to match the contents of <commit>. <commit> defaults to HEAD. | 20% |
| | |  | f16 | Overwrite all files and directories with the version from <commit>, and may overwrite untracked files. Tracked files not in <commit> are removed so that the working tree matches <commit>. | 20% |
| 48 | - Sur un commit déjà partagé, utilise au lieu de . | `doc-git-revert` | f18 | Given one or more existing commits, revert the changes that the related patches introduce, and record some new commits that record them. This requires your working tree to be clean (no modifications from the HEAD commit… | 20% |
| | |  | f19 | git revert is used to record some new commits to reverse the effect of some earlier commits (often only a faulty one). | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
