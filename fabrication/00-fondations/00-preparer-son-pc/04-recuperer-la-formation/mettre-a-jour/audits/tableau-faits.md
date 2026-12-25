# Tableau des faits — mettre-a-jour

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Comment fonctionne Quand tu as cloné le dépôt au début de ce chapitre, Git a enregistré l'adresse de GitHub. | `progit-distants` | f4 | Si vous clonez un dépôt, le dépôt distant est automatiquement ajouté sous le nom « origin ». | 27% |
| | |  | f5 | Cette commande s’adresse au dépôt distant et récupère toutes les données de ce projet que vous ne possédez pas encore. | 18% |
| 2 | Il l'a appelée . | `progit-distants` | f4 | Si vous clonez un dépôt, le dépôt distant est automatiquement ajouté sous le nom « origin ». | 0% |
| | |  | f5 | Cette commande s’adresse au dépôt distant et récupère toutes les données de ce projet que vous ne possédez pas encore. | 0% |
| 3 | La commande **git pull** met à jour ta copie locale avec les changements du dépôt distant. | `git-doc-pull` | f1 | Integrate changes from a remote repository into the current branch. | 50% |
| | |  | f2 | if you run git pull with no arguments this defaults to the upstream for the current branch. | 40% |
| 4 | Elle réalise deux actions à la suite : 1. | `git-doc-pull` | f1 | Integrate changes from a remote repository into the current branch. | 0% |
| | |  | f2 | if you run git pull with no arguments this defaults to the upstream for the current branch. | 0% |
| 5 | Elle lance d'abord en coulisses : elle contacte pour télécharger uniquement les nouveaux commits que tu n'as pas encore. | `progit-distants` | f5 | Cette commande s’adresse au dépôt distant et récupère toutes les données de ce projet que vous ne possédez pas encore. | 10% |
| | |  | f4 | Si vous clonez un dépôt, le dépôt distant est automatiquement ajouté sous le nom « origin ». | 0% |
| 6 | À ce stade, tes fichiers sur le disque n'ont pas encore bougé. | `progit-distants` | f5 | Cette commande s’adresse au dépôt distant et récupère toutes les données de ce projet que vous ne possédez pas encore. | 17% |
| | |  | f4 | Si vous clonez un dépôt, le dépôt distant est automatiquement ajouté sous le nom « origin ». | 0% |
| 7 | Elle intègre ensuite ces changements dans les fichiers de ton dossier local. | `git-doc-pull` | f1 | Integrate changes from a remote repository into the current branch. | 33% |
| | |  | f3 | git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. | 17% |
| 8 | Entre dans le dossier cloné, puis tape : Sans autre mot, interroge et met à jour ta version locale avec la version en ligne. | `git-doc-pull` | f3 | git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. | 8% |
| | |  | f1 | Integrate changes from a remote repository into the current branch. | 0% |
| 9 | S'il n'y a pas de divergence locale, il avance directement jusqu'aux nouveaux commits. | `progit-distants` | f4 | Si vous clonez un dépôt, le dépôt distant est automatiquement ajouté sous le nom « origin ». | 0% |
| | |  | f5 | Cette commande s’adresse au dépôt distant et récupère toutes les données de ce projet que vous ne possédez pas encore. | 0% |
| 10 | Tu peux aussi ajouter pour refuser toute fusion si l'historique a divergé. | `git-doc-pull` | f3 | git pull --ff-only will only do "fast-forward" updates: it fails if your local branch has diverged from the remote branch. | 25% |
| | |  | f1 | Integrate changes from a remote repository into the current branch. | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
