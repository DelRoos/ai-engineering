# Tableau des faits — vscode

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Dans ton terminal Ubuntu, place-toi à la racine du projet et tape . | `vscode-cli` | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 29% |
| | |  | f2 | Windows and Linux installations should add the VS Code binaries location to your system path. | 0% |
| 2 | VS Code démarre alors dans ce dossier précis. | `vscode-cli` | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 40% |
| | |  | f2 | Windows and Linux installations should add the VS Code binaries location to your system path. | 20% |
| 3 | Tu peux aussi passer un nom de fichier ou un chemin relatif à . | `vscode-cli` | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 0% |
| | |  | f2 | Windows and Linux installations should add the VS Code binaries location to your system path. | 0% |
| 4 | Si le fichier n'existe pas encore, VS Code le crée pour toi. | `vscode-cli` | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 17% |
| | |  | f2 | Windows and Linux installations should add the VS Code binaries location to your system path. | 17% |
| 5 | Sous Windows et Linux, l'installation ajoute normalement au **PATH** (les dossiers où le shell cherche les commandes). | `vscode-cli` | f2 | Windows and Linux installations should add the VS Code binaries location to your system path. | 55% |
| | |  | f20 | On macOS, first run Shell Command: Install 'code' and optionally 'copilot' commands in PATH to add the VS Code executable to the PATH environment variable. | 27% |
| 6 | Sur macOS, lance parfois une fois depuis la Command Palette (voir plus bas). | `vscode-cli` | f20 | On macOS, first run Shell Command: Install 'code' and optionally 'copilot' commands in PATH to add the VS Code executable to the PATH environment variable. | 44% |
| | |  | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 22% |
| 7 | Deux options servent souvent en ligne de commande : réutilise la fenêtre ouverte, et en ouvre une nouvelle. | `vscode-cli` | f4 | -r or --reuse-window Forces opening a file or folder in the last active window. | 36% |
| | |  | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 9% |
| 8 | De plus, VS Code rouvre le dernier dossier et les derniers onglets au redémarrage. | `vscode-ui` | f7 | Each time you start VS Code, it opens up in the same state it was in when you last closed it. The folder, layout, and opened files are preserved. | 43% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 14% |
| 9 | ### Se repérer dans l'interface et l'Explorer Une fois le dossier ouvert, la fenêtre de VS Code se divise en six zones principales. | `vscode-ui` | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 33% |
| | |  | f7 | Each time you start VS Code, it opens up in the same state it was in when you last closed it. The folder, layout, and opened files are preserved. | 17% |
| 10 | À l'extrême gauche, une bande verticale d'icônes forme la barre d'activité (*Activity Bar*). | `vscode-ui` | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 20% |
| | |  | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 10% |
| 11 | Elle permet de passer d'une vue à l'autre, par exemple les fichiers ou la recherche. | `vscode-ui` | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 38% |
| | |  | f7 | Each time you start VS Code, it opens up in the same state it was in when you last closed it. The folder, layout, and opened files are preserved. | 12% |
| 12 | Juste à côté, la barre latérale principale (*Primary Side Bar*) affiche la vue active. | `vscode-ui` | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 45% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 27% |
| 13 | Par défaut, elle montre l'**Explorer** (explorateur de fichiers), qui liste tous les fichiers du projet. | `vscode-ui` | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 25% |
| | |  | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 25% |
| 14 | Tu peux y créer, renommer, déplacer ou supprimer des fichiers sans quitter l'éditeur. | `vscode-ui` | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 62% |
| | |  | f7 | Each time you start VS Code, it opens up in the same state it was in when you last closed it. The folder, layout, and opened files are preserved. | 12% |
| 15 | Au centre, la zone d'édition (*Editor*) affiche tes fichiers ouverts sous forme d'onglets. | `vscode-ui` | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 20% |
| | |  | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 20% |
| 16 | En bas, le panneau (*Panel*) regroupe le **terminal intégré** (*integrated terminal*), les sorties et les erreurs. | `vscode-ui` | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 89% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 11% |
| 17 | Tout en bas, la **barre d'état** (*status bar*) indique le contexte du projet, comme . | `vscode-ui` | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 40% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 20% |
| 18 | Enfin, une barre latérale secondaire (*Secondary Side Bar*) peut s'ouvrir à droite. | `vscode-ui` | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 30% |
| | |  | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 30% |
| 19 | Appuie sur (ou sur macOS) pour la masquer ou la réafficher d'un coup. | `vscode-ui` | f9 | toggle its visibility (⌘B (Windows, Linux Ctrl+B)). | 33% |
| | |  | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 17% |
| 20 | Le premier est **Quick Open** (ouverture rapide), ouvert avec sous Windows et Linux ( sur macOS). | `vscode-ui` | f11 | ⌘P (Windows, Linux Ctrl+P) enables you to navigate to any file or symbol by typing its name | 50% |
| | |  | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 50% |
| 21 | Tape quelques lettres d'un nom de fichier, comme , puis appuie sur Entrée. | `vscode-ui` | f11 | ⌘P (Windows, Linux Ctrl+P) enables you to navigate to any file or symbol by typing its name | 20% |
| | |  | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 10% |
| 22 | Le deuxième est la **Command Palette** (palette de commandes), ouverte avec ( sur macOS). | `vscode-ui` | f10 | The most important key combination to know is ⇧⌘P (Windows, Linux Ctrl+Shift+P), which brings up the Command Palette. From here, you have access to all functionality within VS Code, including keyboard shortcuts for the … | 67% |
| | |  | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 17% |
| 23 | Elle donne accès à toutes les actions de VS Code et affiche leurs raccourcis à droite. | `vscode-ui` | f10 | The most important key combination to know is ⇧⌘P (Windows, Linux Ctrl+Shift+P), which brings up the Command Palette. From here, you have access to all functionality within VS Code, including keyboard shortcuts for the … | 67% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 11% |
| 24 | Lance-la avec sous Windows et Linux ( sur macOS). | `vscode-editing` | f14 | VS Code allows you to quickly search over all files in the currently opened folder. Press ⇧⌘F (Windows, Linux Ctrl+Shift+F) and enter your search term. Search results are grouped into files containing the search term, w… | 80% |
| | |  | f15 | You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press ⇧⌘J (Windows, Linux Ctrl+Shift+J)). | 40% |
| 25 | Tu saisis un mot, et VS Code cherche dans tous les fichiers du dossier ouvert. | `vscode-editing` | f14 | VS Code allows you to quickly search over all files in the currently opened folder. Press ⇧⌘F (Windows, Linux Ctrl+Shift+F) and enter your search term. Search results are grouped into files containing the search term, w… | 75% |
| | |  | f15 | You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press ⇧⌘J (Windows, Linux Ctrl+Shift+J)). | 12% |
| 26 | Les résultats s'affichent groupés par fichier, avec le numéro de ligne. | `vscode-editing` | f14 | VS Code allows you to quickly search over all files in the currently opened folder. Press ⇧⌘F (Windows, Linux Ctrl+Shift+F) and enter your search term. Search results are grouped into files containing the search term, w… | 33% |
| | |  | f15 | You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press ⇧⌘J (Windows, Linux Ctrl+Shift+J)). | 0% |
| 27 | Un clic sur une ligne ouvre le fichier directement au bon endroit. | `vscode-editing` | f14 | VS Code allows you to quickly search over all files in the currently opened folder. Press ⇧⌘F (Windows, Linux Ctrl+Shift+F) and enter your search term. Search results are grouped into files containing the search term, w… | 14% |
| | |  | f15 | You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press ⇧⌘J (Windows, Linux Ctrl+Shift+J)). | 14% |
| 28 | Avec (ou le bouton ), tu filtres certains dossiers ou extensions. | `vscode-editing` | f15 | You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press ⇧⌘J (Windows, Linux Ctrl+Shift+J)). | 20% |
| | |  | f14 | VS Code allows you to quickly search over all files in the currently opened folder. Press ⇧⌘F (Windows, Linux Ctrl+Shift+F) and enter your search term. Search results are grouped into files containing the search term, w… | 0% |
| 29 | La solution est de diviser la zone d'édition côte à côte : c'est le *split* d'éditeur. | `vscode-ui` | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 25% |
| | |  | f13 | When you have more than one editor open, you can switch between them quickly by holding the Ctrl key (Cmd on macOS) and pressing 1, 2, or 3. | 12% |
| 30 | Appuie sur sous Windows et Linux ( sur macOS) pour diviser l'éditeur actif. | `vscode-ui` | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 62% |
| | |  | f9 | toggle its visibility (⌘B (Windows, Linux Ctrl+B)). | 38% |
| 31 | Tu peux aussi cliquer sur l'icône *Split Editor* en haut à droite de l'onglet. | `vscode-ui` | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 44% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 11% |
| 32 | Autre astuce : appuie sur depuis Quick Open ou l'Explorer pour ouvrir un fichier à côté. | `vscode-ui` | f11 | ⌘P (Windows, Linux Ctrl+P) enables you to navigate to any file or symbol by typing its name | 40% |
| | |  | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 40% |
| 33 | Chaque côté forme un groupe d'éditeurs indépendant. | `vscode-ui` | f7 | Each time you start VS Code, it opens up in the same state it was in when you last closed it. The folder, layout, and opened files are preserved. | 17% |
| | |  | f5 | The user interface is divided into six main areas: Editor - The main area to edit your files. You can open as many editors as you like side by side vertically and horizontally. Primary Side Bar - Contains different view… | 0% |
| 34 | Appuie sur , ou ( , , sur macOS) pour changer de groupe. | `vscode-ui` | f8 | The Explorer view is used to browse, open, and manage the files and folders in your project. | 25% |
| | |  | f9 | toggle its visibility (⌘B (Windows, Linux Ctrl+B)). | 25% |
| 35 | Clique dans le bon groupe avant d'ouvrir un fichier, car il s'ouvrira dans le groupe actif. | `vscode-ui` | f6 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 11% |
| | |  | f11 | ⌘P (Windows, Linux Ctrl+P) enables you to navigate to any file or symbol by typing its name | 11% |
| 36 | VS Code intègre un vrai terminal dans le panneau du bas. | `vscode-terminal` | f16 | Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and error detection. The integrated termi… | 33% |
| | |  | f19 | Opening a terminal is blocked when a workspace is in Restricted Mode to prevent shells from automatically executing code based on workspace contents. | 33% |
| 37 | Appuie sur Ctrl+ Ctrl View > Terminal View: Toggle Terminal`. | `vscode-terminal` | f17 | To toggle the terminal panel, use the ⌃` (Windows, Linux Ctrl+`) keyboard shortcut. | 80% |
| | |  | f18 | To create a new terminal, use the ⌃⇧` (Windows, Linux Ctrl+Shift+`) keyboard shortcut. | 40% |
| 38 | Ce terminal démarre automatiquement à la racine du dossier ouvert dans l'Explorer. | `vscode-terminal` | f16 | Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and error detection. The integrated termi… | 86% |
| | |  | f17 | To toggle the terminal panel, use the ⌃` (Windows, Linux Ctrl+`) keyboard shortcut. | 14% |
| 39 | Tu peux donc taper ou sans faire de préalable. | `vscode-terminal` | f16 | Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and error detection. The integrated termi… | 0% |
| | |  | f17 | To toggle the terminal panel, use the ⌃` (Windows, Linux Ctrl+`) keyboard shortcut. | 0% |
| 40 | Tu peux créer un autre terminal avec Ctrl+Shift+ Ctrl+Shift+5 Cmd+\` sur macOS). | `vscode-terminal` | f18 | To create a new terminal, use the ⌃⇧` (Windows, Linux Ctrl+Shift+`) keyboard shortcut. | 75% |
| | |  | f17 | To toggle the terminal panel, use the ⌃` (Windows, Linux Ctrl+`) keyboard shortcut. | 25% |
| 41 | Note une protection utile : en mode restreint (*Restricted Mode*), VS Code bloque le terminal par sécurité. | `vscode-terminal` | f19 | Opening a terminal is blocked when a workspace is in Restricted Mode to prevent shells from automatically executing code based on workspace contents. | 60% |
| | |  | f16 | Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and error detection. The integrated termi… | 20% |
| 42 | **Cause :** L'exécutable manque dans le de ton shell. | `vscode-cli` | f20 | On macOS, first run Shell Command: Install 'code' and optionally 'copilot' commands in PATH to add the VS Code executable to the PATH environment variable. | 25% |
| | |  | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 0% |
| 43 | Cela arrive sur macOS après une installation manuelle, ou sous WSL si Windows ne l'a pas ajouté. | `vscode-cli` | f2 | Windows and Linux installations should add the VS Code binaries location to your system path. | 18% |
| | |  | f20 | On macOS, first run Shell Command: Install 'code' and optionally 'copilot' commands in PATH to add the VS Code executable to the PATH environment variable. | 18% |
| 44 | **Correction :** Sur macOS, ouvre la Command Palette ( ) et lance . | `vscode-cli` | f20 | On macOS, first run Shell Command: Install 'code' and optionally 'copilot' commands in PATH to add the VS Code executable to the PATH environment variable. | 50% |
| | |  | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 33% |
| 45 | **Correction :** Ferme la fenêtre, place-toi à la racine du projet dans ton terminal et lance . | `vscode-cli` | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 22% |
| | |  | f4 | -r or --reuse-window Forces opening a file or folder in the last active window. | 11% |
| 46 | #### À retenir - Ouvre toujours le dossier du projet avec pour activer l'Explorer, la recherche et le terminal. | `vscode-cli` | f1 | Typically, you open VS Code within the context of a folder. To do this, from an open terminal or command prompt, navigate to your project folder and type code .: | 44% |
| | |  | f4 | -r or --reuse-window Forces opening a file or folder in the last active window. | 11% |
| 47 | #### À retenir - Ouvre toujours le dossier du projet avec pour activer l'Explorer, la recherche et le terminal. | `vscode-terminal` | f16 | Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and error detection. The integrated termi… | 33% |
| | |  | f17 | To toggle the terminal panel, use the ⌃` (Windows, Linux Ctrl+`) keyboard shortcut. | 22% |
| 48 | - ( ) ouvre un fichier par son nom, et ( ) ouvre la Command Palette. | `vscode-ui` | f10 | The most important key combination to know is ⇧⌘P (Windows, Linux Ctrl+Shift+P), which brings up the Command Palette. From here, you have access to all functionality within VS Code, including keyboard shortcuts for the … | 40% |
| | |  | f11 | ⌘P (Windows, Linux Ctrl+P) enables you to navigate to any file or symbol by typing its name | 40% |
| 49 | - ( ) cherche un texte dans tous les fichiers du dossier ouvert. | `vscode-editing` | f14 | VS Code allows you to quickly search over all files in the currently opened folder. Press ⇧⌘F (Windows, Linux Ctrl+Shift+F) and enter your search term. Search results are grouped into files containing the search term, w… | 83% |
| | |  | f15 | You can configure advanced search options by selecting the ellipsis (Toggle Search Details) below the search box on the right (or press ⇧⌘J (Windows, Linux Ctrl+Shift+J)). | 17% |
| 50 | - ( ) divise l'éditeur en groupes côte à côte, et / bascule entre eux. | `vscode-ui` | f13 | When you have more than one editor open, you can switch between them quickly by holding the Ctrl key (Cmd on macOS) and pressing 1, 2, or 3. | 57% |
| | |  | f12 | ⌘\ (Windows, Linux Ctrl+\) to split the active editor into two. Open to the Side (⌃Enter (Windows, Linux Ctrl+Enter)) from the Explorer context menu on a file. Select the Split Editor button in the upper right of an edi… | 14% |
| 51 | - Ctrl+ View > Terminal`) ouvre le terminal intégré directement dans le dossier du projet. | `vscode-terminal` | f17 | To toggle the terminal panel, use the ⌃` (Windows, Linux Ctrl+`) keyboard shortcut. | 62% |
| | |  | f16 | Visual Studio Code includes a full-featured integrated terminal that starts at the root of your workspace. It provides integration with the editor to support features like links and error detection. The integrated termi… | 38% |

## Termes en gras absents du glossaire

- Explorer
- terminal intégré
- barre d'état
- Quick Open
- Command Palette

## Sorties de commande sans date de relevé

- aucune
