# Tableau des faits — github

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Un dépôt distant et son nom court Un dépôt distant est une autre copie de ton projet, hébergée ailleurs, sur Internet ou sur un réseau. | `pro-git-distants` | f1 | Les dépôts distants sont des versions de votre projet qui sont hébergées sur Internet ou le réseau d’entreprise. | 27% |
| | |  | f47 | Si vous clonez un dépôt, le dépôt distant est automatiquement ajouté sous le nom « origin ». | 27% |
| 2 | Pour joindre ce dépôt, Git a besoin de son adresse, son URL. | `gh-about-remotes` | f4 | Git associates a remote URL with a name, and your default remote is usually called origin. | 33% |
| | |  | f5 | An SSH URL, like git@github.com:user/repo.git | 33% |
| 3 | Le remote principal s'appelle en général . | `gh-about-remotes` | f4 | Git associates a remote URL with a name, and your default remote is usually called origin. | 75% |
| | |  | f3 | A remote URL is Git's fancy way of saying "the place where your code is stored." | 25% |
| 4 | Tu l'as déjà croisé au module 0.0 : crée tout seul le remote . | `pro-git-distants` | f46 | Vous devrez tout d’abord tirer les modifications de l’autre personne et les fusionner avec les vôtres avant de pouvoir pousser. | 12% |
| | |  | f62 | Il est tout à fait possible de travailler avec un dépôt « distant » qui est en fait, sur la même machine. | 12% |
| 5 | Une URL SSH a cette forme : . | `gh-about-remotes` | f5 | An SSH URL, like git@github.com:user/repo.git | 100% |
| | |  | f6 | To use these URLs, you must generate an SSH keypair on your computer and add the public key to your account on GitHub. | 67% |
| 6 | C'est la page « New repository », que le menu du coin en haut à droite propose aussi. | `gh-new-repo` | f8 | In the upper-right corner of any page, select , then click New repository. | 50% |
| | |  | f67 | https://github.com/new?visibility=private creates a repository with private visibility. | 30% |
| 7 | Le nom compte 100 caractères au plus : lettres sans accent, chiffres, point, tiret et tiret bas. | `gh-new-repo` | f9 | The repository name must not exceed 100 characters, and can only contain ASCII letters, digits, and the characters ., -, and _. | 80% |
| | |  | f8 | In the upper-right corner of any page, select , then click New repository. | 0% |
| 8 | Un dépôt « Private » n'est lisible que par toi et les personnes que tu invites. | `gh-about-repos` | f57 | Private repositories are only accessible to you, people you explicitly share access with, and, for organization repositories, certain organization members. | 71% |
| | |  | f56 | Public repositories are accessible to everyone on the internet. | 14% |
| 9 | La doc de GitHub le demande, pour éviter des erreurs et un conflit de fusion. | `gh-local-code` | f12 | To avoid errors, do not initialize the new repository with README, license, or gitignore files. You can add these files after your project has been pushed to GitHub. | 43% |
| | |  | f15 | To verify that you set the remote URL correctly, run the following command. | 29% |
| 10 | La doc de GitHub le demande, pour éviter des erreurs et un conflit de fusion. | `gh-new-repo` | f11 | If you're importing an existing repository to GitHub, don't choose any of these options, as you may introduce a merge conflict. | 43% |
| | |  | f67 | https://github.com/new?visibility=private creates a repository with private visibility. | 14% |
| 11 | Si GitHub te demande un algorithme de hash, garde la valeur par défaut, SHA-1. | `gh-new-repo` | f65 | Choose a hash algorithm. If you're importing a Git repository, select the same algorithm as the source repository. For a new project, use the default SHA-1 or select SHA-256. | 38% |
| | |  | f11 | If you're importing an existing repository to GitHub, don't choose any of these options, as you may introduce a merge conflict. | 12% |
| 12 | Git ne peut pas pousser entre deux dépôts d'algorithmes différents. | `gh-pushing` | f66 | Each repository uses either the SHA-1 or the SHA-256 hash algorithm. Git can't push or fetch between repositories that use different algorithms. | 88% |
| | |  | f60 | If GitHub detects that the commit you're attempting to push contains a supported secret, it blocks the push. | 12% |
| 13 | Clique enfin sur « Create repository ». | `gh-new-repo` | f8 | In the upper-right corner of any page, select , then click New repository. | 50% |
| | |  | f13 | Click Create repository. | 50% |
| 14 | En haut, un bouton copie l'URL du dépôt : copie-la plutôt que de la taper. | `gh-local-code` | f14 | At the top of your repository on GitHub's Quick Setup page, click to copy the remote repository URL. | 57% |
| | |  | f12 | To avoid errors, do not initialize the new repository with README, license, or gitignore files. You can add these files after your project has been pushed to GitHub. | 14% |
| 15 | En haut, un bouton copie l'URL du dépôt : copie-la plutôt que de la taper. | `gh-erreurs-clonage` | f52 | To avoid this error, when cloning, always copy and paste the clone URL from the repository's page. | 43% |
| | |  | f51 | If you see this error when cloning a repository, it means that the repository does not exist or you do not have permission to access it. | 14% |
| 16 | Ainsi, devient . | `gh-remotes` | f48 | This error means you've tried to add a remote with a name that already exists in your local repository. | 0% |
| | |  | f49 | The git remote set-url command changes an existing remote repository URL. | 0% |
| 17 | enregistre le remote avec cette URL. | `doc-git-remote` | f18 | Add a remote named <name> for the repository at <URL>. | 67% |
| | |  | f19 | Be a little more verbose and show remote url after name. | 67% |
| 18 | , que tu as tapé au module 0.0, affiche chaque nom avec son URL, pour vérifier. | `gh-local-code` | f15 | To verify that you set the remote URL correctly, run the following command. | 29% |
| | |  | f14 | At the top of your repository on GitHub's Quick Setup page, click to copy the remote repository URL. | 14% |
| 19 | Ensuite, envoie ta branche vers la branche d' . | `doc-git-push` | f21 | git push origin main will push the local main branch to the main branch on the remote named origin. | 50% |
| | |  | f24 | The default is push.default=simple, which will push to a branch with the same name as the current branch. | 50% |
| 20 | Git envoie seulement les données qui manquent sur GitHub. | `doc-git-push` | f20 | Updates one or more branches, tags, or other references in a remote repository from your local repository, and sends all necessary data that isn’t already on the remote. | 50% |
| | |  | f21 | git push origin main will push the local main branch to the main branch on the remote named origin. | 17% |
| 21 | Grâce à elle, et sans argument savent ensuite où aller. | `doc-git-push` | f22 | The <repository> argument defaults to the upstream for the current branch, or origin if there’s no configured upstream. | 20% |
| | |  | f23 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 20% |
| 22 | Dans la sortie du push, marque une branche nouvelle sur GitHub. | `doc-git-push` | f25 | for a successfully pushed new ref; | 67% |
| | |  | f26 | for a ref that was rejected or failed to push; and | 50% |
| 23 | Si Git répond , GitHub a refusé ta connexion. | `gh-permission-refusee` | f64 | A "Permission denied" error means that the server rejected your connection. | 40% |
| 24 | Change plutôt l'URL avec , ou retire le remote avec . | `doc-git-remote` | f73 | Change URLs for the remote. | 60% |
| | |  | f19 | Be a little more verbose and show remote url after name. | 40% |
| 25 | Sans argument, il pousse la branche courante vers sa branche amont. | `doc-git-push` | f24 | The default is push.default=simple, which will push to a branch with the same name as the current branch. | 67% |
| | |  | f21 | git push origin main will push the local main branch to the main branch on the remote named origin. | 50% |
| 26 | Le clone règle tout seul et la branche amont de . | `doc-git-push` | f33 | When you clone a repository, Git will automatically set the upstream for the default branch. | 50% |
| | |  | f23 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 33% |
| 27 | Il lance d'abord , qui les télécharge, puis il les intègre dans ta branche. | `doc-git-pull` | f36 | if you run git pull with no arguments this defaults to the upstream for the current branch. | 83% |
| | |  | f35 | Integrate changes from a remote repository into the current branch. | 33% |
| 28 | Une collaboratrice a ce droit sur un dépôt personnel. | `gh-permissions` | f70 | Collaborators on a personal repository can pull (read) the contents of the repository and push (write) changes to the repository. | 50% |
| 29 | Sous le nom du dépôt, il ouvre l'onglet « Settings » du dépôt, pas les réglages de son compte. | `gh-collaborateurs` | f74 | Under your repository name, click Settings. | 62% |
| | |  | f54 | In the "Access" section of the sidebar, click Collaborators. | 12% |
| 30 | Le plan gratuit permet autant de collaborateurs que tu veux (offre relevée le 26 décembre 2026). | `gh-collaborateurs` | f53 | If you're using GitHub Free, you can add unlimited collaborators on public and private repositories. | 10% |
| | |  | f54 | In the "Access" section of the sidebar, click Collaborators. | 0% |
| 31 | ### Quand GitHub a des commits que tu n'as pas Un push marche si tu as le droit d'écrire et si personne n'a poussé entre-temps. | `pro-git-distants` | f45 | Cette commande ne fonctionne que si vous avez cloné depuis un serveur sur lequel vous avez des droits d’accès en écriture et si personne n’a poussé dans l’intervalle. | 46% |
| | |  | f2 | Collaborer avec d’autres personnes consiste à gérer ces dépôts distants, en poussant ou tirant des données depuis et vers ces dépôts quand vous souhaitez partager votre travail. | 8% |
| 32 | Le commit d'Aïcha sortirait de sur GitHub : son travail disparaîtrait du site partagé. | `doc-git-push` | f28 | If you did so, the changes introduced by commit A will be lost, because everybody will now start building on top of B. | 12% |
| | |  | f30 | You can perform "git pull", resolve potential conflicts, and "git push" the result. A "git pull" will create a merge commit C between commits A and B. | 12% |
| 33 | Un refus de GitHub lui-même s'afficherait . | `doc-git-push` | f24 | The default is push.default=simple, which will push to a branch with the same name as the current branch. | 20% |
| | |  | f68 | The remote end refused the update. | 20% |
| 34 | La solution : récupérer d'abord les commits de l'autre, et les fusionner avec les tiens. | `pro-git-distants` | f46 | Vous devrez tout d’abord tirer les modifications de l’autre personne et les fusionner avec les vôtres avant de pouvoir pousser. | 43% |
| | |  | f1 | Les dépôts distants sont des versions de votre projet qui sont hébergées sur Internet ou le réseau d’entreprise. | 0% |
| 35 | peut faire les deux en une seule commande. | `gh-non-ff` | f44 | Or, you can simply use git pull to perform both commands at once: | 40% |
| | |  | f42 | If another person has pushed to the same branch as you, Git won't be able to push your changes: | 20% |
| 36 | Ton historique contient alors les deux travaux, et ton push devient un fast-forward : GitHub l'accepte. | `doc-git-push` | f28 | If you did so, the changes introduced by commit A will be lost, because everybody will now start building on top of B. | 27% |
| | |  | f29 | The command by default does not allow an update that is not a fast-forward to prevent such loss of history. | 27% |
| 37 | Il s'arrête si les deux historiques ont divergé. | `doc-git-pull` | f75 | By default, git merge command refuses to merge histories that do not share a common ancestor. This option can be used to override this safety when merging histories of two projects that started their lives independently. | 50% |
| | |  | f37 | git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. This is the default. | 25% |
| 38 | Tu dois alors choisir : lance une fusion, comme . | `doc-git-pull` | f36 | if you run git pull with no arguments this defaults to the upstream for the current branch. | 17% |
| | |  | f38 | git pull --no-rebase runs git merge. | 17% |
| 39 | Le rebase du chapitre 7 recopie tes commits ; la doc le dit dangereux sur un historique déjà publié. | `doc-git-pull` | f69 | This is a potentially dangerous mode of operation. It rewrites history, which does not bode well when you published that history already. | 50% |
| | |  | f38 | git pull --no-rebase runs git merge. | 10% |
| 40 | Pour ne pas taper à chaque fois, règle ton choix une fois pour toutes : La valeur veut dire « fusionner ». | `doc-git-pull` | f39 | You can also set the configuration options pull.rebase, pull.squash, or pull.ff with your preferred behaviour. | 30% |
| | |  | f40 | merge the upstream branch into the current branch. | 10% |
| 41 | Tu peux aussi l'annuler avec . | `doc-git-pull` | f39 | You can also set the configuration options pull.rebase, pull.squash, or pull.ff with your preferred behaviour. | 33% |
| | |  | f35 | Integrate changes from a remote repository into the current branch. | 0% |
| 42 | Cette option sert seulement quand on veut vraiment perdre de l'historique. | `doc-git-push` | f32 | In other words, git push --force is a method reserved for a case where you do mean to lose history. | 50% |
| | |  | f33 | When you clone a repository, Git will automatically set the upstream for the default branch. | 12% |
| 43 | Ne pousse jamais un secret : mot de passe, clé d'API, jeton, fichier . | `gh-local-code` | f17 | Never git add, commit, or push sensitive information, for example passwords or API keys, to a remote repository. | 33% |
| | |  | f12 | To avoid errors, do not initialize the new repository with README, license, or gitignore files. You can add these files after your project has been pushed to GitHub. | 0% |
| 44 | Sur un dépôt public, tout le monde peut le lire. | `gh-about-repos` | f56 | Public repositories are accessible to everyone on the internet. | 67% |
| | |  | f57 | Private repositories are only accessible to you, people you explicitly share access with, and, for organization repositories, certain organization members. | 17% |
| 45 | Si un secret est parti, change-le ou révoque-le tout de suite. | `gh-donnees-sensibles` | f58 | If the sensitive data is a secret, such as a password, token, or credential, first revoke or rotate the secret. | 17% |
| | |  | f59 | You cannot remove sensitive data from other users' clones of your repository | 0% |
| 46 | Il reste aussi dans les clones des autres, que tu ne peux pas nettoyer. | `gh-donnees-sensibles` | f59 | You cannot remove sensitive data from other users' clones of your repository | 17% |
| | |  | f58 | If the sensitive data is a secret, such as a password, token, or credential, first revoke or rotate the secret. | 0% |
| 47 | Par défaut, Git refuse de fusionner deux historiques sans ancêtre commun. | `doc-git-pull` | f75 | By default, git merge command refuses to merge histories that do not share a common ancestor. This option can be used to override this safety when merging histories of two projects that started their lives independently. | 100% |
| | |  | f37 | git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. This is the default. | 25% |
| 48 | **Correction :** L'option lève cette sécurité : Si les deux côtés ont un , Git s'arrête sur . | `doc-git-pull` | f75 | By default, git merge command refuses to merge histories that do not share a common ancestor. This option can be used to override this safety when merging histories of two projects that started their lives independently. | 50% |
| | |  | f35 | Integrate changes from a remote repository into the current branch. | 12% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
