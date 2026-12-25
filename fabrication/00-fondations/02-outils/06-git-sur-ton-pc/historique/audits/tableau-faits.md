# Tableau des faits — historique

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est la salle d'embarquement où tu places les modifications choisies avec pour le prochain commit. | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 12% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 0% |
| 2 | Un pointeur nommé **HEAD** (prononcer « hèd ») désigne le commit actuel sur lequel tu travailles. | `git-doc-status` | f1 | Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git… | 20% |
| 3 | Un pointeur nommé **HEAD** (prononcer « hèd ») désigne le commit actuel sur lequel tu travailles. | `git-doc-show` | f15 | The names of objects to show (defaults to HEAD). | 10% |
| | |  | f14 | For commits it shows the log message and textual diff. | 10% |
| 4 | ### Voir la carte des fichiers avec La commande dresse l'état des lieux entre ces trois zones. | `git-doc-status` | f1 | Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git… | 20% |
| 5 | Enfin, elle signale les fichiers **untracked** (non suivis) qui ne sont pas ignorés. | `git-doc-status` | f1 | Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git… | 57% |
| 6 | Git copie un fichier dans la staging area au moment exact où tu lances . | `pro-git-enregistrer` | f4 | En fait, Git indexe un fichier dans son état au moment où la commande git add est lancée. | 50% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 38% |
| 7 | Si tu modifies encore ce fichier ensuite sur ton disque, il apparaît deux fois. | `pro-git-enregistrer` | f4 | En fait, Git indexe un fichier dans son état au moment où la commande git add est lancée. | 50% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 12% |
| 8 | Une version est prête pour le commit, et une version plus récente attend dans le working tree. | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 29% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 0% |
| 9 | Ajoute l'option (ou ) pour obtenir un résumé compact. | `pro-git-enregistrer` | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 20% |
| | |  | f3 | Les nouveaux fichiers qui ne sont pas suivis sont précédés de ??, les fichiers nouveaux et indexés sont précédés de A, les fichiers modifiés de M et ainsi de suite. | 0% |
| 10 | Ajoute l'option (ou ) pour obtenir un résumé compact. | `git-doc-status` | f1 | Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git… | 0% |
| 11 | Chaque ligne commence alors par deux colonnes d'état : - La colonne de gauche indique l'état dans la staging area. | `pro-git-enregistrer` | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 62% |
| | |  | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 23% |
| 12 | - La colonne de droite indique l'état dans le working tree. | `pro-git-enregistrer` | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 50% |
| | |  | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 50% |
| 13 | Les codes les plus fréquents sont (nouveau fichier indexé), (fichier modifié) et (non suivi). | `pro-git-enregistrer` | f3 | Les nouveaux fichiers qui ne sont pas suivis sont précédés de ??, les fichiers nouveaux et indexés sont précédés de A, les fichiers modifiés de M et ainsi de suite. | 75% |
| | |  | f4 | En fait, Git indexe un fichier dans son état au moment où la commande git add est lancée. | 38% |
| 14 | Pour voir les lignes exactes ajoutées, modifiées ou supprimées, utilise . | `pro-git-enregistrer` | f5 | Là où git status répond de manière générale à ces questions, git diff montre les lignes exactes qui ont été ajoutées, modifiées ou effacées — le patch en somme. | 71% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 0% |
| 15 | Lancée sans argument, compare ton working tree à la staging area. | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 86% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 29% |
| 16 | Lancée sans argument, compare ton working tree à la staging area. | `git-doc-diff` | f7 | This form is to view the changes you staged for the next commit relative to the named <commit>. Typically you would want comparison with the latest commit, so if you do not give <commit>, it defaults to HEAD. | 14% |
| | |  | f8 | --staged is a synonym of --cached. | 0% |
| 17 | Elle montre uniquement les modifications qui ne sont pas encore prêtes pour le prochain commit. | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 29% |
| | |  | f4 | En fait, Git indexe un fichier dans son état au moment où la commande git add est lancée. | 14% |
| 18 | Pour vérifier ce qui partira au prochain , ajoute l'option (synonyme de ). | `pro-git-enregistrer` | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 0% |
| | |  | f3 | Les nouveaux fichiers qui ne sont pas suivis sont précédés de ??, les fichiers nouveaux et indexés sont précédés de A, les fichiers modifiés de M et ainsi de suite. | 0% |
| 19 | Pour vérifier ce qui partira au prochain , ajoute l'option (synonyme de ). | `git-doc-diff` | f7 | This form is to view the changes you staged for the next commit relative to the named <commit>. Typically you would want comparison with the latest commit, so if you do not give <commit>, it defaults to HEAD. | 33% |
| | |  | f8 | --staged is a synonym of --cached. | 33% |
| 20 | La commande compare la staging area au dernier commit ( ). | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 67% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 33% |
| 21 | La commande compare la staging area au dernier commit ( ). | `git-doc-diff` | f7 | This form is to view the changes you staged for the next commit relative to the named <commit>. Typically you would want comparison with the latest commit, so if you do not give <commit>, it defaults to HEAD. | 50% |
| | |  | f8 | --staged is a synonym of --cached. | 0% |
| 22 | ### Parcourir le passé avec et Une fois les commits enregistrés, affiche la liste des commits passés. | `pro-git-historique` | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 25% |
| | |  | f10 | Option de convenance correspondant à --pretty=oneline --abbrev-commit | 12% |
| 23 | Par défaut, elle remonte le temps en ordre chronologique inversé, du plus récent au plus ancien. | `pro-git-historique` | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 50% |
| | |  | f12 | En vérité, il est peu probable que vous utilisiez cette option, parce que Git injecte par défaut sa sortie dans un outil de pagination qui permet de la visualiser page à page. | 12% |
| 24 | Chaque entrée montre un **hash** (identifiant unique en SHA-1), l'auteur, la date et le message. | `pro-git-historique` | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 40% |
| | |  | f10 | Option de convenance correspondant à --pretty=oneline --abbrev-commit | 30% |
| 25 | Deux options le rendent lisible d'un coup d'œil : - affiche chaque commit sur une seule ligne avec son hash abrégé et son titre. | `pro-git-historique` | f10 | Option de convenance correspondant à --pretty=oneline --abbrev-commit | 40% |
| | |  | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 0% |
| 26 | - (ou , ) limite l'affichage aux N derniers commits. | `pro-git-historique` | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 25% |
| | |  | f10 | Option de convenance correspondant à --pretty=oneline --abbrev-commit | 0% |
| 27 | - (ou , ) limite l'affichage aux N derniers commits. | `git-doc-log` | f11 | Limit the output to the first <number> commits that would be shown. | 50% |
| 28 | Pour ouvrir un commit précis, lance avec le hash abrégé trouvé dans . | `git-doc-show` | f14 | For commits it shows the log message and textual diff. | 14% |
| | |  | f13 | Shows one or more objects (blobs, trees, tags and commits). | 0% |
| 29 | Sans argument, affiche . | `git-doc-show` | f13 | Shows one or more objects (blobs, trees, tags and commits). | 50% |
| | |  | f15 | The names of objects to show (defaults to HEAD). | 50% |
| 30 | Il montre les informations du commit, son message complet, puis le diff exact des changements. | `git-doc-show` | f14 | For commits it shows the log message and textual diff. | 33% |
| | |  | f13 | Shows one or more objects (blobs, trees, tags and commits). | 0% |
| 31 | **Cause :** sans option compare le working tree à la staging area. | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 71% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 29% |
| 32 | **Correction :** Utilise pour comparer la staging area au dernier commit ( ) : **Symptôme :** Tu tapes et ton écran affiche ou en bas, sans rendre l'invite de commande. | `git-doc-diff` | f7 | This form is to view the changes you staged for the next commit relative to the named <commit>. Typically you would want comparison with the latest commit, so if you do not give <commit>, it defaults to HEAD. | 13% |
| | |  | f8 | --staged is a synonym of --cached. | 0% |
| 33 | **Cause :** Git envoie par défaut les sorties longues dans un outil de pagination (souvent ). | `pro-git-historique` | f12 | En vérité, il est peu probable que vous utilisiez cette option, parce que Git injecte par défaut sa sortie dans un outil de pagination qui permet de la visualiser page à page. | 44% |
| | |  | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 22% |
| 34 | Tu peux aussi limiter la sortie avec ou . | `git-doc-log` | f11 | Limit the output to the first <number> commits that would be shown. | 25% |
| 35 | #### À retenir - compare le working tree, la staging area et . | `git-doc-status` | f1 | Displays paths that have differences between the index file and the current HEAD commit, paths that have differences between the working tree and the index file, and paths in the working tree that are not tracked by Git… | 33% |
| 36 | - résume cet état sur deux colonnes ( à gauche, à droite, pour non suivi). | `pro-git-enregistrer` | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 56% |
| | |  | f3 | Les nouveaux fichiers qui ne sont pas suivis sont précédés de ??, les fichiers nouveaux et indexés sont précédés de A, les fichiers modifiés de M et ainsi de suite. | 22% |
| 37 | - montre les changements entre le working tree et la staging area ; compare la staging area à . | `pro-git-enregistrer` | f6 | Cette commande compare le contenu du répertoire de travail avec la zone d’index. Le résultat vous indique les modifications réalisées mais non indexées. | 75% |
| | |  | f2 | Il y a deux colonnes d’état - celle de gauche indique l’état de l’index et celle de droite l’état du dossier de travail. | 25% |
| 38 | - montre les changements entre le working tree et la staging area ; compare la staging area à . | `git-doc-diff` | f7 | This form is to view the changes you staged for the next commit relative to the named <commit>. Typically you would want comparison with the latest commit, so if you do not give <commit>, it defaults to HEAD. | 12% |
| | |  | f8 | --staged is a synonym of --cached. | 0% |
| 39 | - liste les commits du plus récent au plus ancien ; et gardent une sortie courte. | `pro-git-historique` | f9 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. Cela signifie que les commits les plus récents apparaissent en premier. | 29% |
| | |  | f12 | En vérité, il est peu probable que vous utilisiez cette option, parce que Git injecte par défaut sa sortie dans un outil de pagination qui permet de la visualiser page à page. | 14% |
| 40 | - liste les commits du plus récent au plus ancien ; et gardent une sortie courte. | `git-doc-log` | f11 | Limit the output to the first <number> commits that would be shown. | 29% |
| 41 | - affiche le message et le diff d'un commit précis (ou de par défaut). | `git-doc-show` | f14 | For commits it shows the log message and textual diff. | 57% |
| | |  | f15 | The names of objects to show (defaults to HEAD). | 29% |

## Termes en gras absents du glossaire

- working tree
- HEAD
- hash

## Sorties de commande sans date de relevé

- aucune
