# Tableau des faits — cherry-pick

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Fusionner la branche prendrait toutes ses modifications, catalogue inachevé compris. | `pro-git-patchs` | f8 | Cela peut être utile pour prendre un ou deux commits sur une branche individuellement plutôt que fusionner dans la branche, ce qui prend toutes les modifications. | 50% |
| | |  | f9 | La commande git rebase est simplement un cherry-pick automatisé. | 0% |
| 2 | Il l'enregistre ensuite comme un nouveau commit, au bout de la branche où tu te trouves. | `git-glossary` | f1 | In SCM jargon, "cherry pick" means to choose a subset of changes out of a series of changes (typically commits) and record them as a new series of changes on top of a different codebase. In Git, this is performed by the… | 75% |
| | |  | f28 | An object which contains the information about a particular revision, such as parents, committer, author, date and the tree object | 12% |
| 3 | Pro Git le juge très utile quand une branche contient plusieurs commits et que tu n'en veux qu'un. | `pro-git-maintenance` | f6 | C’est très utile si on a un certain nombre de commits sur une branche thématique et que l’on veut n’en intégrer qu’un seul | 69% |
| | |  | f4 | La même modification que celle introduite en e43a6 est tirée mais vous obtenez une nouvelle valeur de SHA-1 car les dates d’application sont différentes. | 15% |
| 4 | Un correctif urgent peut ainsi être repris directement sur la branche principale. | `atlassian-cherry-pick` | f24 | Le commit de ce nouveau patch peut être directement sélectionné dans la branche principale (Main) pour corriger le bug avant qu'il ne touche plus d'utilisateurs. | 67% |
| | |  | f25 | La sélection de commits peut entraîner des doublons, et les merges traditionnels lui sont souvent préférés. | 11% |
| 5 | Elle désigne les commits atteints depuis en remontant de commit en commit, sauf ceux atteints depuis . | `git-revisions` | f22 | you can ask for commits that are reachable from r2 excluding those that are reachable from r1 by ^r1 r2 and it can be written as r1..r2. | 38% |
| 6 | Puis il essaie de l'appliquer sur la branche où tu te trouves. | `pro-git-maintenance` | f5 | Cela consiste à prendre le patch qui a été introduit lors d’une validation et à essayer de l’appliquer sur la branche sur laquelle on se trouve. | 40% |
| | |  | f6 | C’est très utile si on a un certain nombre de commits sur une branche thématique et que l’on veut n’en intégrer qu’un seul | 20% |
| 7 | Git enregistre un nouveau commit pour chaque commit repris. | `git-cherry-pick-doc` | f2 | Given one or more existing commits, apply the change each one introduces, recording a new commit for each. | 67% |
| | |  | f12 | to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. | 50% |
| 8 | Git identifie chaque objet par le SHA-1 de son contenu. | `git-glossary` | f27 | The unit of storage in Git. It is uniquely identified by the SHA-1 of its contents. Consequently, an object cannot be changed. | 67% |
| | |  | f1 | In SCM jargon, "cherry pick" means to choose a subset of changes out of a series of changes (typically commits) and record them as a new series of changes on top of a different codebase. In Git, this is performed by the… | 17% |
| 9 | Or le contenu d'un commit inclut ses parents, son auteur, la personne qui l'a enregistré et une date. | `git-glossary` | f28 | An object which contains the information about a particular revision, such as parents, committer, author, date and the tree object | 40% |
| | |  | f1 | In SCM jargon, "cherry pick" means to choose a subset of changes out of a series of changes (typically commits) and record them as a new series of changes on top of a different codebase. In Git, this is performed by the… | 20% |
| 10 | Pro Git ajoute que la date d'application change. | `pro-git-maintenance` | f4 | La même modification que celle introduite en e43a6 est tirée mais vous obtenez une nouvelle valeur de SHA-1 car les dates d’application sont différentes. | 50% |
| | |  | f7 | Un picorage dans Git ressemble à un rebasage appliqué à un commit unique. | 17% |
| 11 | C'est ce que demande la documentation. | `git-cherry-pick-doc` | f3 | This requires your working tree to be clean (no modifications from the HEAD commit). | 67% |
| | |  | f11 | Apply the changes introduced by the fifth and third last commits pointed to by master and create 2 new commits with these changes. | 33% |
| 12 | Git crée un nouveau commit pour chaque commit nommé. | `git-cherry-pick-doc` | f2 | Given one or more existing commits, apply the change each one introduces, recording a new commit for each. | 50% |
| | |  | f11 | Apply the changes introduced by the fifth and third last commits pointed to by master and create 2 new commits with these changes. | 33% |
| 13 | Par défaut, il ne prend pas les commits situés entre eux. | `git-cherry-pick-doc` | f10 | Sets of commits can be passed but no traversal is done by default, as if the --no-walk option was specified | 67% |
| | |  | f2 | Given one or more existing commits, apply the change each one introduces, recording a new commit for each. | 17% |
| 14 | ### Garder la trace de l'origine : l'option L'option ajoute une ligne à la fin du message, qui nomme le commit d'origine. | `git-cherry-pick-doc` | f12 | to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. | 45% |
| | |  | f2 | Given one or more existing commits, apply the change each one introduces, recording a new commit for each. | 9% |
| 15 | La documentation la déconseille depuis ta branche privée : la personne qui reçoit le commit n'en tire rien. | `git-cherry-pick-doc` | f13 | Do not use this option if you are cherry-picking from your private branch because the information is useless to the recipient. | 55% |
| | |  | f3 | This requires your working tree to be clean (no modifications from the HEAD commit). | 18% |
| 16 | La trace peut servir entre deux branches que d'autres voient, par exemple pour reporter un correctif sur une ancienne version. | `git-cherry-pick-doc` | f14 | If on the other hand you are cherry-picking between two publicly visible branches (e.g. backporting a fix to a maintenance branch for an older release from a development branch), adding this information can be useful. | 62% |
| | |  | f10 | Sets of commits can be passed but no traversal is done by default, as if the --no-walk option was specified | 15% |
| 17 | La documentation précise que cette ligne n'est ajoutée qu'en l'absence de conflit. | `git-cherry-pick-doc` | f12 | to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. | 25% |
| | |  | f3 | This requires your working tree to be clean (no modifications from the HEAD commit). | 12% |
| 18 | La branche et HEAD, le repère de Git qui indique où tu te trouves, restent sur le dernier commit réussi. | `git-cherry-pick-doc` | f15 | The current branch and HEAD pointer stay at the last commit successfully made. | 60% |
| | |  | f12 | to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. | 30% |
| 19 | Les fichiers en conflit contiennent la description du conflit, entre les marqueurs habituels et . | `git-cherry-pick-doc` | f16 | The working tree files will include a description of the conflict bracketed by the usual conflict markers <<<<<<< and >>>>>>>. | 100% |
| | |  | f10 | Sets of commits can be passed but no traversal is done by default, as if the --no-walk option was specified | 14% |
| 20 | Soit tu résous le conflit, tu fais sur le fichier, puis . | `git-cherry-pick-doc` | f12 | to the original commit message in order to indicate which commit this change was cherry-picked from. This is done only for cherry picks without conflicts. | 17% |
| | |  | f15 | The current branch and HEAD pointer stay at the last commit successfully made. | 17% |
| 21 | Soit tu abandonnes avec : Git revient à l'état d'avant. | `git-cherry-pick-doc` | f19 | Cancel the operation and return to the pre-sequence state. | 67% |
| | |  | f20 | cancel the cherry-pick. In other words, return to the pre-cherry-pick state, preserving any local modifications you had in the working tree. | 50% |
| 22 | Une troisième option, , saute le commit en cours et continue avec les suivants. | `git-cherry-pick-doc` | f21 | Skip the current commit and continue with the rest of the sequence. | 57% |
| | |  | f13 | Do not use this option if you are cherry-picking from your private branch because the information is useless to the recipient. | 29% |
| 23 | Il peut créer des doublons, et on lui préfère souvent une fusion classique. | `atlassian-cherry-pick` | f25 | La sélection de commits peut entraîner des doublons, et les merges traditionnels lui sont souvent préférés. | 100% |
| | |  | f24 | Le commit de ce nouveau patch peut être directement sélectionné dans la branche principale (Main) pour corriger le bug avant qu'il ne touche plus d'utilisateurs. | 12% |
| 24 | Quand elle est prête, fusionne-la. | `pro-git-patchs` | f8 | Cela peut être utile pour prendre un ou deux commits sur une branche individuellement plutôt que fusionner dans la branche, ce qui prend toutes les modifications. | 0% |
| | |  | f9 | La commande git rebase est simplement un cherry-pick automatisé. | 0% |
| 25 | Pro Git le décrit comme un cherry-pick automatisé. | `pro-git-patchs` | f9 | La commande git rebase est simplement un cherry-pick automatisé. | 57% |
| | |  | f8 | Cela peut être utile pour prendre un ou deux commits sur une branche individuellement plutôt que fusionner dans la branche, ce qui prend toutes les modifications. | 29% |
| 26 | **Symptôme :** tu lances un cherry-pick, et Git refuse avec l'un de ces deux messages (relevés le 25 décembre 2026) : **Cause :** ton dossier de travail n'est pas propre. | `git-cherry-pick-doc` | f3 | This requires your working tree to be clean (no modifications from the HEAD commit). | 29% |
| | |  | f11 | Apply the changes introduced by the fifth and third last commits pointed to by master and create 2 new commits with these changes. | 24% |
| 27 | Git revient à l'état d'avant toute la série. | `git-cherry-pick-doc` | f19 | Cancel the operation and return to the pre-sequence state. | 67% |
| | |  | f20 | cancel the cherry-pick. In other words, return to the pre-cherry-pick state, preserving any local modifications you had in the working tree. | 50% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
