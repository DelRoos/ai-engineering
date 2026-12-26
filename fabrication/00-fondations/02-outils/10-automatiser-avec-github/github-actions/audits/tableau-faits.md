# Tableau des faits — github-actions

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | On cherche alors sa cause dans peu de code. | `gh-ci` | f1 | Continuous integration (CI) is a software practice that requires frequently committing code to a shared repository. | 20% |
| | |  | f2 | Committing code more often detects errors sooner and reduces the amount of code a developer needs to debug when finding the source of an error. | 20% |
| 2 | **GitHub Actions** est le service de GitHub qui automatise ce travail. | `gh-comprendre` | f3 | GitHub Actions is a continuous integration and continuous delivery (CI/CD) platform that allows you to automate your build, test, and deployment pipeline. | 60% |
| | |  | f53 | You can write your own actions, or you can find actions to use in your workflows in the GitHub Marketplace. | 40% |
| 3 | Un **event** (en français : événement) est une activité du dépôt qui déclenche le travail, par exemple un push. | `gh-comprendre` | f4 | An event is a specific activity in a repository that triggers a workflow run. | 44% |
| | |  | f6 | Workflows are defined by a YAML file checked in to your repository and will run when triggered by an event in your repository | 22% |
| 4 | Il est décrit dans un fichier du dépôt. | `gh-comprendre` | f6 | Workflows are defined by a YAML file checked in to your repository and will run when triggered by an event in your repository | 67% |
| | |  | f4 | An event is a specific activity in a repository that triggers a workflow run. | 33% |
| 5 | GitHub prête une machine virtuelle neuve, c'est-à-dire un ordinateur simulé par un logiciel. | `gh-comprendre` | f8 | Each workflow run executes in a fresh, newly-provisioned virtual machine. | 30% |
| | |  | f52 | Each job will run inside its own virtual machine runner, or inside a container | 20% |
| 6 | Chaque job reçoit sa propre machine. | `gh-comprendre` | f52 | Each job will run inside its own virtual machine runner, or inside a container | 80% |
| | |  | f8 | Each workflow run executes in a fresh, newly-provisioned virtual machine. | 40% |
| 7 | Par défaut, les steps se suivent dans l'ordre. | `gh-comprendre` | f11 | Steps run in order by default | 75% |
| | |  | f9 | A job is a set of steps in a workflow that is executed on the same runner. | 25% |
| 8 | Une **action** est un bloc tout prêt, souvent écrit par d'autres, qu'un step réutilise. | `gh-comprendre` | f10 | Each step is either a shell script that will be executed, or an action that will be run. | 20% |
| | |  | f12 | An action is a pre-defined, reusable set of jobs or code that performs specific tasks within a workflow | 20% |
| 9 | ### Le minimum de YAML Un workflow s'écrit en **YAML**, un format de texte courant pour les fichiers de configuration. | `gh-quickstart` | f14 | You can give the workflow file any name you like, but you must use .yml or .yaml as the file name extension. YAML is a markup language that's commonly used for configuration files. | 56% |
| | |  | f13 | For GitHub to discover any GitHub Actions workflows in your repository, you must save the workflow files in a directory called .github/workflows. | 11% |
| 10 | Quatre règles suffisent : - Clé et valeur : deux-points, puis une espace, comme . | `yaml-spec` | f15 | Mappings use a colon and space (“: ”) to mark each key/value pair. | 50% |
| | |  | f16 | Block sequences indicate each entry with a dash and space (“- ”). | 10% |
| 11 | C'est le retrait qui fixe la structure, comme en Python. | `yaml-spec` | f17 | In YAML block styles, structure is determined by indentation. | 67% |
| | |  | f18 | tab characters must not be used in indentation | 17% |
| 12 | - Liste : chaque élément commence par un tiret et une espace. | `yaml-spec` | f16 | Block sequences indicate each entry with a dash and space (“- ”). | 100% |
| | |  | f15 | Mappings use a colon and space (“: ”) to mark each key/value pair. | 17% |
| 13 | - Jamais de tabulation pour le retrait : YAML l'interdit. | `yaml-spec` | f17 | In YAML block styles, structure is determined by indentation. | 40% |
| | |  | f18 | tab characters must not be used in indentation | 40% |
| 14 | GitHub ne découvre tes workflows que dans . | `gh-quickstart` | f13 | For GitHub to discover any GitHub Actions workflows in your repository, you must save the workflow files in a directory called .github/workflows. | 100% |
| | |  | f14 | You can give the workflow file any name you like, but you must use .yml or .yaml as the file name extension. YAML is a markup language that's commonly used for configuration files. | 0% |
| 15 | Le nom du fichier est libre, avec l'extension ou . | `gh-quickstart` | f14 | You can give the workflow file any name you like, but you must use .yml or .yaml as the file name extension. YAML is a markup language that's commonly used for configuration files. | 100% |
| | |  | f13 | For GitHub to discover any GitHub Actions workflows in your repository, you must save the workflow files in a directory called .github/workflows. | 0% |
| 16 | Retrouve chaque mot dans ses clés : - donne au workflow le nom affiché dans l'onglet « Actions ». | `gh-syntaxe` | f19 | The name of the workflow. GitHub displays the names of your workflows under your repository's "Actions" tab. | 40% |
| | |  | f20 | a workflow with the following on value will run when a push is made to any branch in the workflow's repository | 10% |
| 17 | Avec , le workflow se lance à chaque push, sur n'importe quelle branche. | `gh-syntaxe` | f20 | a workflow with the following on value will run when a push is made to any branch in the workflow's repository | 86% |
| | |  | f24 | for a workflow triggered by a push or pull_request event, it is set as the commit message or the title of the pull request. | 29% |
| 18 | Il commence par une lettre ou . | `gh-syntaxe` | f21 | must start with a letter or _ and contain only alphanumeric characters, -, or _. | 100% |
| | |  | f19 | The name of the workflow. GitHub displays the names of your workflows under your repository's "Actions" tab. | 0% |
| 19 | désigne Ubuntu 26.04 (relevé le 26 décembre 2026). | `gh-runner-images` | f25 | ubuntu-latest or ubuntu-26.04 | 40% |
| 20 | copie ton dépôt sur le runner. | `gh-checkout` | f26 | This action checks-out your repository under $GITHUB_WORKSPACE, so your workflow can access it. | 100% |
| | |  | f27 | - uses: actions/checkout@v7 | 0% |
| 21 | - lance une commande dans le shell du runner. | `gh-syntaxe` | f22 | using the operating system's shell. If you do not provide a name, the step name will default to the text specified in the run command. | 50% |
| | |  | f42 | The runner will report the status of the step as fail/succeed based on this exit code. | 50% |
| 22 | Le fixe la version majeure de l'action (version relevée le 26 décembre 2026). | `gh-checkout` | f27 | - uses: actions/checkout@v7 | 43% |
| | |  | f26 | This action checks-out your repository under $GITHUB_WORKSPACE, so your workflow can access it. | 0% |
| 23 | Sinon, une mise à jour de l'action pourrait casser ton workflow. | `gh-syntaxe` | f23 | If you don't specify a version, it could break your workflows or cause unexpected behavior when the action owner publishes an update. | 71% |
| | |  | f19 | The name of the workflow. GitHub displays the names of your workflows under your repository's "Actions" tab. | 14% |
| 24 | Sur un dépôt privé, ils consomment le quota mensuel de ton compte. | `gh-facturation` | f30 | The calculated cost of eligible runner usage draws from your monthly included compute usage. | 50% |
| | |  | f28 | Standard GitHub-hosted runners in public repositories. | 0% |
| 25 | ### Lire le résultat dans l'onglet « Actions » Connecte-toi à GitHub : c'est obligatoire pour voir les exécutions, même sur un dépôt public. | `gh-journaux` | f31 | You must be logged in to a GitHub account to view workflow run information, including for public repositories. | 43% |
| | |  | f32 | Under your repository name, click Actions. | 14% |
| 26 | Puis suis ce chemin : 1. | `gh-journaux` | f31 | You must be logged in to a GitHub account to view workflow run information, including for public repositories. | 0% |
| | |  | f32 | Under your repository name, click Actions. | 0% |
| 27 | Pour un push, elle porte le message de ton commit. | `gh-syntaxe` | f24 | for a workflow triggered by a push or pull_request event, it is set as the commit message or the title of the pull request. | 100% |
| | |  | f20 | a workflow with the following on value will run when a push is made to any branch in the workflow's repository | 25% |
| 28 | Une coche verte annonce une réussite, une croix rouge une erreur. | `carpentries-ci` | f39 | it will display either a green tick for success, or a red cross if the workflow encountered an error | 86% |
| 29 | GitHub déplie tout seul les steps en échec. | `gh-journaux` | f36 | Any failed steps are automatically expanded to display the results. | 33% |
| | |  | f37 | GitHub adds two additional steps to each job to set up and complete the job's execution. These steps are logged in the workflow run with the names "Set up job" and "Complete job". | 33% |
| 30 | GitHub les ajoute pour préparer et terminer le job. | `gh-journaux` | f37 | GitHub adds two additional steps to each job to set up and complete the job's execution. These steps are logged in the workflow run with the names "Set up job" and "Complete job". | 60% |
| | |  | f31 | You must be logged in to a GitHub account to view workflow run information, including for public repositories. | 20% |
| 31 | Il lit seulement le code de sortie de la commande : pour une réussite, tout autre nombre pour un échec. | `gh-syntaxe` | f42 | The runner will report the status of the step as fail/succeed based on this exit code. | 30% |
| | |  | f19 | The name of the workflow. GitHub displays the names of your workflows under your repository's "Actions" tab. | 0% |
| 32 | Il lit seulement le code de sortie de la commande : pour une réussite, tout autre nombre pour un échec. | `gh-codes` | f41 | Any other exit code indicates the action failed. | 50% |
| | |  | f40 | GitHub uses the exit code to set the action's check run status, which can be success or failure. | 40% |
| 33 | Et un step ne démarre, par défaut, que si tous les précédents ont réussi. | `gh-expressions` | f44 | Returns true when all previous steps have succeeded. | 50% |
| | |  | f43 | A default status check of success() is applied unless you include one of these functions. | 33% |
| 34 | On le place en général dans le . | `gh-badge` | f45 | A status badge shows whether a workflow is currently failing or passing. A common place to add a status badge is in the README.md file of your repository | 50% |
| | |  | f46 | By default, badges display the status of your default branch. | 0% |
| 35 | GitHub fabrique cette image à une adresse fixe, que tu affiches comme toute image Markdown. | `gh-badge` | f47 | https://github.com/OWNER/REPOSITORY/actions/workflows/WORKFLOW-FILE/badge.svg | 11% |
| | |  | f50 | Click Copy status badge Markdown. | 11% |
| 36 | Clique enfin sur « Copy status badge Markdown ». | `gh-badge` | f50 | Click Copy status badge Markdown. | 67% |
| | |  | f45 | A status badge shows whether a workflow is currently failing or passing. A common place to add a status badge is in the README.md file of your repository | 33% |
| 37 | Si aucun workflow n'a tourné sur , il montre la dernière exécution, toutes branches confondues. | `gh-badge` | f54 | If there are no workflow runs on your default branch, it will display the status of the most recent run across all branches. | 70% |
| | |  | f45 | A status badge shows whether a workflow is currently failing or passing. A common place to add a status badge is in the README.md file of your repository | 20% |
| 38 | Pour viser une branche, ajoute et son nom à la fin de l'adresse : Un badge vert dit seulement que les contrôles écrits dans le workflow ont réussi. | `gh-badge` | f47 | https://github.com/OWNER/REPOSITORY/actions/workflows/WORKFLOW-FILE/badge.svg | 29% |
| | |  | f48 | To display the status of a workflow run for a specific branch, add ?branch=BRANCH-NAME to the end of the status badge URL. | 29% |
| 39 | Il faut activer GitHub Actions dans l'onglet « Actions » du fork. | `gh-events` | f51 | Workflows don't run in forked repositories by default. You must enable GitHub Actions in the Actions tab of the forked repository. | 67% |
| 40 | GitHub crée alors une exécution en échec à chaque nouveau commit. | `gh-journaux` | f38 | If .github/workflows contains an invalid workflow file, GitHub Actions generates a failed workflow run for every new commit. | 88% |
| | |  | f37 | GitHub adds two additional steps to each job to set up and complete the job's execution. These steps are logged in the workflow run with the names "Set up job" and "Complete job". | 25% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
