# Tableau des faits — branches-distantes

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Les serveurs qui publient des dépôts utilisent en général ce genre de dépôt. | `doc-gitglossary` | f42 | A bare repository is normally an appropriately named directory with a .git suffix that does not have a locally checked-out copy of any of the files under revision control. | 57% |
| | |  | f43 | Usually publishers of public repositories make bare repositories available. | 43% |
| 2 | en crée un. | `doc-git-init` | f41 | Create a bare repository. If GIT_DIR environment is not set, it is set to the current working directory. | 100% |
| 3 | Ce nom n'a rien de spécial : c'est celui que choisit par défaut. | `pro-git-suivi` | f18 | origin est le nom utilisé par défaut pour un dépôt distant lorsque vous lancez git clone. | 75% |
| | |  | f9 | Si vous vous trouvez sur une branche de suivi et que vous tapez git push, Git sélectionne automatiquement le serveur vers lequel pousser vos modifications. | 12% |
| 4 | Son nom a la forme : , . | `pro-git-suivi` | f3 | Elles prennent la forme de (distant)/(branche). | 50% |
| | |  | f18 | origin est le nom utilisé par défaut pour un dépôt distant lorsque vous lancez git clone. | 50% |
| 5 | Elle te dit où était sur le dépôt distant la dernière fois que ton dépôt lui a parlé. | `pro-git-suivi` | f2 | Les branches de suivi à distance agissent comme des marques-pages pour vous indiquer l’état des branches sur votre dépôt distant lors de votre dernière connexion. | 38% |
| | |  | f4 | Tant que vous restez sans contact avec votre serveur distant, votre pointeur vers origin/master n’avance pas. | 25% |
| 6 | Tant que ton dépôt ne contacte pas le serveur, ne bouge pas. | `pro-git-suivi` | f4 | Tant que vous restez sans contact avec votre serveur distant, votre pointeur vers origin/master n’avance pas. | 80% |
| | |  | f11 | Il est important de noter que ces nombres se basent uniquement sur l’état de votre branche distante la dernière fois qu’elle a été synchronisée depuis le serveur. | 40% |
| 7 | On n'y fait pas non plus de commit. | `doc-gitglossary` | f44 | A remote-tracking branch should not contain direct modifications or have local commits made to it. | 75% |
| | |  | f42 | A bare repository is normally an appropriately named directory with a .git suffix that does not have a locally checked-out copy of any of the files under revision control. | 0% |
| 8 | Puis il déplace tes branches de suivi à distance. | `doc-git-fetch` | f19 | Fetch branches and/or tags (collectively, "refs") from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated | 60% |
| | |  | f20 | Before fetching, remove any remote-tracking references that no longer exist on the remote. | 60% |
| 9 | Il ne fusionne rien dans tes branches, et ne touche pas à ton dossier de travail. | `github-recuperer` | f46 | Fetching from a repository grabs all the new remote-tracking branches and tags without merging those changes into your own branches. | 17% |
| | |  | f48 | Because pull performs a merge on the retrieved changes, you should ensure that your local work is committed before running the pull command. | 17% |
| 10 | Il ne fusionne rien dans tes branches, et ne touche pas à ton dossier de travail. | `pro-git-suivi` | f13 | Bien que la commande git fetch récupère l’ensemble des changements présents sur serveur et qui n’ont pas déjà été rapatriés localement, elle ne modifie en rien votre répertoire de travail. | 33% |
| | |  | f1 | Ce sont des branches locales qu’on ne peut pas modifier ; elles sont modifiées automatiquement pour vous lors de communications réseau. | 17% |
| 11 | Sans argument, il parle au remote de ta branche, ici . | `doc-git-fetch` | f22 | It’s the default for git pull or git fetch with no arguments. | 40% |
| | |  | f24 | The upstream is stored in .git/config, in the "remote" and "merge" fields. | 40% |
| 12 | Puis il intègre la branche suivie dans ta branche courante. | `doc-git-pull` | f29 | if you run git pull with no arguments this defaults to the upstream for the current branch. Then it integrates that branch into the current branch. | 60% |
| | |  | f50 | git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. This is the default. | 20% |
| 13 | La documentation de GitHub le décrit comme un raccourci pour puis . | `github-recuperer` | f47 | git pull is a convenient shortcut for completing both git fetch and git mergein the same command | 33% |
| | |  | f48 | Because pull performs a merge on the retrieved changes, you should ensure that your local work is committed before running the pull command. | 33% |
| 14 | Pro Git préfère en général les deux commandes séparées, car peut surprendre. | `pro-git-suivi` | f15 | Il est généralement préférable de simplement utiliser les commandes fetch et merge explicitement plutôt que de laisser faire la magie de git pull qui peut s’avérer source de confusion. | 40% |
| | |  | f1 | Ce sont des branches locales qu’on ne peut pas modifier ; elles sont modifiées automatiquement pour vous lors de communications réseau. | 20% |
| 15 | Avant un , fais d'abord un commit de ton travail en cours. | `github-recuperer` | f48 | Because pull performs a merge on the retrieved changes, you should ensure that your local work is committed before running the pull command. | 50% |
| | |  | f46 | Fetching from a repository grabs all the new remote-tracking branches and tags without merging those changes into your own branches. | 0% |
| 16 | Le nom dit seulement quelle est la branche par défaut du dépôt distant ; tu peux l'ignorer. | `doc-git-remote` | f40 | Set or delete the default branch (i.e. the target of the symbolic-ref refs/remotes/<name>/HEAD) for the named remote. Having a default branch for a remote is not required | 30% |
| 17 | Cette branche suivie est sa **branche amont** (*upstream branch*). | `pro-git-suivi` | f8 | L’extraction d’une branche locale à partir d’une branche distante crée automatiquement ce qu’on appelle une "branche de suivi" (tracking branch) et la branche qu’elle suit est appelée "branche amont" (upstream branch). | 80% |
| | |  | f10 | Celle-ci va lister l’ensemble de vos branches locales avec quelques informations supplémentaires, y compris quelle est la branche suivie et si votre branche locale est devant, derrière ou les deux à la fois. | 60% |
| 18 | C'est elle que fusionne par défaut. | `doc-gitglossary` | f45 | The default branch that is merged into the branch in question (or the branch in question is rebased onto). | 33% |
| | |  | f42 | A bare repository is normally an appropriately named directory with a .git suffix that does not have a locally checked-out copy of any of the files under revision control. | 0% |
| 19 | Grâce à elle, et sans argument savent où aller. | `pro-git-suivi` | f1 | Ce sont des branches locales qu’on ne peut pas modifier ; elles sont modifiées automatiquement pour vous lors de communications réseau. | 0% |
| | |  | f2 | Les branches de suivi à distance agissent comme des marques-pages pour vous indiquer l’état des branches sur votre dépôt distant lors de votre dernière connexion. | 0% |
| 20 | le fait pour la branche par défaut. | `doc-git-fetch` | f22 | It’s the default for git pull or git fetch with no arguments. | 67% |
| | |  | f25 | When you clone a repository, Git will automatically set the upstream for the default branch. | 67% |
| 21 | Git range ce lien dans le fichier du dépôt. | `doc-git-fetch` | f19 | Fetch branches and/or tags (collectively, "refs") from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated | 40% |
| | |  | f20 | Before fetching, remove any remote-tracking references that no longer exist on the remote. | 40% |
| 22 | compare ta branche à sa branche amont, et compte les commits de chaque côté. | `doc-git-fetch` | f23 | Various commands, including git checkout and git status, will show you how many commits have been added to your current branch and the upstream since you forked from it | 43% |
| | |  | f22 | It’s the default for git pull or git fetch with no arguments. | 29% |
| 23 | Il montre aussi le nom de la branche amont. | `doc-git-branch` | f37 | show sha1 and commit subject line for each head, along with relationship to upstream branch (if any). If given twice, print the path of the linked worktree (if any) and the name of the upstream branch, as well | 80% |
| | |  | f35 | List or delete (if used with -d) the remote-tracking branches. | 0% |
| 24 | Pour des nombres à jour, fais d'abord un . | `pro-git-suivi` | f12 | Si vous voulez mettre complètement à jour ces nombres, vous devez préalablement synchroniser (fetch) toutes vos branches distantes depuis les serveurs. | 75% |
| | |  | f5 | y récupère toutes les nouvelles données et met à jour votre base de donnée locale en déplaçant votre pointeur origin/master vers une nouvelle position, plus à jour. | 25% |
| 25 | Git ne les envoie pas seul : tu pousses celles que tu veux partager. | `pro-git-suivi` | f6 | Vos branches locales ne sont pas automatiquement synchronisées sur les serveurs distants — vous devez pousser explicitement les branches que vous souhaitez partager. | 29% |
| | |  | f9 | Si vous vous trouvez sur une branche de suivi et que vous tapez git push, Git sélectionne automatiquement le serveur vers lequel pousser vos modifications. | 29% |
| 26 | Le lui donne aussi une branche amont, que sans argument utilisera ensuite. | `doc-git-push` | f30 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 50% |
| | |  | f32 | git push may fail if you haven’t set an upstream for the current branch, depending on what push.default is set to. | 25% |
| 27 | Mais il n'a pas encore de branche locale où faire ses commits. | `pro-git-suivi` | f7 | Il est important de noter que lorsque vous récupérez une nouvelle branche depuis un serveur distant, vous ne créez pas automatiquement une copie locale éditable. | 29% |
| | |  | f8 | L’extraction d’une branche locale à partir d’une branche distante crée automatiquement ce qu’on appelle une "branche de suivi" (tracking branch) et la branche qu’elle suit est appelée "branche amont" (upstream branch). | 29% |
| 28 | Alors il crée la branche locale depuis , avec cette branche amont. | `doc-git-switch` | f38 | If <branch> is not found but there does exist a tracking branch in exactly one remote (call it <remote>) with a matching name, treat as equivalent to | 17% |
| | |  | f39 | --guess is the default behavior. Use --no-guess to disable it. | 0% |
| 29 | C'est le comportement par défaut. | `doc-git-switch` | f39 | --guess is the default behavior. Use --no-guess to disable it. | 67% |
| | |  | f38 | If <branch> is not found but there does exist a tracking branch in exactly one remote (call it <remote>) with a matching name, treat as equivalent to | 0% |
| 30 | montre à la fois tes branches et celles-là. | `doc-git-branch` | f35 | List or delete (if used with -d) the remote-tracking branches. | 25% |
| | |  | f36 | List both remote-tracking branches and local branches. | 25% |
| 31 | Aïcha crée sa branche et la pousse avec une branche amont : Les trois dernières lignes de la sortie (relevé du 26 décembre 2026) : Le marque une branche nouvelle sur le dépôt distant. | `doc-git-push` | f34 | for a successfully pushed new ref; | 19% |
| | |  | f30 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 12% |
| 32 | supprime la branche sur le dépôt distant. | `doc-git-push` | f31 | All listed refs are deleted from the remote repository. This is the same as prefixing all refs with a colon. | 75% |
| | |  | f30 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 25% |
| 33 | Seule l'étiquette part, sur le serveur. | `pro-git-suivi` | f4 | Tant que vous restez sans contact avec votre serveur distant, votre pointeur vers origin/master n’avance pas. | 25% |
| | |  | f5 | y récupère toutes les nouvelles données et met à jour votre base de donnée locale en déplaçant votre pointeur origin/master vers une nouvelle position, plus à jour. | 25% |
| 34 | Dans la documentation de GitHub, tu verras une autre écriture, , qui fait la même chose. | `github-pousser` | f49 | Because of this, git push deletes the branch on the remote repository. | 25% |
| 35 | Par défaut, Git garde ses données, même les étiquettes de branches supprimées sur le dépôt distant. | `doc-git-fetch` | f21 | Git has a default disposition of keeping data unless it’s explicitly thrown away; this extends to holding onto local references to branches on remotes that have themselves deleted those branches. | 80% |
| | |  | f20 | Before fetching, remove any remote-tracking references that no longer exist on the remote. | 40% |
| 36 | retire, avant de récupérer, les branches de suivi à distance qui n'existent plus là-bas. | `doc-git-fetch` | f20 | Before fetching, remove any remote-tracking references that no longer exist on the remote. | 88% |
| | |  | f19 | Fetch branches and/or tags (collectively, "refs") from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated | 38% |
| 37 | Le marque une branche supprimée sur le dépôt distant. | `doc-git-push` | f31 | All listed refs are deleted from the remote repository. This is the same as prefixing all refs with a colon. | 40% |
| | |  | f33 | for a successfully deleted ref; | 40% |
| 38 | Avec le réglage par défaut, sans argument ne sait pas où envoyer cette branche, et il s'arrête. | `doc-git-push` | f30 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 29% |
| | |  | f32 | git push may fail if you haven’t set an upstream for the current branch, depending on what push.default is set to. | 29% |
| 39 | Si tu as réglé à la leçon précédente, un simple fusionne. | `doc-git-pull` | f28 | First, git pull runs git fetch with the same arguments (excluding merge options) to fetch remote branch(es). | 0% |
| | |  | f29 | if you run git pull with no arguments this defaults to the upstream for the current branch. Then it integrates that branch into the current branch. | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
