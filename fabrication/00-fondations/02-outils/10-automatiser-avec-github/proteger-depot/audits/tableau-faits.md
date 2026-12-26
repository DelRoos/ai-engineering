# Tableau des faits — proteger-depot

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Sans réglage de plus, une collaboratrice peut fusionner à tout moment. | `gh-branches-protegees` | f1 | If required status checks aren't enabled, collaborators can merge the branch at any time, regardless of whether it is up to date with the base branch. | 50% |
| | |  | f2 | You can enforce certain workflows or requirements before a collaborator can push changes to a branch in your repository, including merging a pull request into the branch, by creating a branch protection rule. | 17% |
| 2 | GitHub y refuse certaines actions tant que tes conditions ne sont pas remplies. | `gh-branches-protegees` | f2 | You can enforce certain workflows or requirements before a collaborator can push changes to a branch in your repository, including merging a pull request into the branch, by creating a branch protection rule. | 14% |
| | |  | f3 | Protected branches are available in public repositories with GitHub Free and GitHub Free for organizations. | 14% |
| 3 | Même une personne autorisée à pousser doit alors passer par une pull request. | `gh-branches-protegees` | f4 | People, teams, and apps that have permission to push to a protected branch will still need to create a pull request when pull requests are required. | 44% |
| | |  | f2 | You can enforce certain workflows or requirements before a collaborator can push changes to a branch in your repository, including merging a pull request into the branch, by creating a branch protection rule. | 33% |
| 4 | GitHub appelle **status check** un contrôle attaché à un commit, qui dit si ce commit respecte les conditions du dépôt. | `gh-status-checks` | f19 | Status checks show whether commits meet the conditions set for a repository. | 64% |
| 5 | Chaque job de ton workflow en produit un, qui porte le nom du job. | `gh-checks-depannage` | f53 | Every job in a workflow run creates its own check run automatically, in the correct check suite. | 50% |
| | |  | f21 | A required status check must have completed successfully in the chosen repository during the past seven days. | 0% |
| 6 | Chaque job de ton workflow en produit un, qui porte le nom du job. | `gh-regles-depannage` | f20 | Workflow: The name format is <job name>. | 67% |
| 7 | Un dépôt privé demande une offre payante. | `gh-branches-protegees` | f54 | Protected branches are also available in public and private repositories with GitHub Pro, GitHub Team, GitHub Enterprise Cloud, and GitHub Enterprise Server. | 20% |
| | |  | f1 | If required status checks aren't enabled, collaborators can merge the branch at any time, regardless of whether it is up to date with the base branch. | 0% |
| 8 | (Interface décrite d'après la documentation de GitHub, décembre 2026.) Pour être exigé, un contrôle doit avoir réussi dans ce dépôt au cours des sept derniers jours. | `gh-checks-depannage` | f21 | A required status check must have completed successfully in the chosen repository during the past seven days. | 56% |
| | |  | f22 | If required status checks have not passed, pushing to a protected branch returns an error similar to this. | 11% |
| 9 | Sous « Branch protection rules », clique sur « Add classic branch protection rule ». | `gh-regle-branche` | f11 | Under "Branch protection rules", click Add classic branch protection rule. | 75% |
| | |  | f17 | To the right of the branch protection rule you want to edit, click Edit. | 38% |
| 10 | Koffi remplit la page ainsi, puis clique sur « Create » : \| Réglage \| Choix de Koffi \| Pourquoi \| \| --- \| --- \| --- \| \| « Branch name pattern » \| \| La règle vise cette branche. | `gh-regle-branche` | f12 | Under "Branch name pattern", type the branch name or pattern you want to protect. | 25% |
| | |  | f11 | Under "Branch protection rules", click Add classic branch protection rule. | 12% |
| 11 | Par défaut, la règle ne s'applique pas aux personnes qui ont les droits d'administration. | `gh-branches-protegees` | f5 | By default, the restrictions of a branch protection rule don't apply to people with admin permissions to the repository or custom roles with the "bypass branch protections" permission. | 100% |
| | |  | f2 | You can enforce certain workflows or requirements before a collaborator can push changes to a branch in your repository, including merging a pull request into the branch, by creating a branch protection rule. | 17% |
| 12 | Or Koffi, propriétaire, a tous les droits. | `gh-permissions` | f25 | Repositories owned by personal accounts have a single owner who has full control of the repository. | 25% |
| 13 | Voici le message que donne sa documentation quand un contrôle nommé a échoué : L'essentiel est et le nom de la branche. | `gh-checks-depannage` | f22 | If required status checks have not passed, pushing to a protected branch returns an error similar to this. | 18% |
| | |  | f21 | A required status check must have completed successfully in the chosen repository during the past seven days. | 9% |
| 14 | La case « Require branches to be up to date… » évite de fusionner un code testé avec un vieux . | `gh-branches-protegees` | f8 | The branch must be up to date with the base branch before merging. | 33% |
| | |  | f1 | If required status checks aren't enabled, collaborators can merge the branch at any time, regardless of whether it is up to date with the base branch. | 22% |
| 15 | Attention si tu travailles seule : l'auteur d'une pull request ne peut pas approuver la sienne. | `gh-relire-pr` | f26 | Pull request authors cannot approve their own pull requests. | 60% |
| 16 | Termine par « Save changes », sinon rien ne change. | `gh-regle-branche` | f55 | Click Save changes. | 33% |
| | |  | f10 | In the "Code, planning, and automation" section of the sidebar, click Branches. | 0% |
| 17 | GitHub propose aussi les *rulesets*, une façon plus souple d'écrire ces règles. | `gh-rulesets` | f27 | Rulesets offer more flexible ways to manage and understand protections: | 38% |
| 18 | Un workflow ne la lit que s'il la demande par son nom. | `gh-secrets` | f29 | GitHub Actions can only read a secret if you explicitly include the secret in a workflow. | 60% |
| | |  | f30 | GitHub Actions automatically redacts the contents of all GitHub secrets that are printed to workflow logs. | 20% |
| 19 | Remplis « Name » et « Secret », puis clique sur « Add secret ». | `gh-utiliser-secrets` | f33 | Click New repository secret. | 17% |
| | |  | f34 | In the Secret field, enter the value for your secret. | 17% |
| 20 | Il ne commence ni par un chiffre, ni par . | `gh-secrets-ref` | f39 | Must not start with a number. | 100% |
| | |  | f38 | Must not start with the GITHUB_ prefix. | 50% |
| 21 | limite le déclenchement aux push sur , fusions comprises. | `gh-syntaxe` | f59 | the push event has a branches filter that causes your workflow to run only when a push to a branch that matches the branches filter occurs, instead of when any push occurs. | 20% |
| | |  | f40 | Sets variables for steps to use in the runner environment. | 0% |
| 22 | Le mot crée des variables d'environnement pour ce step. | `gh-syntaxe` | f40 | Sets variables for steps to use in the runner environment. | 20% |
| | |  | f59 | the push event has a branches filter that causes your workflow to run only when a push to a branch that matches the branches filter occurs, instead of when any push occurs. | 0% |
| 23 | Si le secret n'existe pas, GitHub donne un texte vide. | `gh-utiliser-secrets` | f35 | If a secret has not been set, the return value of an expression referencing the secret (such as ${{ secrets.SuperSecret }} in the example) will be an empty string. | 83% |
| | |  | f33 | Click New repository secret. | 17% |
| 24 | On écrit alors , puis une commande par ligne, en retrait. | `gh-syntaxe` | f60 | When you provide multi-line commands, each line runs in the same shell. | 17% |
| | |  | f40 | Sets variables for steps to use in the runner environment. | 0% |
| 25 | Mais cette protection n'est pas garantie, car une valeur peut être transformée avant d'être affichée. | `gh-secrets` | f28 | Secrets use Libsodium sealed boxes, so that they are encrypted before reaching GitHub. | 8% |
| | |  | f31 | Because there are multiple ways a secret value can be transformed, this redaction is not guaranteed. | 8% |
| 26 | Une collaboratrice qui a le droit d'écriture a accès à tous les secrets du dépôt. | `gh-usage-sur` | f41 | Any user with write access to your repository has read access to all secrets configured in your repository. | 86% |
| 27 | Et quand un workflow est déclenché depuis un fork, tes secrets ne lui sont pas transmis. | `gh-utiliser-secrets` | f36 | With the exception of GITHUB_TOKEN, secrets are not passed to the runner when a workflow is triggered from a forked repository. | 75% |
| | |  | f32 | In the "Security and quality" section of the sidebar, select Secrets and variables, then click Actions. | 12% |
| 28 | La **push protection** examine ton push et le bloque si elle y reconnaît un secret. | `gh-push-protection` | f46 | GitHub blocks pushes containing provider-specific credentials where push protection is supported for that secret as part of secret scanning's partner program. | 67% |
| | |  | f42 | Rather than alerting you to credential leaks after the fact, push protection blocks pushes that contain secrets before they reach your repository. | 50% |
| 29 | Pour ton compte, elle est active par défaut et surveille tes push vers les dépôts publics. | `gh-push-protection` | f43 | Stops you from pushing secrets to public repositories on GitHub | 50% |
| | |  | f45 | Scanning for generic patterns and push protection must be enabled in your repository's security settings or security configuration for this to work. | 25% |
| 30 | Ton premier geste : la révoquer chez le service qui l'a créée, puis créer une nouvelle clé. | `gh-secret-fuite` | f51 | The most important remediation step is revoking the secret with the secret's provider. | 18% |
| | |  | f49 | You should consider any leaked secret to be immediately compromised and it is essential that you undertake proper remediation steps, such as revoking the secret. | 0% |
| 31 | Retire le secret de tous les commits qui le contiennent. | `gh-push-ligne` | f47 | To resolve a blocked push, you must remove the secret from all of the commits it appears in. | 60% |
| | |  | f48 | To commit the changes, run git commit --amend --all. This updates the original commit that introduced the secret instead of creating a new commit. | 20% |
| 32 | Corrige le commit avec . | `gh-push-ligne` | f48 | To commit the changes, run git commit --amend --all. This updates the original commit that introduced the secret instead of creating a new commit. | 100% |
| | |  | f44 | you are still protected from accidentally pushing secrets thanks to push protection for users, which is on by default for your user account. | 0% |
| 33 | **Cause :** ce contrôle n'a pas réussi dans ce dépôt depuis sept jours. | `gh-checks-depannage` | f21 | A required status check must have completed successfully in the chosen repository during the past seven days. | 62% |
| | |  | f22 | If required status checks have not passed, pushing to a protected branch returns an error similar to this. | 25% |
| 34 | Ou bien tu cherches le nom du fichier : il faut le nom du job. | `gh-regles-depannage` | f20 | Workflow: The name format is <job name>. | 33% |
| 35 | Donne aussi un nom différent à chaque job, sinon tes pull requests peuvent rester bloquées. | `gh-branches-protegees` | f9 | Using the same job name in multiple workflows can cause ambiguous status check results and block pull requests from being merged. | 33% |
| | |  | f4 | People, teams, and apps that have permission to push to a protected branch will still need to create a pull request when pull requests are required. | 17% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- lecon.mdx:51
