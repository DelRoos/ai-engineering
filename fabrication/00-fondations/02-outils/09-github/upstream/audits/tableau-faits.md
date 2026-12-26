# Tableau des faits — upstream

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Il a ses propres réglages, mais il reste relié à ce dépôt de départ. | `gh-forks` | f1 | Forks are repositories that start as copies of another repository, called the upstream repository. A fork has its own settings and permissions but stays connected to the upstream repository. | 86% |
| 2 | Relié, car GitHub connaît le lien : c'est lui qui permet la pull request. | `gh-glossary` | f32 | You can also open a pull request in the upstream repository and keep your fork synced with the latest changes since both repositories are still connected. | 50% |
| | |  | f29 | When talking about a branch or a fork, the primary branch on the original repository is often referred to as the "upstream", since that is the main place that other changes will come in from. | 20% |
| 3 | GitHub ne la met jamais à jour tout seul : c'est à toi de le faire. | `pro-git-contribution` | f3 | Mais votre dépôt GitHub ne sera jamais mis à jour automatiquement par GitHub ; c’est quelque chose que vous devez faire vous-même. | 78% |
| | |  | f27 | Vous devrez donc prendre garde à ne jamais faire de commit directement sur master, puisque cette branche appartient effectivement au dépôt en amont. | 22% |
| 4 | C'est un message comme « This branch is 5 commits behind progit:master ». | `pro-git-contribution` | f4 | En particulier, lorsque le dépôt original a de nouveaux commits, GitHub vous en informe avec un message comme : | 62% |
| | |  | f3 | Mais votre dépôt GitHub ne sera jamais mis à jour automatiquement par GitHub ; c’est quelque chose que vous devez faire vous-même. | 12% |
| 5 | Si tu te sers de ton fork pour proposer des changements, la doc de GitHub conseille de le synchroniser régulièrement. | `gh-fork-repo` | f5 | You might fork a project to propose changes to the upstream repository. In this case, it's good practice to sync your fork with the upstream repository regularly. | 56% |
| | |  | f7 | To verify the new upstream repository you specified for your fork, type git remote -v again. You should see the URL for your fork as origin and the URL for the upstream repository as upstream. | 11% |
| 6 | Or, sans nom de remote, va vers , sauf si ta branche suit la branche d'un autre remote. | `doc-git-fetch` | f14 | When no remote is specified, by default the origin remote will be used, unless there’s an upstream branch configured for the current branch. | 50% |
| | |  | f13 | Fetch branches and/or tags (collectively, "refs") from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated | 12% |
| 7 | La doc de GitHub fait ajouter un remote nommé , qui pointe vers le dépôt d'origine. | `gh-remote-fork` | f6 | Add a new remote named upstream that points to the original repository. | 100% |
| 8 | Pour récupérer à un endroit et pousser à un autre, prends deux remotes séparés. | `doc-git-remote` | f11 | If you are trying to fetch from one place (e.g. your upstream) and push to another (e.g. your publishing repository), use two separate remotes. | 88% |
| | |  | f31 | Set or delete the default branch (i.e. the target of the symbolic-ref refs/remotes/<name>/HEAD) for the named remote. | 12% |
| 9 | Pour un fork, le dépôt **upstream** est le dépôt d'origine : c'est de là que viennent les changements des autres. | `gh-glossary` | f29 | When talking about a branch or a fork, the primary branch on the original repository is often referred to as the "upstream", since that is the main place that other changes will come in from. | 100% |
| | |  | f32 | You can also open a pull request in the upstream repository and keep your fork synced with the latest changes since both repositories are still connected. | 38% |
| 10 | Pro Git en français parle du « dépôt en amont ». | `pro-git-contribution` | f27 | Vous devrez donc prendre garde à ne jamais faire de commit directement sur master, puisque cette branche appartient effectivement au dépôt en amont. | 67% |
| | |  | f2 | Une fois que vous avez dupliqué un dépôt GitHub, votre dépôt (votre « copie ») existe indépendamment de l’original. | 50% |
| 11 | La branche amont d'une branche, en anglais *upstream branch*, est la branche qu'elle fusionne par défaut. | `doc-gitglossary` | f30 | The default branch that is merged into the branch in question (or the branch in question is rebased onto). It is configured via branch.<name>.remote and branch.<name>.merge. | 67% |
| 12 | télécharge les commits de Koffi et les range dans . | `gh-sync` | f15 | Fetch the branches and their respective commits from the upstream repository. Commits to BRANCH-NAME will be stored in the local branch upstream/BRANCH-NAME. | 25% |
| | |  | f18 | If your local branch didn't have any unique commits, Git will perform a fast-forward. | 25% |
| 13 | Si ton n'a aucun commit à lui, Git fait un fast-forward : le pointeur avance, sans merge commit. | `gh-sync` | f18 | If your local branch didn't have any unique commits, Git will perform a fast-forward. | 64% |
| | |  | f35 | $ git merge upstream/main | 27% |
| 14 | La doc de GitHub fait taper , sans option. | `gh-sync` | f35 | $ git merge upstream/main | 100% |
| | |  | f18 | If your local branch didn't have any unique commits, Git will perform a fast-forward. | 20% |
| 15 | Avec elle, Git fait le fast-forward quand c'est possible ; sinon, il refuse et sort avec un code non nul. | `doc-git-merge` | f20 | With --ff-only, resolve the merge as a fast-forward when possible. When not possible, refuse to merge and exit with a non-zero status. | 92% |
| 16 | Pour mettre à jour ton fork sur GitHub, il faut pousser : . | `gh-sync` | f21 | Syncing your fork only updates your local copy of the repository. To update your fork on GitHub.com, you must push your changes. | 100% |
| | |  | f16 | Before you can sync your fork with an upstream repository, you must configure a remote that points to the upstream repository in Git. | 33% |
| 17 | Le second montre aussi , avec l'adresse du dépôt de Koffi. | `gh-fork-repo` | f7 | To verify the new upstream repository you specified for your fork, type git remote -v again. You should see the URL for your fork as origin and the URL for the upstream repository as upstream. | 33% |
| | |  | f5 | You might fork a project to propose changes to the upstream repository. In this case, it's good practice to sync your fork with the upstream repository regularly. | 17% |
| 18 | La mention désigne la branche par défaut du remote , ici . | `doc-git-remote` | f31 | Set or delete the default branch (i.e. the target of the symbolic-ref refs/remotes/<name>/HEAD) for the named remote. | 50% |
| | |  | f10 | Add a remote named <name> for the repository at <URL>. The command git fetch <name> can then be used to create and update remote-tracking branches <name>/<branch>. | 33% |
| 19 | Par défaut, la crée si elle manque, comme dans la leçon « Les branches distantes ». | `doc-git-config` | f33 | The default value is "create", which will create remotes/<name>/HEAD if it exists on the remote, but not locally; this will not touch an already existing local reference. | 29% |
| 20 | Voici les étapes (interface décrite d'après la documentation de GitHub, décembre 2026) : 1. | `gh-sync` | f21 | Syncing your fork only updates your local copy of the repository. To update your fork on GitHub.com, you must push your changes. | 11% |
| | |  | f23 | On GitHub, navigate to the main page of the forked repository that you want to sync with the upstream repository. | 11% |
| 21 | Elle refuse s'il y a un historique local divergent : vois alors l'erreur 2. | `doc-git-pull` | f34 | Only update to the new history if there is no divergent local history. This is the default when no method for reconciling divergent histories is provided (via the --rebase flags). | 38% |
| 22 | Elle appartient en fait au dépôt en amont. | `pro-git-contribution` | f27 | Vous devrez donc prendre garde à ne jamais faire de commit directement sur master, puisque cette branche appartient effectivement au dépôt en amont. | 100% |
| | |  | f2 | Une fois que vous avez dupliqué un dépôt GitHub, votre dépôt (votre « copie ») existe indépendamment de l’original. | 50% |
| 23 | Pro Git cite deux façons : la rebaser, ou fusionner la branche cible dans ta branche. | `pro-git-contribution` | f28 | Vous pouvez soit rebaser votre branche sur le sommet de la branche cible (normalement, la branche master du dépôt que vous avez dupliqué), soit fusionner la branche cible dans votre branche. | 67% |
| | |  | f27 | Vous devrez donc prendre garde à ne jamais faire de commit directement sur master, puisque cette branche appartient effectivement au dépôt en amont. | 33% |
| 24 | Puis répond (sortie relevée le 26 décembre 2026) : **Cause :** Sans nom, est allé vers , le fork, qui n'avait rien de neuf. | `doc-git-fetch` | f14 | When no remote is specified, by default the origin remote will be used, unless there’s an upstream branch configured for the current branch. | 7% |
| | |  | f13 | Fetch branches and/or tags (collectively, "refs") from one or more other repositories, along with the objects necessary to complete their histories. Remote-tracking branches are updated | 0% |
| 25 | Un fast-forward est impossible, alors refuse et sort avec le code 128, non nul. | `doc-git-merge` | f20 | With --ff-only, resolve the merge as a fast-forward when possible. When not possible, refuse to merge and exit with a non-zero status. | 60% |
| 26 | Git répond alors , avec le code de sortie 3. | `doc-git-remote` | f12 | When the remote already exists, the exit status is 3. | 60% |
| | |  | f10 | Add a remote named <name> for the repository at <URL>. The command git fetch <name> can then be used to create and update remote-tracking branches <name>/<branch>. | 20% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
