# Tableau des faits — workflow-tests

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | La documentation de GitHub le dit : tu peux y lancer les mêmes commandes qu'en local. | `gh-python` | f1 | You can use the same commands that you use locally to build and test your code. | 56% |
| | |  | f29 | If you specify a version of Python that is not available, setup-python fails with an error such as: | 0% |
| 2 | donne ses réglages à une action, ici la version de Python. | `gh-syntaxe` | f35 | A map of the input parameters defined by the action. | 33% |
| | |  | f7 | You can use permissions to modify the default permissions granted to the GITHUB_TOKEN, adding or removing access as required, so that you only allow the minimum required access. | 0% |
| 3 | réagit par défaut quand une pull request est ouverte, rouverte ou mise à jour ( ). | `gh-events` | f27 | For example, if no activity types are specified, the workflow runs when a pull request is opened or reopened or when the head branch of the pull request is updated. | 78% |
| | |  | f4 | Your CI tests run against the merged result, not just the head branch alone: | 33% |
| 4 | Sur une pull request ouverte et sans conflit, il teste le résultat de la fusion. | `gh-events` | f4 | Your CI tests run against the merged result, not just the head branch alone: | 71% |
| | |  | f27 | For example, if no activity types are specified, the workflow runs when a pull request is opened or reopened or when the head branch of the pull request is updated. | 43% |
| 5 | S'il y a un conflit, le workflow ne se lance pas pour la pull request : règle d'abord le conflit. | `gh-events` | f28 | Workflows will not run on pull_request activity if the pull request has a merge conflict. The merge conflict must be resolved first. | 75% |
| | |  | f27 | For example, if no activity types are specified, the workflow runs when a pull request is opened or reopened or when the head branch of the pull request is updated. | 50% |
| 6 | Si la pull request vient d'un fork, l'exécution peut attendre l'accord d'un mainteneur du dépôt. | `gh-forks` | f26 | Workflow runs triggered by a contributor's pull request from a fork may require manual approval from a maintainer with write access. | 73% |
| 7 | Seul l'événement arrive dans le dépôt de Koffi. | `gh-events` | f34 | No pull request events occur on the forked repository. | 60% |
| | |  | f2 | You can use the branches or branches-ignore filter to configure your workflow to only run when specific branches are pushed. | 0% |
| 8 | Tous les droits que tu ne cites pas passent à « aucun ». | `gh-syntaxe` | f7 | You can use permissions to modify the default permissions granted to the GITHUB_TOKEN, adding or removing access as required, so that you only allow the minimum required access. | 20% |
| | |  | f8 | If you specify the access for any of these permissions, all of those that are not specified are set to none. | 20% |
| 9 | Chaque exécution démarre sur une machine virtuelle neuve. | `gh-comprendre` | f10 | Each workflow run executes in a fresh, newly-provisioned virtual machine. | 83% |
| 10 | copie ton dépôt sur le runner. | `checkout` | f11 | This action checks-out your repository under $GITHUB_WORKSPACE, so your workflow can access it. | 67% |
| | |  | f12 | - uses: actions/checkout@v7 | 0% |
| 11 | Sans elle, tu aurais le Python du runner, qui peut changer sans prévenir. | `setup-python` | f14 | The default version of Python or PyPy in PATH varies between runners and can be changed unexpectedly so we recommend always setting Python version explicitly using the python-version or python-version-file inputs. | 83% |
| | |  | f13 | Installing a version of Python or PyPy and (by default) adding it to the PATH | 17% |
| 12 | Les numéros sont ceux des deux actions au 26 décembre 2026. | `checkout` | f12 | - uses: actions/checkout@v7 | 50% |
| | |  | f11 | This action checks-out your repository under $GITHUB_WORKSPACE, so your workflow can access it. | 0% |
| 13 | Les numéros sont ceux des deux actions au 26 décembre 2026. | `setup-python` | f15 | - uses: actions/setup-python@v7 | 50% |
| | |  | f13 | Installing a version of Python or PyPy and (by default) adding it to the PATH | 0% |
| 14 | Il en déduit si le step a réussi ou échoué. | `gh-syntaxe` | f16 | The runner will report the status of the step as fail/succeed based on this exit code. | 50% |
| | |  | f7 | You can use permissions to modify the default permissions granted to the GITHUB_TOKEN, adding or removing access as required, so that you only allow the minimum required access. | 0% |
| 15 | renvoie si un test échoue. | `pytest-codes` | f18 | Tests were collected and run but some of the tests failed | 33% |
| 16 | renvoie s'il trouve un défaut. | `ruff-linter` | f19 | 1 if violations were found. | 75% |
| 17 | Par défaut, un step ne démarre que si les précédents ont réussi. | `gh-expressions` | f17 | A default status check of success() is applied unless you include one of these functions. | 60% |
| 18 | Pour un dépôt public, les runners standard sont gratuits (relevé le 26 décembre 2026). | `gh-facturation` | f20 | Standard GitHub-hosted runners in public repositories. | 50% |
| 19 | Un step en échec est déjà déplié, avec sa sortie. | `gh-logs` | f23 | Any failed steps are automatically expanded to display the results. | 20% |
| | |  | f21 | Under your repository name, click Actions. | 0% |
| 20 | Mais il reprend alors le même commit. | `gh-relancer` | f24 | The workflow will also use the same GITHUB_SHA (commit SHA) and GITHUB_REF (git ref) of the original event that triggered the workflow run. | 60% |
| 21 | Il ajoute à côté de , puis clique sur « Save changes ». | `gh-regle-branche` | f33 | Click Save changes. | 33% |
| | |  | f31 | To the right of the branch protection rule you want to edit, click Edit. | 0% |
| 22 | Et dans un fork, les workflows ne tournent pas tant que tu ne les as pas activés dans l'onglet « Actions ». | `gh-events` | f6 | Workflows don't run in forked repositories by default. You must enable GitHub Actions in the Actions tab of the forked repository. | 71% |
| | |  | f5 | For open, mergeable pull requests, workflows triggered by the pull_request event set GITHUB_REF to the merge branch. | 14% |
| 23 | ajoute le dossier courant aux dossiers où Python cherche. | `pytest-usage` | f25 | calling via python will also add the current directory to sys.path. | 67% |
| 24 | L'action échoue quand la version demandée n'est pas disponible. | `gh-python` | f29 | If you specify a version of Python that is not available, setup-python fails with an error such as: | 71% |
| | |  | f1 | You can use the same commands that you use locally to build and test your code. | 0% |
| 25 | Or, dans son catalogue, le seul Python 3.1 est pour Windows (relevé le 26 décembre 2026). | `python-versions` | f30 | "filename": "python-3.1.4-win32-x64.zip", | 29% |
| 26 | Pour limiter un push à une branche, on écrit sous . | `gh-events` | f2 | You can use the branches or branches-ignore filter to configure your workflow to only run when specific branches are pushed. | 20% |
| | |  | f27 | For example, if no activity types are specified, the workflow runs when a pull request is opened or reopened or when the head branch of the pull request is updated. | 20% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- lecon.mdx:11
