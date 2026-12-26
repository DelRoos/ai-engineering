# Tableau des faits — reflog

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ne peut donc plus le trouver. | `pro-git-recuperation` | f10 | Vous avez effectivement perdu les deux commits du haut, vous n’avez pas de branche depuis laquelle ces commits seraient accessibles. Vous avez besoin de trouver le SHA du dernier commit et d’ajouter une branche s’y réfé… | 33% |
| | |  | f12 | On dirait que le commit du bas est celui que vous avez perdu, vous pouvez donc le récupérer en créant une nouvelle branche sur ce commit. | 33% |
| 2 | C'est le cas à chaque commit et à chaque changement de branche. | `pro-git-recuperation` | f3 | Pendant que vous travaillez, Git enregistre l’emplacement de votre HEAD chaque fois que vous le changez. À chaque commit ou commutation de branche, le journal des références (reflog) est mis à jour. | 67% |
| | |  | f9 | Généralement, cela arrive parce que vous avez forcé la suppression d’une branche contenant du travail et il se trouve que vous vouliez cette branche finalement ; ou vous avez réinitialisé une branche avec suppression, e… | 33% |
| 3 | Chaque branche a aussi son propre journal : il note quand son bout a bougé, dans ton dépôt local. | `doc-git-reflog` | f1 | Reference logs, or "reflogs", record when the tips of branches and other references were updated in the local repository. | 36% |
| | |  | f4 | The "show" subcommand (which is also the default, in the absence of any subcommands) shows the log of the reference provided in the command-line (or HEAD, by default). The reflog covers all recent actions, and in additi… | 18% |
| 4 | Git le garde pour les derniers mois, en arrière-plan. | `pro-git-selection` | f2 | Git maintient en arrière-plan un historique des références où sont passés HEAD et vos branches sur les derniers mois — ceci s’appelle le reflog. | 100% |
| | |  | f7 | Si vous souhaitez consulter le n-ième antécédent de votre HEAD, vous pouvez utiliser la référence @{n} du reflog, 5 dans cet exemple : | 17% |
| 5 | Dans un dépôt normal, il est en général activé par défaut : tu n'as rien à régler. | `doc-git-branch` | f17 | Note that in non-bare repositories, reflogs are usually enabled by default by the core.logAllRefUpdates config option. | 50% |
| | |  | f14 | The command’s second form creates a new branch head named <branch-name> which points to the current HEAD, or <start-point> if given. | 0% |
| 6 | Il est rangé dans le dossier caché . | `pro-git-recuperation` | f18 | Comme les données du journal de référence sont sauvegardées dans le répertoire .git/logs/, vous n’avez effectivement plus de journal de références. | 33% |
| | |  | f3 | Pendant que vous travaillez, Git enregistre l’emplacement de votre HEAD chaque fois que vous le changez. À chaque commit ou commutation de branche, le journal des références (reflog) est mis à jour. | 0% |
| 7 | ### Lire git reflog , sans rien d'autre, montre le journal de . | `doc-git-reflog` | f4 | The "show" subcommand (which is also the default, in the absence of any subcommands) shows the log of the reference provided in the command-line (or HEAD, by default). The reflog covers all recent actions, and in additi… | 43% |
| | |  | f8 | git reflog show accepts any of the options accepted by git log. | 29% |
| 8 | veut dire « là où était il y a deux déplacements ». | `doc-git-reflog` | f5 | For example, HEAD@{2} means "where HEAD used to be two moves ago" | 100% |
| | |  | f1 | Reference logs, or "reflogs", record when the tips of branches and other references were updated in the local repository. | 0% |
| 9 | Le nombre entre accolades compte donc les positions précédentes. | `doc-gitrevisions` | f6 | A ref followed by the suffix @ with an ordinal specification enclosed in a brace pair (e.g. {1}, {15}) specifies the n-th prior value of that ref. | 43% |
| 10 | Par exemple, affiche ce commit. | `pro-git-selection` | f7 | Si vous souhaitez consulter le n-ième antécédent de votre HEAD, vous pouvez utiliser la référence @{n} du reflog, 5 dans cet exemple : | 33% |
| | |  | f29 | Avec PowerShell, les accolades telles que { et } sont des caractères spéciaux et doivent être échappés. Vous pouvez les échapper avec des apostrophes inversées ` ou placer la référence du commit entre guillemets : | 33% |
| 11 | accepte aussi les options de . | `doc-git-reflog` | f8 | git reflog show accepts any of the options accepted by git log. | 67% |
| | |  | f1 | Reference logs, or "reflogs", record when the tips of branches and other references were updated in the local repository. | 0% |
| 12 | Sous PowerShell de Windows, les accolades sont spéciales : écris entre guillemets. | `pro-git-selection` | f29 | Avec PowerShell, les accolades telles que { et } sont des caractères spéciaux et doivent être échappés. Vous pouvez les échapper avec des apostrophes inversées ` ou placer la référence du commit entre guillemets : | 50% |
| | |  | f2 | Git maintient en arrière-plan un historique des références où sont passés HEAD et vos branches sur les derniers mois — ceci s’appelle le reflog. | 0% |
| 13 | Le commit est de nouveau accessible par un nom de branche. | `pro-git-recuperation` | f12 | On dirait que le commit du bas est celui que vous avez perdu, vous pouvez donc le récupérer en créant une nouvelle branche sur ce commit. | 60% |
| | |  | f3 | Pendant que vous travaillez, Git enregistre l’emplacement de votre HEAD chaque fois que vous le changez. À chaque commit ou commutation de branche, le journal des références (reflog) est mis à jour. | 40% |
| 14 | Cette commande ne te fait pas changer de branche : tu restes sur . | `doc-git-branch` | f14 | The command’s second form creates a new branch head named <branch-name> which points to the current HEAD, or <start-point> if given. | 20% |
| | |  | f15 | Note that this will create the new branch, but it will not switch the working tree to it; use git switch <new-branch> to switch to the new branch. | 20% |
| 15 | Son propre reflog part avec elle. | `doc-git-branch` | f16 | With a -d or -D option, <branch-name> will be deleted. You may specify more than one branch for deletion. If the branch currently has a reflog then the reflog will also be deleted. | 33% |
| | |  | f14 | The command’s second form creates a new branch head named <branch-name> which points to the current HEAD, or <start-point> if given. | 0% |
| 16 | C'est l'un des très rares cas où Git détruit vraiment des données. | `pro-git-reset` | f19 | Dans ce cas particulier, nous avons toujours la version v3 du fichier dans un commit dans notre base de donnée Git, et nous pourrions la récupérer en parcourant notre reflog, mais si nous ne l’avions pas validé, Git aur… | 78% |
| | |  | f20 | Il est important de noter que cette option (--hard) est le seul moyen de rendre la commande reset dangereuse et est un des très rares cas où Git va réellement détruire de la donnée. | 67% |
| 17 | Une copie du dépôt sur un autre PC a son propre reflog. | `pro-git-selection` | f21 | Veuillez noter que le reflog ne stocke que des informations locales, c’est un historique de ce que vous avez fait dans votre dépôt. Les références sont différentes pour un autre dépôt et juste après le clone d’un dépôt,… | 60% |
| | |  | f2 | Git maintient en arrière-plan un historique des références où sont passés HEAD et vos branches sur les derniers mois — ceci s’appelle le reflog. | 20% |
| 18 | Les entrées vers un commit sorti de sa branche partent plus tôt, après 30 jours. | `doc-git-reflog` | f24 | Prune entries older than <time> that are not reachable from the current tip of the branch. If this option is not specified, the expiration time is taken from the configuration setting gc.reflogExpireUnreachable, which i… | 44% |
| | |  | f23 | If this option is not specified, the expiration time is taken from the configuration setting gc.reflogExpire, which in turn defaults to 90 days. | 22% |
| 19 | Une fois l'entrée partie, un commit sans branche n'est plus protégé : peut alors le supprimer. | `doc-git-gc` | f27 | When common porcelain operations that create objects are run, they will check whether the repository has grown substantially since the last maintenance, and if so run git gc automatically. | 10% |
| | |  | f26 | Runs a number of housekeeping tasks within the current repository, such as compressing file revisions (to reduce disk space and increase performance), removing unreachable objects which may have been created from prior … | 0% |
| 20 | a écrasé le fichier, et rien n'a pu être récupéré. | `pro-git-reset` | f19 | Dans ce cas particulier, nous avons toujours la version v3 du fichier dans un commit dans notre base de donnée Git, et nous pourrions la récupérer en parcourant notre reflog, mais si nous ne l’avions pas validé, Git aur… | 83% |
| | |  | f20 | Il est important de noter que cette option (--hard) est le seul moyen de rendre la commande reset dangereuse et est un des très rares cas où Git va réellement détruire de la donnée. | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
