# Tableau des faits — fusionner

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle prend tout ce qui a changé depuis que leurs histoires se sont séparées. | `git-merge-doc` | f1 | Incorporates changes from the named commits (since the time their histories diverged from the current branch) into the current branch. This command is used by git pull to incorporate changes from another repository and … | 29% |
| | |  | f12 | This is now a synonym for ort. It was an alternative implementation until v2.49.0, but was redirected to mean ort in v2.50.0. The previous recursive strategy was the default strategy for resolving two heads from Git v0.… | 14% |
| 2 | Ensuite, tu lances suivi du nom de la branche à ramener : Lis ces deux lignes ainsi : « je me place sur , puis j'y ramène ». | `pro-git-fusions` | f2 | Tout ce que vous avez à faire est d’extraire la branche dans laquelle vous souhaitez fusionner et lancer la commande git merge: | 21% |
| | |  | f7 | Dans ce cas, Git réalise une simple fusion à trois sources (three-way merge), en utilisant les deux instantanés pointés par les sommets des branches ainsi que leur plus proche ancêtre commun. | 14% |
| 3 | Avec des modifications importantes non enregistrées dans un commit, revenir en arrière après un conflit peut devenir difficile. | `git-merge-doc` | f25 | Running git merge with non-trivial uncommitted changes is discouraged: while possible, it may leave you in a state that is hard to back out of in the case of a conflict. | 75% |
| | |  | f24 | Before applying outside changes, you should get your own work in good shape and committed locally, so it will not be clobbered if there are conflicts. | 17% |
| 4 | Il n'y a rien à mélanger : Git avance simplement le pointeur de C2 jusqu'à C3. | `pro-git-fusions` | f3 | Autrement dit, lorsque l’on cherche à fusionner un commit qui peut être atteint en parcourant l’historique depuis le commit d’origine, Git se contente d’avancer le pointeur car il n’y a pas de travaux divergents à fusio… | 62% |
| | |  | f8 | Au lieu d’avancer simplement le pointeur de branche, Git crée un nouvel instantané qui résulte de la fusion à trois sources et crée automatiquement un nouveau commit qui pointe dessus. | 38% |
| 5 | Elle ne crée aucun nouveau commit. | `git-merge-doc` | f4 | In this case, a new commit is not needed to store the combined history; instead, the HEAD (along with the index) is updated to point at the named commit, without creating an extra merge commit. | 75% |
| | |  | f5 | With --ff, when possible resolve the merge as a fast-forward (only update the branch pointer to match the merged branch; do not create a merge commit). When not possible (when the merged-in history is not a descendant o… | 50% |
| 6 | Il compare le sommet de chaque branche et leur plus proche ancêtre commun, ici C2. | `pro-git-fusions` | f7 | Dans ce cas, Git réalise une simple fusion à trois sources (three-way merge), en utilisant les deux instantanés pointés par les sommets des branches ainsi que leur plus proche ancêtre commun. | 44% |
| | |  | f2 | Tout ce que vous avez à faire est d’extraire la branche dans laquelle vous souhaitez fusionner et lancer la commande git merge: | 11% |
| 7 | Il est spécial, car il a plus d'un parent. | `pro-git-fusions` | f9 | On appelle ceci un commit de fusion (merge commit) qui est spécial en cela qu’il a plus d’un parent. | 75% |
| | |  | f8 | Au lieu d’avancer simplement le pointeur de branche, Git crée un nouvel instantané qui résulte de la fusion à trois sources et crée automatiquement un nouveau commit qui pointe dessus. | 50% |
| 8 | Ses deux parents, C3 et C4, relient les deux branches dans l'historique. | `git-merge-doc` | f10 | Except in a fast-forward merge (see above), the branches to be merged must be tied together by a merge commit that has both of them as its parents. | 60% |
| | |  | f33 | Specifying more than one commit will create a merge with more than two parents (affectionately called an Octopus merge). | 40% |
| 9 | Par défaut, Git fait un fast-forward quand c'est possible, et un merge commit sinon. | `git-merge-doc` | f5 | With --ff, when possible resolve the merge as a fast-forward (only update the branch pointer to match the merged branch; do not create a merge commit). When not possible (when the merged-in history is not a descendant o… | 100% |
| | |  | f13 | With --no-ff, create a merge commit in all cases, even when the merge could instead be resolved as a fast-forward. | 64% |
| 10 | Elle le fait même quand un fast-forward serait possible. | `git-merge-doc` | f13 | With --no-ff, create a merge commit in all cases, even when the merge could instead be resolved as a fast-forward. | 86% |
| | |  | f5 | With --ff, when possible resolve the merge as a fast-forward (only update the branch pointer to match the merged branch; do not create a merge commit). When not possible (when the merged-in history is not a descendant o… | 71% |
| 11 | Sans , quand Git crée un merge commit, il ouvre ton éditeur de texte avec un message déjà rempli. | `git-merge-doc` | f5 | With --ff, when possible resolve the merge as a fast-forward (only update the branch pointer to match the merged branch; do not create a merge commit). When not possible (when the merged-in history is not a descendant o… | 45% |
| | |  | f13 | With --no-ff, create a merge commit in all cases, even when the merge could instead be resolved as a fast-forward. | 45% |
| 12 | Ajoute pour voir toutes les branches, pas seulement la branche courante. | `git-log-doc` | f18 | Pretend as if all the refs in refs/, along with HEAD, are listed on the command line as <commit>. | 29% |
| | |  | f16 | Draw a text-based graphical representation of the commit history on the left hand side of the output. | 0% |
| 13 | Tu la supprimes avec . | `pro-git-fusions` | f2 | Tout ce que vous avez à faire est d’extraire la branche dans laquelle vous souhaitez fusionner et lancer la commande git merge: | 0% |
| | |  | f3 | Autrement dit, lorsque l’on cherche à fusionner un commit qui peut être atteint en parcourant l’historique depuis le commit d’origine, Git se contente d’avancer le pointeur car il n’y a pas de travaux divergents à fusio… | 0% |
| 14 | Quand ta branche suivra une branche en ligne (chapitre GitHub), Git vérifiera plutôt la fusion dans cette branche-là. | `git-branch-doc` | f20 | Delete a branch. The branch must be fully merged in its upstream branch, or in HEAD if no upstream was set with --track or --set-upstream-to. | 20% |
| 15 | Celles qui n'ont pas l'étoile peuvent en général être supprimées sans risque : leurs commits sont déjà ailleurs. | `pro-git-gestion-branches` | f21 | Les branches de cette liste qui ne comportent pas le préfixe * peuvent généralement être effacées sans risque au moyen de git branch -d puisque vous avez déjà intégré leurs modifications dans une autre branche et ne ris… | 58% |
| | |  | f22 | Si vous souhaitez réellement supprimer cette branche et perdre ainsi le travail réalisé, vous pouvez tout de même forcer la suppression avec l’option -D, comme l’indique le message. | 0% |
| 16 | Git ne peut alors pas fusionner proprement : c'est un conflit. | `pro-git-fusions` | f26 | Si vous avez modifié différemment la même partie du même fichier dans les deux branches que vous souhaitez fusionner, Git ne sera pas capable de réaliser proprement la fusion. | 86% |
| | |  | f3 | Autrement dit, lorsque l’on cherche à fusionner un commit qui peut être atteint en parcourant l’historique depuis le commit d’origine, Git se contente d’avancer le pointeur car il n’y a pas de travaux divergents à fusio… | 57% |
| 17 | L'option de nomme la première branche . | `git-init-doc` | f32 | Use <branch-name> for the initial branch in the newly created repository. | 75% |
| 18 | Depuis Git 2.50, ce nom désigne . | `git-merge-doc` | f1 | Incorporates changes from the named commits (since the time their histories diverged from the current branch) into the current branch. This command is used by git pull to incorporate changes from another repository and … | 50% |
| | |  | f12 | This is now a synonym for ort. It was an alternative implementation until v2.49.0, but was redirected to mean ort in v2.50.0. The previous recursive strategy was the default strategy for resolving two heads from Git v0.… | 50% |
| 19 | La ligne donne les parents du merge commit : côté et côté branche. | `git-show-doc` | f28 | If the commit is a merge, and if the pretty-format is not oneline, email or raw, an additional line is inserted before the Author: line. This line begins with "Merge: " and the hashes of ancestral commits are printed, s… | 57% |
| | |  | f29 | Suppress all output from the diff machinery. Useful for commands like git show that show the patch by default | 0% |
| 20 | Sans , un sur une fusion fast-forward ne sert à rien, car aucun merge commit n'est créé. | `git-merge-doc` | f4 | In this case, a new commit is not needed to store the combined history; instead, the HEAD (along with the index) is updated to point at the named commit, without creating an extra merge commit. | 64% |
| | |  | f5 | With --ff, when possible resolve the merge as a fast-forward (only update the branch pointer to match the merged branch; do not create a merge commit). When not possible (when the merged-in history is not a descendant o… | 45% |
| 21 | Comme tous les commits de étaient déjà dans sa branche, Git s'est arrêté tout de suite avec ce message. | `git-merge-doc` | f23 | If all named commits are already ancestors of HEAD, git merge will exit early with the message "Already up to date." | 58% |
| | |  | f1 | Incorporates changes from the named commits (since the time their histories diverged from the current branch) into the current branch. This command is used by git pull to incorporate changes from another repository and … | 25% |
| 22 | Pour une branche sans lien avec un dépôt en ligne, exige qu'elle soit fusionnée dans la branche courante. | `git-branch-doc` | f20 | Delete a branch. The branch must be fully merged in its upstream branch, or in HEAD if no upstream was set with --track or --set-upstream-to. | 22% |
| 23 | **Correction :** Fusionne d'abord, vérifie, puis supprime : Le message propose , qui force la suppression. | `pro-git-gestion-branches` | f22 | Si vous souhaitez réellement supprimer cette branche et perdre ainsi le travail réalisé, vous pouvez tout de même forcer la suppression avec l’option -D, comme l’indique le message. | 30% |
| | |  | f21 | Les branches de cette liste qui ne comportent pas le préfixe * peuvent généralement être effacées sans risque au moyen de git branch -d puisque vous avez déjà intégré leurs modifications dans une autre branche et ne ris… | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
