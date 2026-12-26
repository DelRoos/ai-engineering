# Tableau des faits — fork-pr

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le dépôt est public : n'importe quel compte peut en faire un fork. | `gh-ref-forks` | f18 | You can fork any public repository: To your personal account | 75% |
| | |  | f16 | A fork's visibility depends on the upstream repository. Public repository forks are public, and private repository forks are private. You cannot change the visibility of a fork by itself. | 50% |
| 2 | Tu peux en revanche le copier dans ton propre compte, puis pousser sur cette copie. | `pro-git-contribution` | f53 | Elle se situe dans votre espace de nom et vous pouvez pousser dessus. | 25% |
| | |  | f52 | Si vous souhaitez contribuer à un projet existant sur lequel vous n’avez pas le droit de pousser, vous pouvez dupliquer (fork) ce projet. | 12% |
| 3 | C'est un dépôt à part, qui t'appartient, relié au dépôt d'origine et qui partage son historique. | `gh-about-forks` | f5 | A fork shares its history with the upstream repository, so the two can exchange changes through pull requests. | 50% |
| | |  | f1 | A fork is a copy of a repository that you own, connected to the original repository, called the upstream repository. A fork lets you make changes in your own space without affecting the upstream project, and propose tho… | 38% |
| 4 | Tu peux y pousser sans demander la permission à personne. | `gh-ref-pull-requests` | f20 | You do not need permission from the upstream repository to push to a fork you created. | 40% |
| | |  | f21 | In the shared repository model, collaborators have push access to a single shared repository and create topic branches when they need to make changes. | 20% |
| 5 | Juste après le fork, tu n'as encore aucun fichier chez toi. | `gh-fork-a-repo` | f11 | You now have a fork of the Spoon-Knife repository, but you do not have the files from that repository on your computer. | 33% |
| | |  | f6 | In the top-right corner of the page, click Fork. | 11% |
| 6 | Et la photocopie reste dans le sac d'Aïcha, alors que le fork d'un dépôt public est public. | `gh-ref-forks` | f16 | A fork's visibility depends on the upstream repository. Public repository forks are public, and private repository forks are private. You cannot change the visibility of a fork by itself. | 44% |
| | |  | f15 | When you view a forked repository on GitHub, the upstream repository is indicated below the name of the fork. | 33% |
| 7 | C'est aussi un espace où l'on discute du travail et où on le relit avant de l'intégrer. | `gh-about-prs` | f40 | A pull request proposes merging code changes from one branch into another. As a collaborative feature, pull requests give you a place to discuss and review work before it becomes part of a project. | 11% |
| | |  | f41 | Propose changes from a branch or a fork. | 0% |
| 8 | La branche les contient : ici, , dans le fork d'Aïcha. | `gh-pr-from-fork` | f26 | In a pull request from a fork, the base branch is where you want to merge your changes, and the compare branch is the branch in your fork that contains your changes. | 60% |
| | |  | f25 | Before creating a pull request from a fork, fork the upstream repository and push your changes to a branch in your fork. | 40% |
| 9 | Une PR relie toujours deux branches différentes. | `gh-creating-pr` | f36 | Pull requests can only be opened between two different branches. | 60% |
| | |  | f37 | If you want to create a new branch for your pull request but don't have write permissions to the repository, you can fork the repository first. | 0% |
| 10 | Prends l'habitude d'une branche à part pour chaque changement : reste propre, et chaque PR ne traite qu'un sujet. | `gh-pr-quickstart` | f48 | If you make further commits to the same branch, they will be automatically added to your pull request. | 8% |
| | |  | f49 | For your first pull request, keep the change focused and simple. Smaller pull requests are faster to review and easier to merge. | 8% |
| 11 | Dès qu'elle crée la PR, Koffi reçoit une notification. | `pro-git-contribution` | f57 | Quand vous cliquez sur le bouton « Create pull request » sur cet écran, le propriétaire du projet que vous avez dupliqué reçoit une notification lui indiquant que quelqu’un suggère une modification et qui renvoie à la p… | 33% |
| | |  | f52 | Si vous souhaitez contribuer à un projet existant sur lequel vous n’avez pas le droit de pousser, vous pouvez dupliquer (fork) ce projet. | 0% |
| 12 | La PR a ensuite plusieurs onglets, dont « Checks », qui montre les tests automatiques. | `gh-ref-pull-requests` | f24 | The Conversation tab shows the description, timeline, comments, and reviews. The Commits tab shows how the pull request branch changed over time. The Checks tab shows automated tests, builds, and other validations. The … | 50% |
| | |  | f19 | Be aware that a fork and its upstream share the same Git data. This means that all content uploaded to a fork is accessible from the upstream and all other forks of that upstream. | 0% |
| 13 | GitHub Actions, un service de GitHub, produit ce genre de vérifications : c'est le sujet du chapitre 10. | `gh-ref-status-checks` | f43 | GitHub Actions generates checks, not commit statuses, when workflows are run. | 33% |
| | |  | f44 | Status checks help reviewers and maintainers understand whether a pull request is ready to merge. | 0% |
| 14 | Si Aïcha pousse d'autres commits sur sa branche, ils s'ajoutent tout seuls à la PR. | `gh-pr-quickstart` | f48 | If you make further commits to the same branch, they will be automatically added to your pull request. | 62% |
| | |  | f62 | A pull request proposes changes on a branch separate from the main code base so others can review the changes before they are merged. | 12% |
| 15 | Elle clique sur « Create fork ». | `gh-fork-a-repo` | f10 | Click Create fork. | 67% |
| | |  | f6 | In the top-right corner of the page, click Fork. | 33% |
| 16 | Sur la page du fork, GitHub indique le dépôt d'origine sous le nom du fork. | `gh-ref-forks` | f15 | When you view a forked repository on GitHub, the upstream repository is indicated below the name of the fork. | 100% |
| | |  | f16 | A fork's visibility depends on the upstream repository. Public repository forks are public, and private repository forks are private. You cannot change the visibility of a fork by itself. | 25% |
| 17 | Pour l'adresse du fork, Aïcha clique sur « Code », puis sur l'onglet « SSH », et copie l'adresse avec l'icône de copie. | `gh-fork-a-repo` | f12 | Above the list of files, click Code. | 50% |
| | |  | f13 | To clone the repository using an SSH key, including a certificate issued by your organization's SSH certificate authority, click SSH, then click . | 30% |
| 18 | Sortie relevée le 26 décembre 2026, avec Git 2.54 (extrait) : donne le nom au dépôt cloné. | `doc-git-clone` | f59 | Clones a repository into a newly created directory, creates remote-tracking branches for each branch in the cloned repository (visible using git branch --remotes), and creates and checks out an initial branch that is fo… | 30% |
| | |  | f60 | Instead of using the remote name origin to keep track of the upstream repository, use <name>. | 30% |
| 19 | GitHub conseille une première PR courte et ciblée, car elle se relit plus vite. | `gh-pr-quickstart` | f49 | For your first pull request, keep the change focused and simple. Smaller pull requests are faster to review and easier to merge. | 25% |
| | |  | f47 | On the main page of the repository, click Pull requests, then click New pull request. | 0% |
| 20 | Grâce à , elle suit maintenant , ce que confirme . | `doc-git-push` | f61 | For every branch that is up to date or successfully pushed, add upstream (tracking) reference, used by argument-less git-pull[1] and other commands. | 0% |
| 21 | Elle clique sur « Create Pull Request ». | `gh-pr-from-fork` | f29 | On the page to create a new pull request, click compare across forks. | 100% |
| | |  | f28 | Above the list of files, in the yellow banner, click Compare & pull request to create a pull request for the associated branch. | 75% |
| 22 | Sans bandeau, l'onglet « Pull requests », puis « New pull request », ouvrent aussi la page de création : reprends alors à l'étape 2. | `gh-pr-quickstart` | f47 | On the main page of the repository, click Pull requests, then click New pull request. | 43% |
| | |  | f49 | For your first pull request, keep the change focused and simple. Smaller pull requests are faster to review and easier to merge. | 21% |
| 23 | Avant de valider, Aïcha relit la liste des commits : seule la page des points de vente doit y figurer. | `pro-git-contribution` | f56 | Nous voyons aussi une liste de soumissions (commits) dans notre branche thématique qui sont « en avance » (ahead) par rapport à la branche master (ici, un seul uniquement) et une visualisation unifiée de toutes les modi… | 25% |
| | |  | f54 | Duplication du projet. Création d’une branche thématique à partir de la branche master, validation de quelques améliorations (commit), poussée de la branche thématique sur votre projet GitHub (push), ouverture d’une req… | 8% |
| 24 | La description dit ce qui change et pourquoi. | `gh-pr-quickstart` | f50 | Enter a title and a description that explains what you changed and why. | 50% |
| | |  | f49 | For your first pull request, keep the change focused and simple. Smaller pull requests are faster to review and easier to merge. | 25% |
| 25 | Elle peut alors révéler des secrets et donner accès à d'autres branches. | `gh-pr-from-fork` | f34 | If your fork contains GitHub Actions workflows, the option is Allow edits and access to secrets by maintainers. Allowing edits on a fork's branch that contains GitHub Actions workflows also allows a maintainer to edit t… | 50% |
| | |  | f25 | Before creating a pull request from a fork, fork the upstream repository and push your changes to a branch in your fork. | 0% |
| 26 | Dans le menu déroulant du bouton, tu peux aussi choisir « Create Draft Pull Request », puis cliquer sur « Draft Pull Request ». | `gh-pr-from-fork` | f35 | To create a pull request that is ready for review, click Create Pull Request. To create a draft pull request, use the drop-down and select Create Draft Pull Request, then click Draft Pull Request. | 58% |
| | |  | f28 | Above the list of files, in the yellow banner, click Compare & pull request to create a pull request for the associated branch. | 25% |
| 27 | Une fois le travail prêt, tu la marques comme prête pour la relecture. | `gh-ref-pull-requests` | f23 | When you're ready to get feedback on your pull request, you can mark your draft pull request as ready for review. | 43% |
| | |  | f22 | Draft pull requests cannot be merged, and code owners are not automatically requested to review them. Drafts are useful when you want to share work-in-progress without formally requesting reviews. | 14% |
| 28 | Si tu l'as, une branche du même dépôt suffit. | `gh-about-forks` | f3 | A branch lives inside a single repository. Use a branch when you have write access and collaborate in a shared repository. | 40% |
| | |  | f1 | A fork is a copy of a repository that you own, connected to the original repository, called the upstream repository. A fork lets you make changes in your own space without affecting the upstream project, and propose tho… | 20% |
| 29 | C'est le modèle du dépôt partagé : chaque collaborateur pousse ses branches dans le dépôt commun. | `gh-ref-pull-requests` | f21 | In the shared repository model, collaborators have push access to a single shared repository and create topic branches when they need to make changes. | 44% |
| | |  | f19 | Be aware that a fork and its upstream share the same Git data. This means that all content uploaded to a fork is accessible from the upstream and all other forks of that upstream. | 11% |
| 30 | Sa PR n'a pas besoin de « compare across forks » : pour , pour . | `gh-creating-pr` | f38 | Use the base branch dropdown menu to select the branch where you want to merge your changes. Then, use the compare branch dropdown menu to choose the topic branch where you made your changes. | 20% |
| | |  | f36 | Pull requests can only be opened between two different branches. | 0% |
| 31 | La branche par défaut sert déjà de , sauf autre choix. | `gh-ref-branches` | f45 | Unless you specify a different branch, the default branch in a repository is the base branch for new pull requests and code commits. | 57% |
| | |  | f46 | A pull request compares the proposed changes on the head branch with the base branch. | 14% |
| 32 | Même après sa suppression, ce que tu y as poussé peut rester lisible depuis les autres dépôts liés. | `gh-ref-forks` | f17 | Git data from any repository in a network may be accessed from any repository in the same network, including the upstream repository, even after a fork is deleted. | 64% |
| | |  | f16 | A fork's visibility depends on the upstream repository. Public repository forks are public, and private repository forks are private. You cannot change the visibility of a fork by itself. | 9% |
| 33 | Un fork partage en effet ses données Git avec le dépôt d'origine et ses autres forks. | `gh-ref-pull-requests` | f19 | Be aware that a fork and its upstream share the same Git data. This means that all content uploaded to a fork is accessible from the upstream and all other forks of that upstream. | 78% |
| | |  | f20 | You do not need permission from the upstream repository to push to a fork you created. | 33% |
| 34 | Or la PR propose tous les commits de la branche en avance sur la branche principale. | `pro-git-contribution` | f56 | Nous voyons aussi une liste de soumissions (commits) dans notre branche thématique qui sont « en avance » (ahead) par rapport à la branche master (ici, un seul uniquement) et une visualisation unifiée de toutes les modi… | 67% |
| | |  | f54 | Duplication du projet. Création d’une branche thématique à partir de la branche master, validation de quelques améliorations (commit), poussée de la branche thématique sur votre projet GitHub (push), ouverture d’une req… | 33% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
