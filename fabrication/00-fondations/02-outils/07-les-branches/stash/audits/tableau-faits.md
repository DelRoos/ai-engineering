# Tableau des faits — stash

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Git y met la version des fichiers de la branche visée. | `doc-git-switch` | f29 | Switch to a specified branch. The working tree and the index are updated to match the branch. | 67% |
| | |  | f3 | Switching branches does not require a clean index and working tree (i.e. no differences compared to HEAD). The operation is aborted however if the operation leads to loss of local changes, unless told otherwise with --d… | 33% |
| 2 | Dans ce cas, Git ne te laisse pas changer de branche. | `pro-git-branches-bases` | f1 | notez que si votre copie de travail ou votre zone d’index contiennent des modifications non validées qui sont en conflit avec la branche que vous extrayez, Git ne vous laissera pas changer de branche. | 80% |
| | |  | f2 | Il y a des moyens de contourner ceci (précisément par le remisage et l’amendement de commit) dont nous parlerons plus loin, au chapitre Remisage et nettoyage. | 20% |
| 3 | Mais Git abandonne si le changement faisait perdre des changements locaux. | `doc-git-switch` | f3 | Switching branches does not require a clean index and working tree (i.e. no differences compared to HEAD). The operation is aborted however if the operation leads to loss of local changes, unless told otherwise with --d… | 62% |
| | |  | f29 | Switch to a specified branch. The working tree and the index are updated to match the branch. | 12% |
| 4 | Si tes modifications ne gênent pas, Git change de branche, et elles restent dans le working tree. | `doc-git-switch` | f3 | Switching branches does not require a clean index and working tree (i.e. no differences compared to HEAD). The operation is aborted however if the operation leads to loss of local changes, unless told otherwise with --d… | 50% |
| | |  | f29 | Switch to a specified branch. The working tree and the index are updated to match the branch. | 50% |
| 5 | C'est justement ce qu'on veut éviter : un commit d'un travail à moitié fait. | `pro-git-remisage` | f4 | Le problème est que vous ne voulez pas valider un travail à moitié fait seulement pour pouvoir y revenir plus tard. | 60% |
| | |  | f5 | Remiser prend l’état en cours de votre répertoire de travail, c’est-à-dire les fichiers modifiés et l’index, et l’enregistre dans la pile des modifications non finies que vous pouvez ré-appliquer à n’importe quel moment. | 30% |
| 6 | Git propose une troisième voie pour ce cas précis. | `pro-git-branches-bases` | f1 | notez que si votre copie de travail ou votre zone d’index contiennent des modifications non validées qui sont en conflit avec la branche que vous extrayez, Git ne vous laissera pas changer de branche. | 17% |
| | |  | f2 | Il y a des moyens de contourner ceci (précisément par le remisage et l’amendement de commit) dont nous parlerons plus loin, au chapitre Remisage et nettoyage. | 17% |
| 7 | Il garde l'état de tes fichiers modifiés et de ta staging area, pour que tu les remettes plus tard. | `pro-git-remisage` | f5 | Remiser prend l’état en cours de votre répertoire de travail, c’est-à-dire les fichiers modifiés et l’index, et l’enregistre dans la pile des modifications non finies que vous pouvez ré-appliquer à n’importe quel moment. | 50% |
| | |  | f20 | Par défaut, les modifications de vos fichiers sont ré-appliquées, mais pas les indexations. | 38% |
| 8 | Puis elle remet le working tree et la staging area comme au dernier commit, . | `doc-git-stash` | f6 | Use git stash when you want to record the current state of the working directory and the index, but want to go back to a clean working directory. The command saves your local modifications away and reverts the working d… | 44% |
| | |  | f22 | When used with the push and save commands, all untracked files are also stashed and then cleaned up with git clean. | 33% |
| 9 | Avec , tu donnes une description plus parlante. | `doc-git-stash` | f9 | Save your local modifications to a new stash entry and roll them back to HEAD (in the working tree and in the index). The <message> part is optional and gives the description along with the stashed state. | 33% |
| | |  | f11 | Each stash entry is listed with its name (e.g. stash@{0} is the latest entry, stash@{1} is the one before, etc.), the name of the branch that was current when the entry was made, and a short description of the commit th… | 33% |
| 10 | WIP veut dire *work in progress*, « travail en cours ». | `atlassian-git-stash` | f31 | By default, stashes are identified simply as a "WIP" – work in progress – on top of the branch and commit that you created the stash from. | 100% |
| 11 | Tu verras peut-être dans de vieux tutoriels : cette forme est obsolète, remplacée par . | `doc-git-stash` | f8 | but you can give a more descriptive message on the command line when you create one. | 12% |
| | |  | f10 | This option is deprecated in favour of git stash push. | 12% |
| 12 | La ligne indique aussi la branche où tu étais au moment de la mise de côté. | `doc-git-stash` | f11 | Each stash entry is listed with its name (e.g. stash@{0} is the latest entry, stash@{1} is the one before, etc.), the name of the branch that was current when the entry was made, and a short description of the commit th… | 25% |
| | |  | f22 | When used with the push and save commands, all untracked files are also stashed and then cleaned up with git clean. | 25% |
| 13 | Sans nom d'entrée, les deux prennent . | `doc-git-stash` | f11 | Each stash entry is listed with its name (e.g. stash@{0} is the latest entry, stash@{1} is the one before, etc.), the name of the branch that was current when the entry was made, and a short description of the commit th… | 25% |
| | |  | f12 | When no <stash> is given, the latest stash is assumed (that is, stash@{0}). | 25% |
| 14 | L'option demande à Git d'essayer de le remettre aussi dans la staging area. | `pro-git-remisage` | f27 | Pour cela, vous devez exécuter la commande git stash apply avec l’option --index pour demander à Git d’essayer de ré-appliquer les modifications de votre index. | 62% |
| | |  | f20 | Par défaut, les modifications de vos fichiers sont ré-appliquées, mais pas les indexations. | 25% |
| 15 | ### Supprimer une entrée : git stash drop supprime une seule entrée, sans l'appliquer. | `doc-git-stash` | f15 | Remove a single stash entry from the list of stash entries. | 75% |
| | |  | f11 | Each stash entry is listed with its name (e.g. stash@{0} is the latest entry, stash@{1} is the one before, etc.), the name of the branch that was current when the entry was made, and a short description of the commit th… | 38% |
| 16 | Juste après l'erreur, tu as encore une chance : accepte aussi l'identifiant affiché entre parenthèses par , par exemple . | `doc-git-stash` | f32 | Unlike pop, <stash> may be any commit that looks like a commit created by stash push or stash create. | 25% |
| | |  | f22 | When used with the push and save commands, all untracked files are also stashed and then cleaned up with git clean. | 8% |
| 17 | ### Les fichiers non suivis restent sur place Par défaut, ne garde que les fichiers que Git suit déjà ou qui sont dans la staging area. | `pro-git-remisage` | f21 | Par défaut, git stash ne sauve que les fichiers qui sont déjà suivis ou indexés. | 50% |
| | |  | f20 | Par défaut, les modifications de vos fichiers sont ré-appliquées, mais pas les indexations. | 33% |
| 18 | L'option ( ) range aussi les fichiers non suivis, puis les retire du working tree. | `doc-git-stash` | f22 | When used with the push and save commands, all untracked files are also stashed and then cleaned up with git clean. | 70% |
| | |  | f9 | Save your local modifications to a new stash entry and roll them back to HEAD (in the working tree and in the index). The <message> part is optional and gives the description along with the stashed state. | 30% |
| 19 | Les fichiers ignorés par restent pourtant en place ; seule l'option ( ) les prendrait aussi. | `pro-git-remisage` | f23 | Cependant, inclure les fichiers non-suivis dans le remisage n’inclura pas les fichiers explicitement ignorés ; pour ajouter aussi les fichiers ignorés, utilisez --all (ou juste -a). | 33% |
| | |  | f27 | Pour cela, vous devez exécuter la commande git stash apply avec l’option --index pour demander à Git d’essayer de ré-appliquer les modifications de votre index. | 22% |
| 20 | Par défaut, ne garde que les fichiers suivis ou déjà dans la staging area. | `pro-git-remisage` | f21 | Par défaut, git stash ne sauve que les fichiers qui sont déjà suivis ou indexés. | 71% |
| | |  | f20 | Par défaut, les modifications de vos fichiers sont ré-appliquées, mais pas les indexations. | 57% |
| 21 | Git ne peut pas choisir seul : il signale un conflit à résoudre. | `pro-git-remisage` | f5 | Remiser prend l’état en cours de votre répertoire de travail, c’est-à-dire les fichiers modifiés et l’index, et l’enregistre dans la pile des modifications non finies que vous pouvez ré-appliquer à n’importe quel moment. | 14% |
| | |  | f18 | Vous pouvez également exécuter git stash pop pour appliquer et supprimer immédiatement la remise de votre pile. | 14% |
| 22 | Dans ce cas, ne retire pas l'entrée de la pile. | `doc-git-stash` | f25 | Applying the state can fail with conflicts; in this case, it is not removed from the stash list. You need to resolve the conflicts by hand and call git stash drop manually afterwards. | 50% |
| | |  | f9 | Save your local modifications to a new stash entry and roll them back to HEAD (in the working tree and in the index). The <message> part is optional and gives the description along with the stashed state. | 25% |
| 23 | Puis marque le fichier comme résolu et supprime toi-même l'entrée, que a gardée : Ici, Koffi garde 1 600 FCFA, le prix du dernier commit : n'affiche plus rien. | `doc-git-stash` | f14 | Like pop, but do not remove the state from the stash list. | 10% |
| | |  | f6 | Use git stash when you want to record the current state of the working directory and the index, but want to go back to a clean working directory. The command saves your local modifications away and reverts the working d… | 5% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
