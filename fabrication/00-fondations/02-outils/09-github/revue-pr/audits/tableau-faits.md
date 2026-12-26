# Tableau des faits — revue-pr

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Elle sert à attraper les bugs et les problèmes tôt, avant qu'ils n'arrivent sur la branche principale. | `gh-about-prs` | f1 | Catch bugs and problems early, before they reach the main branch. | 80% |
| | |  | f4 | Commits shows how the branch changed over time. | 10% |
| 2 | Toute personne qui a l'accès en lecture au dépôt peut relire et commenter. | `gh-reviews-ref` | f5 | Anyone with read access can review and comment on proposed changes, helping teams maintain code quality and share knowledge. | 88% |
| 3 | Depuis janvier 2026, une nouvelle page « Files changed » s'affiche par défaut. | `gh-changelog-files-changed` | f63 | is rolling out as the default experience to all users! 🎉 This improved experience is designed to be familiar to our existing pull request users, but offers better performance, accessibility, and user productivity. If yo… | 89% |
| 4 | ### Où lire les changements Une pull request a plusieurs onglets : \| Onglet \| Ce qu'il montre \| \| --- \| --- \| \| « Conversation » \| La description, les commentaires, les relectures et le fil de l'activité \| \| «… | `gh-about-prs` | f4 | Commits shows how the branch changed over time. | 21% |
| | |  | f3 | Conversation shows the description, comments, reviews, and a timeline of activity. | 18% |
| 5 | Coche « Viewed » sur un fichier relu : il se replie. | `gh-reviewing` | f14 | After reviewing a file, mark it as Viewed to collapse it and track your progress. | 60% |
| | |  | f6 | On the pull request, click Files changed. | 0% |
| 6 | Pour plusieurs lignes, clique sur le premier numéro, Maj + clic sur le dernier, puis sur son icône bleue. | `gh-reviewing` | f8 | To select a range of lines, click the line number of the first line you want to comment on, then either drag down to the final line, or hold down Shift and click on the last line number. | 64% |
| | |  | f59 | You can then click the blue comment icon on the last line you want to comment on. | 36% |
| 7 | Regrouper évite d'envoyer une notification par remarque. | `gh-commenting` | f13 | Anyone watching the pull request or repository will receive a notification of your comments. Batching your comments avoids sending multiple notifications. | 60% |
| | |  | f12 | If you only want to add this one comment, click Comment. | 0% |
| 8 | Jusqu'à l'envoi, ces commentaires sont en attente : toi seul les vois, et tu peux les modifier. | `gh-reviewing` | f11 | Before you submit your review, your line comments are pending and only visible to you. You can edit pending comments anytime before you submit your review. | 44% |
| | |  | f8 | To select a range of lines, click the line number of the first line you want to comment on, then either drag down to the final line, or hold down Shift and click on the last line number. | 11% |
| 9 | Tu y modifies la ligne pour montrer celle que tu proposes. | `gh-quickstart-review` | f56 | In the comment toolbar, click to insert a suggestion block, then edit the code inside it to show your proposed change. | 20% |
| | |  | f16 | Select a decision, then click Submit review: | 0% |
| 10 | Elle tape un message de commit court, puis clique sur « Commit changes ». | `gh-feedback` | f58 | In the commit message field, type a short, meaningful commit message that describes the change you made to the file or files. Click Commit changes. | 100% |
| | |  | f23 | To apply the change in its own commit, click Commit suggestion. | 29% |
| 11 | Il faut l'accès en écriture au dépôt. | `gh-feedback` | f57 | You can apply these suggested changes directly in a pull request if you have write access to the repository. | 75% |
| | |  | f23 | To apply the change in its own commit, click Commit suggestion. | 0% |
| 12 | GitHub crée alors un commit sur la branche de la pull request, et le relecteur en devient co-auteur. | `gh-feedback` | f24 | Applying one suggested change or a batch of suggested changes creates a single commit on the compare branch of the pull request. | 50% |
| | |  | f25 | Each person who suggested a change included in the commit will be a co-author of the commit. | 20% |
| 13 | ### Envoyer ta relecture : trois décisions Quand tu as tout relu, clique sur « Submit review ». | `gh-quickstart-review` | f16 | Select a decision, then click Submit review: | 20% |
| | |  | f22 | When you know the exact change you'd like, suggest it so the author can apply it in one click. | 10% |
| 14 | Une page de la doc place ce premier bouton au-dessus du code modifié, sous le nom « Review changes ». | `gh-reviewing` | f15 | Above the changed code, click Review changes. | 50% |
| | |  | f7 | Hover over the line of code where you'd like to add a comment, and click the blue comment icon. | 8% |
| 15 | Écris un court résumé, choisis une décision, puis clique de nouveau sur « Submit review » pour l'envoyer. | `gh-commenting` | f64 | When you're finished, click Submit review, leave a summary of your review, and click Submit review. | 55% |
| | |  | f12 | If you only want to add this one comment, click Comment. | 18% |
| 16 | Les trois décisions : \| Décision \| Sens \| \| --- \| --- \| \| « Comment » \| Un avis général, sans approuver ni demander de changement \| \| « Approve » \| Tu approuves la fusion des changements proposés \| \| « Requ… | `gh-reviewing` | f17 | Select Comment to leave general feedback without explicitly approving the changes or requesting additional changes. | 26% |
| | |  | f18 | Select Approve to submit your feedback and approve merging the changes proposed in the pull request. | 22% |
| 17 | Il n'empêche la fusion que si le dépôt a une règle qui l'exige. | `gh-reviewing` | f20 | The Request changes option is purely informational and will not prevent merging unless a ruleset or classic branch protection rule is configured with the "require a pull request" option. | 100% |
| | |  | f18 | Select Approve to submit your feedback and approve merging the changes proposed in the pull request. | 20% |
| 18 | Enfin, l'auteur d'une pull request ne peut pas l'approuver lui-même. | `gh-reviewing` | f21 | Pull request authors cannot approve their own pull requests. | 56% |
| | |  | f6 | On the pull request, click Files changed. | 22% |
| 19 | Pro Git note que c'est le même qu'avec . | `pro-git-contribution` | f54 | Comme on peut continuer à pousser sur la branche thématique même après l’ouverture de la requête de tirage | 50% |
| | |  | f55 | En équivalent git diff, cela montre automatiquement la même chose que la commande git diff master | 50% |
| 20 | Koffi est de nouveau prévenu et voit les points réglés. | `pro-git-contribution` | f30 | Le propriétaire du projet sera notifié à nouveau des modifications du contributeur et pourra voir que les problèmes ont été réglés quand il visitera la page de la requête de tirage. | 50% |
| | |  | f29 | Alors que par courriel, il faudrait retravailler les séries de commit et les soumettre à nouveau à la liste de diffusion, avec GitHub il suffit de soumettre les correctifs sur la branche thématique et de la repousser. | 17% |
| 21 | L'auteure de la pull request a ce droit. | `gh-commenting` | f13 | Anyone watching the pull request or repository will receive a notification of your comments. Batching your comments avoids sending multiple notifications. | 50% |
| | |  | f28 | You can resolve a conversation in a pull request if you opened the pull request or if you have write access to the repository where the pull request was opened. | 50% |
| 22 | Après de gros changements, elle peut aussi redemander une relecture. | `gh-feedback` | f26 | For example, you can re-request a review after you've made substantial changes to your pull request. | 71% |
| | |  | f57 | You can apply these suggested changes directly in a pull request if you have write access to the repository. | 14% |
| 23 | Fusionner demande les droits d'écriture. | `gh-merges` | f34 | To merge pull requests, you must have write permissions in the repository. | 75% |
| | |  | f32 | Preserves every commit from the pull request branch and adds an explicit merge point. | 0% |
| 24 | Il descend en bas de la pull request : 1. | `gh-merging` | f41 | Scroll down to the bottom of the pull request. Depending on the merge options enabled for your repository, choose a merge method: | 75% |
| | |  | f42 | Merge all commits into the base branch by clicking Merge pull request. If the option is not shown, click the merge dropdown menu and select Create a merge commit. | 50% |
| 25 | Seules les méthodes autorisées par le dépôt apparaissent. | `gh-merging` | f41 | Scroll down to the bottom of the pull request. Depending on the merge options enabled for your repository, choose a merge method: | 20% |
| | |  | f44 | Optionally, delete the branch. This keeps the list of branches in your repository tidy. | 20% |
| 26 | GitHub utilise , que tu as vu au chapitre 7. | `gh-merges` | f39 | Always updates the committer information and creates new commit SHAs, whereas git rebase does not change the committer information when the rebase happens on top of an ancestor commit. | 33% |
| | |  | f61 | When you squash and merge, GitHub generates a default commit message that you can edit. | 33% |
| 27 | Il convient aux branches courtes : continuer une branche après son squash rend les conflits plus probables. | `gh-merges` | f62 | If you keep working on the same head branch after a squash merge, later pull requests can include commits that were already squashed into the base branch. This can make merge conflicts more likely | 40% |
| | |  | f36 | Choose this strategy when a pull request represents one logical change, especially if the branch includes many small fixup commits. | 20% |
| 28 | - Rebase : chaque commit est ajouté un par un sur , sans merge commit, avec toujours de nouveaux hash. | `gh-merges` | f38 | When you select the Rebase and merge option on a pull request, all commits from the topic branch (or head branch) are added onto the base branch individually without a merge commit. | 62% |
| | |  | f39 | Always updates the committer information and creates new commit SHAs, whereas git rebase does not change the committer information when the rebase happens on top of an ancestor commit. | 62% |
| 29 | Après un , Koffi lance : Avec « Create a merge commit » (Koffi a tapé son propre message), sortie relevée le 26 décembre 2026 : Avec « Squash and merge » (message modifiable, ici le titre de la pull request) : Avec « Re… | `gh-merges` | f66 | The default message can include the pull request title, pull request description, or commit information, depending on repository settings and the number of commits in the pull request. | 25% |
| | |  | f35 | When you select the Squash and merge option on a pull request, the pull request's commits are squashed into a single commit. | 21% |
| 30 | ### Supprimer la branche Supprimer la branche après la fusion est facultatif, mais garde la liste des branches en ordre. | `gh-merging` | f44 | Optionally, delete the branch. This keeps the list of branches in your repository tidy. | 70% |
| | |  | f41 | Scroll down to the bottom of the pull request. Depending on the merge options enabled for your repository, choose a merge method: | 10% |
| 31 | « Restore branch » fait revenir la branche en cas d'erreur. | `gh-delete-branch` | f48 | Near the bottom of the pull request, click Restore branch. | 43% |
| | |  | f47 | If you have write access in a repository, you can delete branches that are associated with closed or merged pull requests. You cannot delete branches that are associated with open pull requests. | 14% |
| 32 | Dis aussi ce qui est bien fait. | `google-review-comments` | f52 | If you see things you like in the CL, comment on those too! | 75% |
| | |  | f50 | One way to do this is to be sure that you are always making comments about the code and never making comments about the developer. | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
