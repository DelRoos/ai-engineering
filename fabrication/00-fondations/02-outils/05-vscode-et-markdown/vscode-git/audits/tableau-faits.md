# Tableau des faits — vscode-git

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### VS Code pilote simplement en coulisses VS Code intègre la gestion de version avec **Git** sans quitter l'éditeur. | `vscode-scm-overview` | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 50% |
| | |  | f2 | The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them. | 20% |
| 2 | Il lance simplement le programme déjà installé sur ton ordinateur. | `vscode-scm-overview` | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 0% |
| | |  | f2 | The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them. | 0% |
| 3 | L'éditeur et le terminal utilisent le même **dépôt** (*repository*). | `vscode-scm-overview` | f2 | The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them. | 67% |
| | |  | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 17% |
| 4 | Tu peux donc commencer une action dans VS Code et la vérifier au terminal. | `vscode-scm-overview` | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 14% |
| | |  | f2 | The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them. | 14% |
| 5 | Aucun import ni synchronisation n'est nécessaire entre les deux. | `vscode-scm-overview` | f2 | The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them. | 43% |
| | |  | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 0% |
| 6 | Si ton dossier n'a pas encore de dépôt, VS Code propose un bouton **Initialize Repository**. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 67% |
| 7 | D'abord, doit être installé et accessible dans le terminal. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 8 | Ensuite, tu dois configurer ton nom ( ) et ton adresse ( ). | `vscode-scm-overview` | f4 | Configure the name and email recorded in your commits. These values identify the author, not your sign-in credentials: | 20% |
| | |  | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 0% |
| 9 | Ensuite, tu dois configurer ton nom ( ) et ton adresse ( ). | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 10 | Ces réglages identifient l'auteur de tes **commits**. | `vscode-scm-overview` | f4 | Configure the name and email recorded in your commits. These values identify the author, not your sign-in credentials: | 50% |
| | |  | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 25% |
| 11 | ### La vue Source Control ( ) et les badges et Appuie sur sous Windows et Linux pour ouvrir le panneau Git. | `vscode-scm-staging` | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 64% |
| | |  | f14 | Select a file in the Source Control view to open its diff. | 27% |
| 12 | Cette vue s'appelle **Source Control** (contrôle de source). | `vscode-scm-staging` | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 60% |
| | |  | f14 | Select a file in the Source Control view to open its diff. | 60% |
| 13 | Son icône affiche un **badge** numérique avec le nombre de fichiers modifiés. | `vscode-scm-staging` | f9 | The source control icon in the Activity Bar also shows a badge with the number of affected files to give you a quick overview of your uncommitted changes. | 57% |
| | |  | f8 | Notice that changed files are listed with a "U" (untracked), "M" (modified), or "D" (deleted) icon next to them to indicate the type of change. | 43% |
| 14 | Le panneau classe tes fichiers en deux listes : - **Changes** liste les fichiers modifiés, ajoutés ou supprimés qui ne sont pas prêts pour le commit. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 58% |
| | |  | f8 | Notice that changed files are listed with a "U" (untracked), "M" (modified), or "D" (deleted) icon next to them to indicate the type of change. | 17% |
| 15 | - **Staged Changes** liste les fichiers sélectionnés pour le prochain **commit**. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 86% |
| | |  | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 43% |
| 16 | Sauvegarder ( ), mettre en attente et commiter sont trois actions distinctes. | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 57% |
| | |  | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 29% |
| 17 | La sauvegarde écrit seulement tes changements sur le disque. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 18 | La sauvegarde écrit seulement tes changements sur le disque. | `vscode-scm-staging` | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 20% |
| | |  | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 20% |
| 19 | Le fichier apparaît dans , mais rien n'est encore enregistré dans Git. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 12% |
| 20 | Le fichier apparaît dans , mais rien n'est encore enregistré dans Git. | `vscode-scm-staging` | f10 | A file can have both staged and unstaged changes. | 25% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 12% |
| 21 | À droite de chaque fichier, une lettre indique son état : - (*modified*) : ce fichier suivi a été modifié depuis le dernier commit ou la mise en attente. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 20% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 13% |
| 22 | - (*untracked*, **non suivi**) : ce nouveau fichier n'a encore jamais été enregistré dans Git. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 9% |
| 23 | - (*untracked*, **non suivi**) : ce nouveau fichier n'a encore jamais été enregistré dans Git. | `vscode-scm-staging` | f10 | A file can have both staged and unstaged changes. | 27% |
| | |  | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 18% |
| 24 | - (*deleted*) : ce fichier suivi a été supprimé du dossier. | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 17% |
| | |  | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 17% |
| 25 | Tu retrouves aussi ces lettres et dans l'explorateur et sur les onglets ouverts. | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| | |  | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 0% |
| 26 | Dans Source Control, clique sur un fichier pour ouvrir l'éditeur de **diff**. | `vscode-scm-staging` | f14 | Select a file in the Source Control view to open its diff. | 71% |
| | |  | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 43% |
| 27 | Si ta fenêtre mesure au moins 900 pixels, VS Code ouvre la vue **côte à côte** (*Side by Side*). | `vscode-scm-staging` | f13 | Side by Side: shows the original file on the left and your changes on the right. | 30% |
| | |  | f14 | Select a file in the Source Control view to open its diff. | 20% |
| 28 | L'ancienne version s'affiche à gauche, et ta nouvelle version à droite. | `vscode-scm-staging` | f13 | Side by Side: shows the original file on the left and your changes on the right. | 33% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| 29 | Sur un écran étroit, VS Code passe en mode en ligne (*Inline*). | `vscode-scm-staging` | f19 | A commit message helps others understand what changed and why. Use a short summary for the first line. | 14% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| 30 | Tu peux forcer le mode côte à côte via (*More Actions*) puis . | `vscode-scm-staging` | f13 | Side by Side: shows the original file on the left and your changes on the right. | 12% |
| | |  | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 12% |
| 31 | Ce que tu compares dépend de la liste cliquée : - Dans , le compare la version en attente (ou le dernier commit) avec le fichier sur disque. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 27% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 18% |
| 32 | - Dans , il compare le dernier commit avec la version mise en attente. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 33% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 17% |
| 33 | - Pour un fichier , tout le contenu à droite est neuf, sans version précédente. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 34 | - Pour un fichier , tout le contenu à droite est neuf, sans version précédente. | `vscode-scm-staging` | f13 | Side by Side: shows the original file on the left and your changes on the right. | 29% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 14% |
| 35 | Dans l'éditeur normal, la marge près des numéros de ligne te renseigne aussi. | `vscode-scm-staging` | f15 | The editor shows gutter indicators next to line numbers to identify changes. Green marks added lines, blue marks modified lines, and a red triangle marks deleted lines. | 25% |
| | |  | f14 | Select a file in the Source Control view to open its diff. | 12% |
| 36 | Le vert marque les ajouts, le bleu les modifications et un triangle rouge les suppressions. | `vscode-scm-staging` | f15 | The editor shows gutter indicators next to line numbers to identify changes. Green marks added lines, blue marks modified lines, and a red triangle marks deleted lines. | 62% |
| | |  | f10 | A file can have both staged and unstaged changes. | 12% |
| 37 | ### Mettre en attente ( ) ou retirer ( ) Quand un fichier est prêt après relecture, place-le dans la **staging area** (zone d'attente). | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 31% |
| | |  | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 23% |
| 38 | Survole le fichier dans et clique sur (*Stage Changes*). | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 39 | Survole le fichier dans et clique sur (*Stage Changes*). | `vscode-scm-staging` | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 100% |
| | |  | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 60% |
| 40 | Tu peux aussi faire clic droit puis . | `vscode-scm-staging` | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 33% |
| | |  | f16 | Right-click a file in Changes and select Discard Changes. Review the confirmation before continuing. | 33% |
| 41 | Le fichier passe alors de vers . | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 42 | Si tu changes d'avis, retire le fichier sans rien effacer. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 43 | Si tu changes d'avis, retire le fichier sans rien effacer. | `vscode-scm-staging` | f10 | A file can have both staged and unstaged changes. | 33% |
| | |  | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 33% |
| 44 | Survole-le dans et clique sur (*Unstage Changes*). | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 45 | Survole-le dans et clique sur (*Unstage Changes*). | `vscode-scm-staging` | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 75% |
| | |  | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 75% |
| 46 | Il redescend dans avec toutes tes modifications intactes. | `vscode-scm-staging` | f10 | A file can have both staged and unstaged changes. | 25% |
| | |  | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 25% |
| 47 | Fais un clic droit sur le fichier dans , choisis et confirme. | `vscode-scm-staging` | f16 | Right-click a file in Changes and select Discard Changes. Review the confirmation before continuing. | 67% |
| | |  | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 50% |
| 48 | supprime définitivement tes modifications non enregistrées. | `vscode-scm-staging` | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 60% |
| | |  | f10 | A file can have both staged and unstaged changes. | 40% |
| 49 | Sur un fichier suivi ( ), VS Code restaure la version indexée ou du dernier commit sans passer par la Corbeille. | `vscode-scm-staging` | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 20% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 10% |
| 50 | Sur un fichier non suivi ( ), il efface le fichier. | `vscode-scm-staging` | f10 | A file can have both staged and unstaged changes. | 50% |
| | |  | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 50% |
| 51 | Pour retirer un fichier du prochain commit sans perdre ton code, utilise toujours (*Unstage Changes*). | `vscode-scm-staging` | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 60% |
| | |  | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 50% |
| 52 | ### Rédiger un message de commit et valider Vérifie que contient uniquement les fichiers voulus. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 22% |
| | |  | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 22% |
| 53 | Saisis ensuite ton **message de commit** dans le champ tout en haut de Source Control. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 22% |
| 54 | Saisis ensuite ton **message de commit** dans le champ tout en haut de Source Control. | `vscode-scm-staging` | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 67% |
| | |  | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 22% |
| 55 | Un bon message explique ce qui change et pourquoi. | `vscode-scm-staging` | f19 | A commit message helps others understand what changed and why. Use a short summary for the first line. | 60% |
| | |  | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 40% |
| 56 | Écris un résumé court et précis sur la première ligne. | `vscode-scm-staging` | f19 | A commit message helps others understand what changed and why. Use a short summary for the first line. | 67% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| 57 | Par exemple : ou . | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| | |  | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 0% |
| 58 | Clique enfin sur **Commit**. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 59 | Clique enfin sur **Commit**. | `vscode-scm-staging` | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 67% |
| | |  | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 33% |
| 60 | Les fichiers quittent et entrent dans ton historique Git local. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 17% |
| 61 | Les fichiers quittent et entrent dans ton historique Git local. | `vscode-scm-staging` | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 17% |
| | |  | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 17% |
| 62 | Ce commit reste sur ton PC tant que tu ne le pousses pas sur un serveur comme GitHub. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 63 | Ce commit reste sur ton PC tant que tu ne le pousses pas sur un serveur comme GitHub. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 14% |
| | |  | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 14% |
| 64 | Dans VS Code, un fichier mis dans reste modifiable dans l'éditeur. | `vscode-scm-staging` | f14 | Select a file in the Source Control view to open its diff. | 33% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 17% |
| 65 | Si tu l'édites encore après , l'ancienne version reste en attente et la nouvelle apparaît dans . | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 22% |
| | |  | f10 | A file can have both staged and unstaged changes. | 22% |
| 66 | Voici ses étapes dans VS Code : Rendu conforme à la documentation officielle VS Code (consultée le 23 décembre 2026). | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 0% |
| 67 | Voici ses étapes dans VS Code : Rendu conforme à la documentation officielle VS Code (consultée le 23 décembre 2026). | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| | |  | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 0% |
| 68 | Rendu conforme à la documentation officielle VS Code (consultée le 23 décembre 2026). | `vscode-scm-staging` | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| | |  | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 0% |
| 69 | S'il clique sur maintenant, seule la version avec l'adresse est enregistrée. | `vscode-scm-staging` | f11 | To stage individual files, hover over them in the Changes list and select the + (plus) icon, or right-click the file and select Stage Changes. | 14% |
| | |  | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 14% |
| 70 | Il doit cliquer sur une seconde fois dans pour tout inclure. | `vscode-scm-staging` | f10 | A file can have both staged and unstaged changes. | 17% |
| | |  | f5 | Saving a file, staging it, committing it, and pushing it are separate operations: | 0% |
| 71 | **Cause :** Tu as cliqué sur au lieu de (*Unstage Changes*). | `vscode-scm-staging` | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 40% |
| | |  | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 40% |
| 72 | efface les modifications non stagées sans passer par la Corbeille pour les fichiers suivis. | `vscode-scm-staging` | f7 | Changes: lists all modified, added, or deleted files that are not yet staged for commit | 25% |
| | |  | f10 | A file can have both staged and unstaged changes. | 25% |
| 73 | **Correction :** Utilise toujours (*Unstage Changes*) pour garder ton code. | `vscode-scm-staging` | f12 | To remove files from staging, hover over them in the Staged Changes list and select the - (minus) icon, or right-click and choose Unstage Changes. The files move back to the Changes section without losing your modificat… | 29% |
| | |  | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 29% |
| 74 | Si tu as déjà cliqué sur , vérifie la vue en bas de l'explorateur sans garantie. | `vscode-scm-staging` | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 14% |
| | |  | f13 | Side by Side: shows the original file on the left and your changes on the right. | 14% |
| 75 | **Cause :** Git exige un nom et une adresse pour signer l'auteur de chaque commit. | `vscode-scm-overview` | f4 | Configure the name and email recorded in your commits. These values identify the author, not your sign-in credentials: | 22% |
| | |  | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 11% |
| 76 | **Cause :** Git exige un nom et une adresse pour signer l'auteur de chaque commit. | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 11% |
| 77 | **Correction :** Ouvre le terminal intégré ( ) et configure ton identité : Reviens ensuite dans Source Control et clique sur . | `vscode-scm-quickstart` | f20 | Open the Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) and select Initialize Repository. | 18% |
| 78 | #### À retenir - VS Code lance en coulisses sur le même dépôt que le terminal ; les détails arrivent aux chapitres 6 à 9. | `vscode-scm-overview` | f2 | The editor and command-line Git use the same repository. You can work in either interface without importing or synchronizing changes between them. | 30% |
| | |  | f1 | Visual Studio Code has built-in Git support for reviewing changes, creating commits, and collaborating on code without leaving your editor. | 10% |
| 79 | - ouvre **Source Control** ( et ), avec les badges (modifié), (non suivi) et (supprimé). | `vscode-scm-staging` | f14 | Select a file in the Source Control view to open its diff. | 38% |
| | |  | f6 | The Source Control view (⌃⇧G (Windows, Linux Ctrl+Shift+G)) is your central hub for managing changes in your Git repository. Changes are organized into two sections based on their staging status: | 25% |
| 80 | - Cliquer sur un fichier ouvre le **diff** côte à côte : ancienne version à gauche, modifications à droite. | `vscode-scm-staging` | f13 | Side by Side: shows the original file on the left and your changes on the right. | 60% |
| | |  | f14 | Select a file in the Source Control view to open its diff. | 30% |
| 81 | - (*Stage Changes*) met en attente ; (*Unstage Changes*) retire sans perte ; supprime définitivement les modifications non stagées. | `vscode-scm-staging` | f17 | Discard removes uncommitted work. Commit, stash, or copy changes you might need before discarding them. Unstage instead if you only want to remove changes from the next commit. | 42% |
| | |  | f10 | A file can have both staged and unstaged changes. | 33% |
| 82 | - Rédige un message de commit court et descriptif sur la première ligne avant de cliquer sur . | `vscode-scm-staging` | f19 | A commit message helps others understand what changed and why. Use a short summary for the first line. | 56% |
| | |  | f18 | Enter a message in the commit message input box that describes the change, such as Fix validation for empty names. | 33% |

## Termes en gras absents du glossaire

- Initialize Repository
- commits
- Source Control
- badge
- Changes
- Staged Changes
- non suivi
- côte à côte
- staging area
- message de commit
- les deux sections
- Discard Changes

## Sorties de commande sans date de relevé

- aucune
