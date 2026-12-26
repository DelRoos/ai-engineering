# Tableau des faits — dependabot

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Avant la version 2.32.4, peut les envoyer à un inconnu, avec certaines adresses piégées. | `avis-requests` | f2 | Requests releases prior to 2.32.4 may leak .netrc credentials to third parties for specific maliciously-crafted URLs. | 25% |
| 2 | ### Pourquoi une version épinglée vieillit Épingler une version te protège des bugs et des incompatibilités des nouvelles versions. | `pip-repetable` | f1 | Pinning package versions of your dependencies in the requirements file protects you from bugs or incompatibilities in newly released versions | 60% |
| 3 | Et une faille connue de tous fait de ton projet une cible. | `gh-alertes` | f3 | When your code depends on packages with known security vulnerabilities, you become a target for attackers seeking to exploit your system | 83% |
| | |  | f8 | Information about a fixed version (when available) | 17% |
| 4 | L'option liste les packages dépassés. | `pip-list` | f4 | List outdated packages | 75% |
| 5 | Il réunit trois fonctions. | `gh-demarrage` | f16 | Under "Dependabot", click Enable for Dependabot alerts, Dependabot security updates, and Dependabot version updates. | 67% |
| | |  | f5 | Dependabot alerts: Inform you about vulnerabilities in the dependencies that you use in your repository. | 0% |
| 6 | \| Fonction \| Ce qu'elle fait \| Version proposée \| \| --- \| --- \| --- \| \| Dependabot alerts \| signale une faille connue \| aucune PR : une fiche avec la version corrigée, si elle existe \| \| Dependabot security… | `gh-alertes` | f3 | When your code depends on packages with known security vulnerabilities, you become a target for attackers seeking to exploit your system | 17% |
| | |  | f8 | Information about a fixed version (when available) | 17% |
| 7 | \| Fonction \| Ce qu'elle fait \| Version proposée \| \| --- \| --- \| --- \| \| Dependabot alerts \| signale une faille connue \| aucune PR : une fiche avec la version corrigée, si elle existe \| \| Dependabot security… | `gh-securite` | f14 | Dependabot version updates are automated pull requests that keep your dependencies updated, even when they don’t have any vulnerabilities. | 21% |
| | |  | f12 | Then Dependabot raises a pull request to update the dependency to the minimum version that includes the patch | 17% |
| 8 | \| Fonction \| Ce qu'elle fait \| Version proposée \| \| --- \| --- \| --- \| \| Dependabot alerts \| signale une faille connue \| aucune PR : une fiche avec la version corrigée, si elle existe \| \| Dependabot security… | `gh-versions` | f27 | By default, Dependabot applies a cooldown period of 3 days to version updates, so a new version is not considered for a version update until 3 days after its release. This default cooldown does not apply to security upd… | 17% |
| | |  | f13 | When Dependabot identifies an outdated dependency, it raises a pull request to update the manifest to the latest version of the dependency. | 12% |
| 9 | Elle ne touche pas l'usage courant de , seulement les programmes qui appellent une fonction précise, . | `avis-requests-zip` | f52 | Standard usage of the Requests library is not affected by this vulnerability. Only applications that call extract_zipped_paths() directly are impacted. | 62% |
| | |  | f51 | Upgrade to at least Requests 2.33.0, where the library now extracts files to a non-deterministic location. | 0% |
| 10 | Sous « Dependabot », clique sur « Enable » pour « Dependabot alerts » et « Dependabot security updates ». | `gh-demarrage` | f16 | Under "Dependabot", click Enable for Dependabot alerts, Dependabot security updates, and Dependabot version updates. | 100% |
| | |  | f6 | Dependabot security updates: Automatically raise pull requests to update the dependencies you use that have known security vulnerabilities. | 43% |
| 11 | Il notifie celles qu'il repère ensuite, selon tes réglages. | `gh-alertes` | f55 | when Dependabot is first enabled, GitHub does not send notifications for all vulnerable dependencies found in your repository. Instead, you will receive notifications for new vulnerable dependencies identified after Dep… | 71% |
| | |  | f3 | When your code depends on packages with known security vulnerabilities, you become a target for attackers seeking to exploit your system | 0% |
| 12 | Ouvre l'onglet « Security and quality », puis, à gauche, « Dependabot » et « Vulnerabilities ». | `gh-demarrage` | f56 | In the "Findings" section of the sidebar, select the Dependabot dropdown menu, then click Vulnerabilities. | 62% |
| | |  | f6 | Dependabot security updates: Automatically raise pull requests to update the dependencies you use that have known security vulnerabilities. | 38% |
| 13 | Une liste vide n'est pas une garantie : elles ne voient pas tous les problèmes de sécurité. | `gh-alertes` | f11 | Alerts can't catch every security issue. | 38% |
| | |  | f3 | When your code depends on packages with known security vulnerabilities, you become a target for attackers seeking to exploit your system | 0% |
| 14 | ### Écrire La troisième fonction s'active quand un fichier arrive dans ton dépôt : . | `gh-config-versions` | f17 | You enable Dependabot version updates by committing a dependabot.yml configuration file to your repository. | 12% |
| | |  | f18 | The file must start with version: 2. | 12% |
| 15 | Voici le sens de chaque clé : - est obligatoire et ouvre le fichier. | `gh-config-versions` | f18 | The file must start with version: 2. | 14% |
| | |  | f50 | By default, only direct dependencies that are explicitly defined in a manifest are kept up to date by Dependabot version updates. | 14% |
| 16 | Chaque tiret décrit une famille de dépendances à surveiller. | `gh-fichier` | f20 | updates: Top-level section where you define each package ecosystem to monitor for updates. | 33% |
| | |  | f19 | You must store this file in the .github directory of your repository in the default branch (typically main), at .github/dependabot.yml or .github/dependabot.yaml. | 0% |
| 17 | Avec , Dependabot lit les fichiers , dont . | `gh-ecosystemes` | f21 | Dependabot supports updates to any .txt file. | 50% |
| 18 | Pour , écris : Dependabot va seul dans . | `gh-options` | f23 | For GitHub Actions, use the value /. Dependabot will search the /.github/workflows directory | 33% |
| | |  | f22 | Define directories relative to the root of the repository for most package managers. | 0% |
| 19 | - demande un passage par semaine, le lundi par défaut. | `gh-options` | f24 | Use weekly to run once a week, by default on Monday. | 60% |
| | |  | f26 | If five pull requests with version updates are open, no further pull requests are raised until some of those open requests are merged or closed. | 20% |
| 20 | Quand une version plus récente existe, Dependabot propose de changer ce numéro. | `gh-versions` | f49 | If a more recent version of the action is available, Dependabot will send you a pull request that updates the reference in the workflow file to the latest version. | 38% |
| | |  | f13 | When Dependabot identifies an outdated dependency, it raises a pull request to update the manifest to the latest version of the dependency. | 25% |
| 21 | Dependabot lit le fichier sur la branche par défaut. | `gh-fichier` | f19 | You must store this file in the .github directory of your repository in the default branch (typically main), at .github/dependabot.yml or .github/dependabot.yaml. | 80% |
| | |  | f20 | updates: Top-level section where you define each package ecosystem to monitor for updates. | 0% |
| 22 | Ses premières PR peuvent arriver en quelques minutes. | `gh-pr` | f25 | Dependabot checks for outdated dependencies as soon as it's enabled. You may see new pull requests for version updates within minutes of adding the configuration file | 60% |
| | |  | f48 | When you merge a pull request that contains a security update, the corresponding Dependabot alert is marked as resolved for your repository. | 0% |
| 23 | Il attend que tu en fusionnes ou fermes pour continuer. | `gh-options` | f22 | Define directories relative to the root of the repository for most package managers. | 0% |
| | |  | f23 | For GitHub Actions, use the value /. Dependabot will search the /.github/workflows directory | 0% |
| 24 | Ce délai ne concerne pas les mises à jour de sécurité. | `gh-versions` | f49 | If a more recent version of the action is available, Dependabot will send you a pull request that updates the reference in the workflow file to the latest version. | 40% |
| | |  | f27 | By default, Dependabot applies a cooldown period of 3 days to version updates, so a new version is not considered for a version update until 3 days after its release. This default cooldown does not apply to security upd… | 20% |
| 25 | - Pour les mises à jour de version, il suit par défaut les dépendances écrites dans ton fichier. | `gh-config-versions` | f50 | By default, only direct dependencies that are explicitly defined in a manifest are kept up to date by Dependabot version updates. | 62% |
| | |  | f18 | The file must start with version: 2. | 25% |
| 26 | Le nombre qui change annonce le risque. | `semver` | f29 | le numéro de version MAJEUR quand il y a des changements non rétrocompatibles | 25% |
| | |  | f30 | le numéro de version MINEUR quand il y a des ajouts de fonctionnalités rétrocompatibles | 25% |
| 27 | Et quand le premier nombre est 0, tout peut changer à tout moment. | `semver` | f32 | L’identifiant de version majeure zéro (0.y.z) est destiné au développement initial. Tout PEUT être modifié à tout moment. | 57% |
| | |  | f29 | le numéro de version MAJEUR quand il y a des changements non rétrocompatibles | 14% |
| 28 | L'auteur des PR du robot est , et elles portent le label . | `gh-gerer-pr` | f33 | The author is dependabot, the bot account used by Dependabot. | 50% |
| | |  | f34 | By default, they have the dependencies label. | 50% |
| 29 | C'est la liste de ce qui a changé, jointe au résumé de la PR. | `gh-versions` | f35 | You check that your tests pass, review the changelog and release notes included in the pull request summary, and then merge it. | 20% |
| | |  | f13 | When Dependabot identifies an outdated dependency, it raises a pull request to update the manifest to the latest version of the dependency. | 0% |
| 30 | Il cherche deux choses : - La sécurité : 2.32.4 corrige la faille du , 2.33.0 corrige la seconde. | `requests-historique` | f37 | CVE-2024-47081 Fixed an issue where a maliciously crafted URL and trusted environment will retrieve credentials for the wrong hostname/machine from a netrc file. | 29% |
| | |  | f53 | CVE-2026-25645 requests.utils.extract_zipped_paths now extracts contents to a non-deterministic location to prevent malicious file replacement. | 14% |
| 31 | Sa fusion marque en plus l'alerte comme résolue. | `gh-pr` | f48 | When you merge a pull request that contains a security update, the corresponding Dependabot alert is marked as resolved for your repository. | 40% |
| | |  | f25 | Dependabot checks for outdated dependencies as soon as it's enabled. You may see new pull requests for version updates within minutes of adding the configuration file | 0% |
| 32 | Il arrête de le faire si la PR attend depuis 30 jours. | `gh-gerer-pr` | f59 | If a pull request has not been merged for 30 days, Dependabot will stop rebasing the pull request. | 20% |
| | |  | f33 | The author is dependabot, the bot account used by Dependabot. | 0% |
| 33 | Un workflow lancé par Dependabot ne reçoit pas les secrets habituels du dépôt. | `gh-actions-dependabot` | f36 | this means they receive a read-only GITHUB_TOKEN and do not have access to any secrets that are normally available | 43% |
| 34 | **Cause et correction :** Ouvre d'abord l'onglet « Insights » du dépôt, puis « Dependency Graph » et « Dependabot ». | `gh-versions` | f57 | To check the status of version updates, navigate to the Insights tab of your repository, then select Dependency Graph, and Dependabot. | 36% |
| | |  | f13 | When Dependabot identifies an outdated dependency, it raises a pull request to update the manifest to the latest version of the dependency. | 18% |
| 35 | Tu y vois les familles surveillées et la date de la dernière vérification. | `gh-config-versions` | f58 | This tab shows which package managers Dependabot is configured to monitor and when Dependabot last checked for new versions. | 33% |
| | |  | f50 | By default, only direct dependencies that are explicitly defined in a manifest are kept up to date by Dependabot version updates. | 17% |
| 36 | Dans ce cas seulement, retourne dans « Advanced Security » et clique sur « Enable », à droite de « Dependabot version updates ». | `gh-config-versions` | f46 | click Enable to allow Dependabot to initiate version updates. | 55% |
| | |  | f17 | You enable Dependabot version updates by committing a dependabot.yml configuration file to your repository. | 36% |
| 37 | Fusionne ou ferme une de ses PR : il reprend. | `gh-pause` | f44 | As soon as someone interacts with a Dependabot pull request again, Dependabot will unpause itself: | 33% |
| | |  | f42 | That has at least one Dependabot pull request open for more than 90 days, | 0% |
| 38 | Après ton commit, Dependabot ne fera plus de rebase sur cette PR. | `gh-gerer-pr` | f40 | By default, Dependabot automatically rebases pull requests to resolve any conflicts. | 40% |
| | |  | f59 | If a pull request has not been merged for 30 days, Dependabot will stop rebasing the pull request. | 40% |
| 39 | Pour revenir en arrière, rouvre la PR ou passe toi-même à cette version. | `gh-commandes` | f39 | Closes the pull request and prevents Dependabot from creating any more pull requests for this major version (unless you reopen the pull request or upgrade to this major version yourself). | 14% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
