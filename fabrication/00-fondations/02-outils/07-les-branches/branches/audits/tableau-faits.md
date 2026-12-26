# Tableau des faits — branches

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Créer une branche, c'est s'écarter de la ligne principale du projet pour continuer à travailler sans la toucher. | `pro-git-branches-bref` | f1 | Créer une branche signifie diverger de la ligne principale de développement et continuer à travailler sans impacter cette ligne. | 90% |
| | |  | f18 | C'est une différence de taille avec la manière dont la plupart des VCS gèrent les branches, qui implique de copier tous les fichiers du projet dans un second répertoire. Cela peut durer plusieurs secondes ou même quelqu… | 40% |
| 2 | L'historique forme donc une chaîne de commits, du plus ancien au plus récent. | `pro-git-branches-bref` | f10 | Autrement dit, par défaut, git log ne montre que l'historique des commits sous la branche qui est extraite. | 29% |
| | |  | f15 | La commande git log --oneline --decorate --graph --all va afficher l'historique de vos commits, affichant les endroits où sont positionnés vos pointeurs de branche ainsi que la manière dont votre historique a divergé. | 29% |
| 3 | Ce fichier contient seulement les 40 caractères du hash du commit visé. | `pro-git-branches-bref` | f17 | Parce qu'une branche Git n'est en fait qu'un simple fichier contenant les 40 caractères de l'empreinte SHA-1 du commit sur lequel elle pointe, les branches ne coûtent quasiment rien à créer et à détruire. | 57% |
| | |  | f2 | Une branche dans Git est simplement un pointeur léger et déplaçable vers un de ces commits. | 14% |
| 4 | Selon la taille du projet, cela peut durer plusieurs secondes, voire quelques minutes ; avec Git, c'est instantané. | `pro-git-branches-bref` | f18 | C'est une différence de taille avec la manière dont la plupart des VCS gèrent les branches, qui implique de copier tous les fichiers du projet dans un second répertoire. Cela peut durer plusieurs secondes ou même quelqu… | 93% |
| | |  | f5 | Vous utilisez pour cela la commande git branch : $ git branch testing Cela crée un nouveau pointeur vers le commit courant. | 14% |
| 5 | Elle est identique aux autres branches : elle existe seulement parce que crée une branche par défaut. | `pro-git-branches-bref` | f4 | La branche master n'est pas une branche spéciale. Elle est identique à toutes les autres branches. La seule raison pour laquelle chaque dépôt en a une est que la commande git init la crée par défaut | 100% |
| | |  | f10 | Autrement dit, par défaut, git log ne montre que l'historique des commits sous la branche qui est extraite. | 33% |
| 6 | Plus précisément, HEAD pointe vers la branche locale où tu te trouves. | `pro-git-branches-bref` | f6 | Il conserve à cet effet un pointeur spécial appelé HEAD. Vous remarquez que sous cette appellation se cache un concept très différent de celui utilisé dans les autres VCS tels que Subversion ou CVS. Dans Git, il s'agit … | 57% |
| | |  | f8 | Basculons sur la nouvelle branche testing : $ git checkout testing Cela déplace HEAD pour le faire pointer vers la branche testing. | 57% |
| 7 | Une étoile marque la branche courante, celle où se trouve HEAD. | `pro-git-gestion-branches` | f21 | Notez le caractère * qui préfixe la branche master : il indique la branche courante (c'est-à-dire la branche sur laquelle le pointeur HEAD se situe). | 86% |
| | |  | f22 | Ceci signifie que si, dans cette situation, vous validez des modifications (grâce à git commit), le pointeur de la branche master sera mis à jour pour inclure vos modifications. | 29% |
| 8 | Dans ton terminal, cette ligne apparaît aussi en vert. | `git-branch-doc` | f30 | If --list is given, or if there are no non-option arguments, existing branches are listed; the current branch will be highlighted in green and marked with an asterisk. | 20% |
| | |  | f29 | git-branch - List, create, or delete branches | 0% |
| 9 | ### Créer une branche et changer de branche Trois commandes suffisent pour commencer : - crée un nouveau pointeur vers le commit courant. | `pro-git-branches-bref` | f5 | Vous utilisez pour cela la commande git branch : $ git branch testing Cela crée un nouveau pointeur vers le commit courant. | 46% |
| | |  | f3 | Au fur et à mesure des validations, la branche master pointe vers le dernier des commits réalisés. À chaque validation, le pointeur de la branche master avance automatiquement. | 38% |
| 10 | Attention : elle ne te fait pas basculer dessus, et tu restes sur . | `git-branch-doc` | f31 | Note that this will create the new branch, but it will not switch the working tree to it; use git switch <new-branch> to switch to the new branch. | 20% |
| | |  | f29 | git-branch - List, create, or delete branches | 0% |
| 11 | Git déplace HEAD vers elle. | `pro-git-branches-bref` | f8 | Basculons sur la nouvelle branche testing : $ git checkout testing Cela déplace HEAD pour le faire pointer vers la branche testing. | 100% |
| | |  | f2 | Une branche dans Git est simplement un pointeur léger et déplaçable vers un de ces commits. | 50% |
| 12 | Tes prochains commits s'ajouteront au bout de cette branche. | `git-switch-doc` | f37 | Switch to a specified branch. The working tree and the index are updated to match the branch. All new commits will be added to the tip of this branch. | 60% |
| | |  | f38 | Switching branches does not require a clean index and working tree (i.e. no differences compared to HEAD). The operation is aborted however if the operation leads to loss of local changes, unless told otherwise with --d… | 20% |
| 13 | Le vient de *create* (créer), et marche aussi. | `pro-git-branches-bref` | f20 | Depuis Git version 2.23, on peut utiliser git switch au lieu de git checkout pour : basculer sur une branche existante : git switch testing-branch, créer une branche et basculer dessus ; git switch -c nouvelle-branche; … | 60% |
| | |  | f1 | Créer une branche signifie diverger de la ligne principale de développement et continuer à travailler sans impacter cette ligne. | 20% |
| 14 | On s'en sert pour passer vite d'une branche à l'autre, ou pour annuler un changement de branche fait par erreur. | `git-switch-doc` | f40 | You may also specify - which is synonymous to @{-1}. This is often used to switch quickly between two branches, or to undo a branch switch by mistake. | 100% |
| | |  | f37 | Switch to a specified branch. The working tree and the index are updated to match the branch. All new commits will be added to the tip of this branch. | 9% |
| 15 | Par défaut, refuse de modifier une branche qui existe déjà. | `git-branch-doc` | f36 | Without -f, git branch refuses to change an existing branch. | 83% |
| | |  | f32 | With a -m or -M option, <old-branch> will be renamed to <new-branch>. If <old-branch> had a corresponding reflog, it is renamed to match <new-branch>, and a reflog entry is created to remember the branch renaming. If <n… | 50% |
| 16 | crée une branche et bascule dessus, comme . | `git-checkout-doc` | f41 | git-checkout - Switch branches or restore working tree files | 20% |
| | |  | f42 | $ git checkout -b foo # or "git switch -c foo" (1) | 20% |
| 17 | Git 2.23 a donc séparé ces deux rôles entre et . | `git-relnotes-2-23` | f50 | Two new commands "git switch" and "git restore" are introduced to split "checking out a branch to work on advancing its history" and "checking out paths out of the index and/or a tree-ish to work on advancing the curren… | 17% |
| 18 | Quand tu fais un commit, Git met à jour le pointeur de la branche courante. | `pro-git-gestion-branches` | f22 | Ceci signifie que si, dans cette situation, vous validez des modifications (grâce à git commit), le pointeur de la branche master sera mis à jour pour inclure vos modifications. | 78% |
| | |  | f21 | Notez le caractère * qui préfixe la branche master : il indique la branche courante (c'est-à-dire la branche sur laquelle le pointeur HEAD se situe). | 44% |
| 19 | Les autres branches restent sur leur commit. | `pro-git-branches-bref` | f4 | La branche master n'est pas une branche spéciale. Elle est identique à toutes les autres branches. La seule raison pour laquelle chaque dépôt en a une est que la commande git init la crée par défaut | 40% |
| | |  | f17 | Parce qu'une branche Git n'est en fait qu'un simple fichier contenant les 40 caractères de l'empreinte SHA-1 du commit sur lequel elle pointe, les branches ne coûtent quasiment rien à créer et à détruire. | 40% |
| 20 | Pour voir l'historique d'une seule autre branche, donne son nom : . | `pro-git-branches-bref` | f45 | Pour montrer l'historique des commites de la branche désirée, vous devez la spécifier explicitement : git log testing. | 88% |
| | |  | f4 | La branche master n'est pas une branche spéciale. Elle est identique à toutes les autres branches. La seule raison pour laquelle chaque dépôt en a une est que la commande git init la crée par défaut | 25% |
| 21 | Elle affiche les commits, la position de chaque branche et l'endroit où l'historique se sépare. | `pro-git-branches-bref` | f10 | Autrement dit, par défaut, git log ne montre que l'historique des commits sous la branche qui est extraite. | 50% |
| | |  | f15 | La commande git log --oneline --decorate --graph --all va afficher l'historique de vos commits, affichant les endroits où sont positionnés vos pointeurs de branche ainsi que la manière dont votre historique a divergé. | 50% |
| 22 | L'option le demande toujours, même quand la sortie part dans un fichier ou dans un pipe. | `git-log-doc` | f47 | if the output is going to a terminal, the ref names are shown as if short were given, otherwise no ref names are shown. The option --decorate is short-hand for --decorate=short. Default to configuration value of log.dec… | 44% |
| | |  | f48 | origin..HEAD specifies all the commits reachable from the current commit (i.e. HEAD), but not from origin. | 0% |
| 23 | Quand tu reviens sur , Git remet les fichiers du dossier dans l'état du commit pointé par . | `pro-git-branches-bref` | f12 | Elle a remis le pointeur HEAD sur la branche master et elle a replacé les fichiers de votre répertoire de travail dans l'état du snapshot pointé par master. | 67% |
| | |  | f13 | Il est important de noter que lorsque vous changez de branche avec Git, les fichiers de votre répertoire de travail sont modifiés. | 33% |
| 24 | Mais Git annule le changement de branche si tu risques de perdre ces modifications locales. | `git-switch-doc` | f38 | Switching branches does not require a clean index and working tree (i.e. no differences compared to HEAD). The operation is aborted however if the operation leads to loss of local changes, unless told otherwise with --d… | 56% |
| | |  | f40 | You may also specify - which is synonymous to @{-1}. This is often used to switch quickly between two branches, or to undo a branch switch by mistake. | 33% |
| 25 | Autrement dit, Git refuse de basculer quand il ne peut pas le faire proprement. | `pro-git-branches-bref` | f13 | Il est important de noter que lorsque vous changez de branche avec Git, les fichiers de votre répertoire de travail sont modifiés. | 56% |
| | |  | f8 | Basculons sur la nouvelle branche testing : $ git checkout testing Cela déplace HEAD pour le faire pointer vers la branche testing. | 33% |
| 26 | Si le nouveau nom existe déjà, Git refuse, sauf avec , qui force. | `git-branch-doc` | f32 | With a -m or -M option, <old-branch> will be renamed to <new-branch>. If <old-branch> had a corresponding reflog, it is renamed to match <new-branch>, and a reflog entry is created to remember the branch renaming. If <n… | 62% |
| | |  | f36 | Without -f, git branch refuses to change an existing branch. | 50% |
| 27 | Quand tu partageras ton dépôt en ligne (chapitre 9), ne renomme pas une branche que d'autres utilisent encore. | `pro-git-gestion-branches` | f27 | Ne renommez pas les branches qui sont encore utilisées par d'autres collaborateurs. | 30% |
| | |  | f23 | Comme elle contient des modifications qui n'ont pas encore été intégrées, essayer de les supprimer par la commande git branch -d se solde par un échec : | 20% |
| 28 | Dans ce cas, « ailleurs » veut dire : dans la branche courante, HEAD. | `git-branch-doc` | f30 | If --list is given, or if there are no non-option arguments, existing branches are listed; the current branch will be highlighted in green and marked with an asterisk. | 29% |
| | |  | f31 | Note that this will create the new branch, but it will not switch the working tree to it; use git switch <new-branch> to switch to the new branch. | 29% |
| 29 | Une branche dont le travail est déjà intégré peut en général être supprimée sans risque. | `pro-git-gestion-branches` | f26 | peuvent généralement être effacées sans risque au moyen de git branch -d puisque vous avez déjà intégré leurs modifications dans une autre branche et ne risquez donc pas de perdre quoi que ce soit. | 80% |
| | |  | f25 | Si vous souhaitez réellement supprimer cette branche et perdre ainsi le travail réalisé, vous pouvez tout de même forcer la suppression avec l'option -D, comme l'indique le message. | 20% |
| 30 | Si la branche contient des commits intégrés nulle part, échoue. | `pro-git-gestion-branches` | f23 | Comme elle contient des modifications qui n'ont pas encore été intégrées, essayer de les supprimer par la commande git branch -d se solde par un échec : | 43% |
| | |  | f21 | Notez le caractère * qui préfixe la branche master : il indique la branche courante (c'est-à-dire la branche sur laquelle le pointeur HEAD se situe). | 14% |
| 31 | L'option force la suppression, quel que soit l'état de la branche. | `git-branch-doc` | f35 | In combination with -d (or --delete), allow deleting the branch irrespective of its merged status, or whether it even points to a valid commit. | 57% |
| | |  | f32 | With a -m or -M option, <old-branch> will be renamed to <new-branch>. If <old-branch> had a corresponding reflog, it is renamed to match <new-branch>, and a reflog entry is created to remember the branch renaming. If <n… | 29% |
| 32 | Tant que tu l'as sous les yeux, recrée la branche sur ce commit. | `git-branch-doc` | f35 | In combination with -d (or --delete), allow deleting the branch irrespective of its merged status, or whether it even points to a valid commit. | 29% |
| | |  | f49 | The command's second form creates a new branch head named <branch-name> which points to the current HEAD, or <start-point> if given. | 29% |
| 33 | Les deux points veulent dire : les commits de la branche qui ne sont pas dans . | `git-log-doc` | f48 | origin..HEAD specifies all the commits reachable from the current commit (i.e. HEAD), but not from origin. | 17% |
| | |  | f47 | if the output is going to a terminal, the ref names are shown as if short were given, otherwise no ref names are shown. The option --decorate is short-hand for --decorate=short. Default to configuration value of log.dec… | 0% |
| 34 | Sans , ne crée pas de branche. | `git-switch-doc` | f39 | Create a new branch named <new-branch> starting at <start-point> before switching to the branch. This is the transactional equivalent of | 100% |
| | |  | f37 | Switch to a specified branch. The working tree and the index are updated to match the branch. All new commits will be added to the tip of this branch. | 50% |
| 35 | Basculer écraserait la modification de Koffi, alors Git annule le changement de branche. | `git-switch-doc` | f40 | You may also specify - which is synonymous to @{-1}. This is often used to switch quickly between two branches, or to undo a branch switch by mistake. | 33% |
| | |  | f37 | Switch to a specified branch. The working tree and the index are updated to match the branch. All new commits will be added to the tip of this branch. | 22% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
