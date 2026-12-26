# Tableau des faits — workflows-branches

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Selon le programme DORA de Google Cloud, les branches de longue durée demandent des fusions plus grosses et plus complexes. | `dora-trunk` | f27 | In this approach, developers make changes to long-lived branches. These changes require bigger and more complex merge events when compared to trunk-based development. | 50% |
| | |  | f28 | Have three or fewer active branches in the application’s code repository. Merge branches to trunk at least once a day. | 17% |
| 2 | Selon Atlassian, elles risquent aussi de dévier de la branche principale et de créer des mises à jour en conflit. | `atlassian-gitflow` | f44 | Ces branches de fonctionnalités au long cours nécessitent une plus grande collaboration lors du merge, car elles risquent davantage de dévier de la branche « trunk ». Elles peuvent également introduire des mises à jour … | 64% |
| | |  | f42 | Gitflow est un workflow Git hérité qui constituait à l'origine une stratégie novatrice et disruptive pour gérer les branches Git. Il a perdu en popularité au profit des workflows basés sur le tronc, qui sont désormais c… | 9% |
| 3 | Pro Git juge ces branches utiles quelle que soit la taille du projet. | `pro-git-workflows` | f12 | Les branches thématiques, elles, sont utiles quelle que soit la taille du projet. Une branche thématique est une branche ayant une courte durée de vie créée et utilisée pour une fonctionnalité ou une tâche particulière. | 67% |
| | |  | f15 | Vous pouvez conserver vos modifications dans ces branches pendant des minutes, des jours ou des mois puis les fusionner quand elles sont prêtes | 33% |
| 4 | Tant que tu ne la fusionnes pas, ton travail n'arrive pas sur la branche par défaut, . | `github-flow` | f3 | By creating a branch, you create a space to work without affecting the default branch. Additionally, you give collaborators a chance to review your work. | 50% |
| | |  | f5 | Your changes will not end up on the default branch until you merge your branch. | 50% |
| 5 | Voici ses étapes, résumées en cinq : 1. | `github-flow` | f1 | GitHub flow is a lightweight, branch-based workflow. | 0% |
| | |  | f2 | To follow GitHub flow, you will need a GitHub account and a repository. | 0% |
| 6 | Le vrai GitHub flow demande donc un compte GitHub et un dépôt. | `github-flow` | f2 | To follow GitHub flow, you will need a GitHub account and a repository. | 57% |
| | |  | f1 | GitHub flow is a lightweight, branch-based workflow. | 29% |
| 7 | Créer et fusionner des branches ne parle à aucun serveur. | `pro-git-workflows` | f16 | Lorsque vous créez et fusionnez des branches, ceci est réalisé uniquement dans votre dépôt Git local et aucune communication avec un serveur n’a lieu. | 67% |
| | |  | f14 | Mais dans Git, créer, développer, fusionner et supprimer des branches plusieurs fois par jour est monnaie courante. | 50% |
| 8 | Dans la communauté Git, ce tronc s'appelle en général depuis 2020 ; avant, on disait . | `tbd-accueil` | f18 | * main for the Git community since 2020 (master with unsavory connotations before) | 56% |
| | |  | f17 | A source-control branching model, where developers collaborate on code in a single branch called ’trunk’* and resist any pressure to create other long-lived development branches by employing documented techniques. | 0% |
| 9 | Git lui-même nomme encore la première branche si tu ne lui donnes pas d'autre nom. | `git-init-doc` | f56 | Use <branch-name> for the initial branch in the newly created repository. If not specified, fall back to the default name (currently master, but this will change to main when Git 3.0 is released). | 50% |
| 10 | Ses branches doivent alors rester courtes et venir du poste d'un seul développeur. | `tbd-accueil` | f19 | You can either do a direct to trunk commit/push (v small teams) or a Pull-Request workflow as long as those feature branches are short-lived and the product of a single dev-workstation | 60% |
| | |  | f17 | A source-control branching model, where developers collaborate on code in a single branch called ’trunk’* and resist any pressure to create other long-lived development branches by employing documented techniques. | 10% |
| 11 | Au-delà, elle risque de devenir une branche de longue durée. | `tbd-branches-courtes` | f23 | Simply put, the branch should only last a couple of days. Any longer than two days, and there is a risk of the branch becoming a long-lived feature branch (the antithesis of trunk-based development). | 100% |
| | |  | f24 | the developer count should stay at one (or two if pair-programming). | 17% |
| 12 | DORA associe de meilleures performances de livraison à plusieurs pratiques, dont deux concernent les branches. | `dora-trunk` | f58 | teams achieve higher levels of software delivery and operational performance (delivery speed, stability, and availability) if they follow these practices: | 82% |
| | |  | f26 | Feature branches typically involve multiple developers and take days or even weeks of work. In contrast, branches in trunk-based development typically last no more than a few hours, with many developers merging their in… | 18% |
| 13 | C'est un vrai changement d'habitude. | `dora-trunk` | f29 | Practicing trunk-based development requires in turn that developers understand how to break their work up into small batches. This is a significant change for developers who aren’t used to working in this way. | 50% |
| | |  | f26 | Feature branches typically involve multiple developers and take days or even weeks of work. In contrast, branches in trunk-based development typically last no more than a few hours, with many developers merging their in… | 0% |
| 14 | Il contrôle que les commits ne cassent pas la construction du projet. | `tbd-accueil` | f20 | If you have more than a couple of developers on the project, you are going to need to hook up a build server to verify that their commits have not broken the build | 40% |
| | |  | f19 | You can either do a direct to trunk commit/push (v small teams) or a Pull-Request workflow as long as those feature branches are short-lived and the product of a single dev-workstation | 20% |
| 15 | Enfin, trunkbaseddevelopment.com défend ce modèle à la place de Git flow et des autres modèles à plusieurs branches longues. | `tbd-accueil` | f21 | You should do Trunk-Based Development instead of GitFlow and other branching models that feature multiple long-running branches | 62% |
| | |  | f17 | A source-control branching model, where developers collaborate on code in a single branch called ’trunk’* and resist any pressure to create other long-lived development branches by employing documented techniques. | 15% |
| 16 | ### Git flow : plus de branches, plus de règles Git flow (écrit aussi Gitflow) vient d'un article de Vincent Driessen publié le 5 janvier 2010. | `nvie-git-flow` | f41 | Vincent Driessen • January 5, 2010 | 40% |
| | |  | f30 | The central repo holds two main branches with an infinite lifetime: master develop | 20% |
| 17 | reçoit le travail destiné à la prochaine version. | `nvie-git-flow` | f34 | First, the release branch is merged into master (since every commit on master is a new release by definition, remember). Next, that commit on master must be tagged for easy future reference to this historical version. F… | 40% |
| | |  | f35 | When a critical bug in a production version must be resolved immediately, a hotfix branch may be branched off from the corresponding tag on the master branch that marks the production version. | 20% |
| 18 | Le tutoriel d'Atlassian appelle la première . | `atlassian-gitflow` | f55 | La branche main stocke l'historique officiel des versions, et la branche develop sert de branche d'intégration pour les fonctionnalités. | 50% |
| | |  | f42 | Gitflow est un workflow Git hérité qui constituait à l'origine une stratégie novatrice et disruptive pour gérer les branches Git. Il a perdu en popularité au profit des workflows basés sur le tronc, qui sont désormais c… | 0% |
| 19 | Autour d'elles vivent trois types de branches temporaires : - une feature branch part de pour une nouvelle fonctionnalité ; - une branche prépare une version. | `nvie-git-flow` | f34 | First, the release branch is merged into master (since every commit on master is a new release by definition, remember). Next, that commit on master must be tagged for easy future reference to this historical version. F… | 33% |
| | |  | f32 | The different types of branches we may use are: Feature branches Release branches Hotfix branches | 27% |
| 20 | Elle est fusionnée dans , ce commit reçoit un tag, puis elle revient dans ; - une branche (correction urgente) part de la version en production, pour un bug grave à corriger tout de suite. | `nvie-git-flow` | f34 | First, the release branch is merged into master (since every commit on master is a new release by definition, remember). Next, that commit on master must be tagged for easy future reference to this historical version. F… | 53% |
| | |  | f35 | When a critical bug in a production version must be resolved immediately, a hotfix branch may be branched off from the corresponding tag on the master branch that marks the production version. | 47% |
| 21 | Elle part donc de , et revient dans et dans . | `atlassian-gitflow` | f42 | Gitflow est un workflow Git hérité qui constituait à l'origine une stratégie novatrice et disruptive pour gérer les branches Git. Il a perdu en popularité au profit des workflows basés sur le tronc, qui sont désormais c… | 0% |
| | |  | f43 | Gitflow peut également être difficile à utiliser avec l'intégration et le développement continus (CI/CD). | 0% |
| 22 | Dans une note de 2020, l'auteur conseille aux équipes qui livrent en continu un workflow plus simple, comme GitHub flow. | `nvie-git-flow` | f37 | If your team is doing continuous delivery of software, I would suggest to adopt a much simpler workflow (like GitHub flow) instead of trying to shoehorn git-flow into your team. | 92% |
| | |  | f30 | The central repo holds two main branches with an infinite lifetime: master develop | 8% |
| 23 | Atlassian dit même présenter Gitflow « à des fins historiques ». | `atlassian-gitflow` | f57 | Ce billet présente Gitflow à des fins historiques. | 57% |
| | |  | f42 | Gitflow est un workflow Git hérité qui constituait à l'origine une stratégie novatrice et disruptive pour gérer les branches Git. Il a perdu en popularité au profit des workflows basés sur le tronc, qui sont désormais c… | 29% |
| 24 | Il peut aussi convenir quand plusieurs versions sont utilisées en même temps. | `nvie-git-flow` | f38 | If, however, you are building software that is explicitly versioned, or if you need to support multiple versions of your software in the wild, then git-flow may still be as good of a fit to your team as it has been to p… | 56% |
| | |  | f39 | Web apps are typically continuously delivered, not rolled back, and you don't have to support multiple versions of the software running in the wild. | 22% |
| 25 | Une application web est en général livrée en continu, sans plusieurs versions à maintenir. | `nvie-git-flow` | f39 | Web apps are typically continuously delivered, not rolled back, and you don't have to support multiple versions of the software running in the wild. | 75% |
| | |  | f38 | If, however, you are building software that is explicitly versioned, or if you need to support multiple versions of your software in the wild, then git-flow may still be as good of a fit to your team as it has been to p… | 38% |
| 26 | Driessen le rappelle : il n'existe pas de solution miracle, regarde ton propre contexte. | `nvie-git-flow` | f40 | To conclude, always remember that panaceas don't exist. Consider your own context. | 75% |
| | |  | f41 | Vincent Driessen • January 5, 2010 | 12% |
| 27 | Un nom court et descriptif montre à tes collègues le travail en cours d'un coup d'œil. | `github-flow` | f4 | A short, descriptive branch name enables your collaborators to see ongoing work at a glance. For example, increase-test-timeout or add-code-of-conduct. | 80% |
| | |  | f9 | After you merge your pull request, delete your branch. This indicates that the work on the branch is complete and prevents you or others from accidentally using old branches. | 20% |
| 28 | Nous te conseillons des minuscules, avec des tirets entre les mots et sans espace : Git refuse les espaces. | `git-check-ref-format` | f47 | They can include slash / for hierarchical (directory) grouping, but no slash-separated component can begin with a dot . or end with the sequence .lock. | 10% |
| | |  | f48 | space, tilde ~, caret ^, or colon : anywhere. | 10% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
