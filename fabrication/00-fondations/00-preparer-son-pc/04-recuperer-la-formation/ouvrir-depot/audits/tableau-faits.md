# Tableau des faits — ouvrir-depot

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | C'est la fonction Workspace Trust. | `vscode-workspace-trust` | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 50% |
| | |  | f2 | VS Code also enters Restricted Mode if you choose No, I don't trust the authors when prompted by the Workspace Trust dialog. | 50% |
| 2 | Sur Internet, certains dépôts contiennent des réglages ou scripts qui s'exécutent à l'ouverture. | `vscode-workspace-trust` | f3 | Restricted Mode tries to prevent automatic code execution by disabling or limiting the operation of several VS Code features: AI agents, terminal, tasks, debugging, workspace settings, and extensions. | 12% |
| | |  | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 0% |
| 3 | VS Code te demande donc si tu fais confiance aux auteurs du dossier. | `vscode-workspace-trust` | f4 | If you try to open a terminal while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder. | 57% |
| | |  | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 29% |
| 4 | Si tu cliques sur « No, I don't trust the authors », VS Code passe en mode restreint (*Restricted Mode*). | `vscode-workspace-trust` | f2 | VS Code also enters Restricted Mode if you choose No, I don't trust the authors when prompted by the Workspace Trust dialog. | 89% |
| | |  | f4 | If you try to open a terminal while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder. | 56% |
| 5 | Dans ce mode, il bloque le terminal intégré, le débogage, les tâches et une partie des extensions. | `vscode-workspace-trust` | f3 | Restricted Mode tries to prevent automatic code execution by disabling or limiting the operation of several VS Code features: AI agents, terminal, tasks, debugging, workspace settings, and extensions. | 75% |
| | |  | f4 | If you try to open a terminal while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder. | 25% |
| 6 | Si tu as refusé par erreur, un bandeau en haut permet d'approuver le dossier plus tard. | `vscode-workspace-trust` | f5 | When you open a new folder, it opens in Restricted Mode with a trust banner. Use the banner or the Workspace Trust editor to trust the folder and its subfolders when you're ready. | 50% |
| | |  | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 25% |
| 7 | ### Les quatre zones de VS Code Une fois ouvert, VS Code s'organise en quatre zones principales : 1. | `vscode-user-interface` | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 14% |
| | |  | f9 | Status Bar - Information about the opened project and the files you edit. | 14% |
| 8 | L'Explorateur (*Explorer*), à gauche, liste tous les dossiers et fichiers du dépôt. | `vscode-user-interface` | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 50% |
| | |  | f8 | Primary Side Bar - Contains different views like the Explorer to assist you while working on your project. | 25% |
| 9 | Tu peux le cacher ou le réafficher avec ( sur Mac). | `vscode-user-interface` | f12 | You can move the Primary Side Bar to the right hand side by right-clicking the Activity Bar and selecting Move Primary Side Bar Right or toggle its visibility (⌘B (Windows, Linux Ctrl+B)). | 25% |
| | |  | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 0% |
| 10 | L'éditeur, au centre, affiche les fichiers ouverts sous forme d'onglets. | `vscode-user-interface` | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 38% |
| | |  | f9 | Status Bar - Information about the opened project and the files you edit. | 25% |
| 11 | Le panneau du bas, sous l'éditeur, contient notamment le terminal intégré. | `vscode-user-interface` | f10 | Panel - An additional space for views below the editor region. By default, it contains output, debug information, errors and warnings, and an integrated terminal. | 62% |
| | |  | f8 | Primary Side Bar - Contains different views like the Explorer to assist you while working on your project. | 12% |
| 12 | La **barre d'état**, tout en bas, affiche des informations sur le projet et le fichier en cours, comme . | `vscode-user-interface` | f9 | Status Bar - Information about the opened project and the files you edit. | 50% |
| | |  | f8 | Primary Side Bar - Contains different views like the Explorer to assist you while working on your project. | 30% |
| 13 | Il garde aussi la disposition et tes onglets ouverts. | `vscode-user-interface` | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 20% |
| | |  | f11 | Each time you start VS Code, it opens up in the same state it was in when you last closed it. The folder, layout, and opened files are preserved. | 20% |
| 14 | VS Code sait les afficher mis en page, sans installer d'extension. | `vscode-markdown` | f13 | To switch between views, press ⇧⌘V (Windows, Linux Ctrl+Shift+V) in the editor. You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time… | 0% |
| | |  | f14 | Tip: You can also right-click on the editor Tab and select Open Preview (⇧⌘V (Windows, Linux Ctrl+Shift+V)) or use the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) to run the Markdown: Open Preview to the Side co… | 0% |
| 15 | Puis appuie sur ( sur Mac) pour passer à l'aperçu mis en page. | `vscode-markdown` | f13 | To switch between views, press ⇧⌘V (Windows, Linux Ctrl+Shift+V) in the editor. You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time… | 29% |
| | |  | f14 | Tip: You can also right-click on the editor Tab and select Open Preview (⇧⌘V (Windows, Linux Ctrl+Shift+V)) or use the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) to run the Markdown: Open Preview to the Side co… | 0% |
| 16 | Tu peux aussi faire un clic droit sur l'onglet du fichier et choisir **Open Preview**. | `vscode-markdown` | f14 | Tip: You can also right-click on the editor Tab and select Open Preview (⇧⌘V (Windows, Linux Ctrl+Shift+V)) or use the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) to run the Markdown: Open Preview to the Side co… | 90% |
| | |  | f13 | To switch between views, press ⇧⌘V (Windows, Linux Ctrl+Shift+V) in the editor. You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time… | 10% |
| 17 | Pour voir le code d'un côté et l'aperçu de l'autre, appuie sur puis ( puis sur Mac). | `vscode-markdown` | f13 | To switch between views, press ⇧⌘V (Windows, Linux Ctrl+Shift+V) in the editor. You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time… | 22% |
| | |  | f14 | Tip: You can also right-click on the editor Tab and select Open Preview (⇧⌘V (Windows, Linux Ctrl+Shift+V)) or use the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) to run the Markdown: Open Preview to the Side co… | 0% |
| 18 | Dans la boîte Workspace Trust, elle clique sur **Yes, I trust the authors**. | `vscode-workspace-trust` | f2 | VS Code also enters Restricted Mode if you choose No, I don't trust the authors when prompted by the Workspace Trust dialog. | 50% |
| | |  | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 33% |
| 19 | Dans l'Explorateur à gauche, elle clique sur , puis appuie sur . | `vscode-markdown` | f13 | To switch between views, press ⇧⌘V (Windows, Linux Ctrl+Shift+V) in the editor. You can view the preview side-by-side (⌘K V (Windows, Linux Ctrl+K V)) with the file you are editing and see changes reflected in real-time… | 20% |
| | |  | f14 | Tip: You can also right-click on the editor Tab and select Open Preview (⇧⌘V (Windows, Linux Ctrl+Shift+V)) or use the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) to run the Markdown: Open Preview to the Side co… | 0% |
| 20 | Quand il veut plus de place pour lire, il appuie sur pour masquer l'Explorateur. | `vscode-user-interface` | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 14% |
| | |  | f8 | Primary Side Bar - Contains different views like the Explorer to assist you while working on your project. | 14% |
| 21 | **Symptôme** : tu essaies d'ouvrir le terminal dans VS Code, et une fenêtre te demande si tu fais confiance aux auteurs. | `vscode-workspace-trust` | f4 | If you try to open a terminal while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder. | 50% |
| | |  | f3 | Restricted Mode tries to prevent automatic code execution by disabling or limiting the operation of several VS Code features: AI agents, terminal, tasks, debugging, workspace settings, and extensions. | 20% |
| 22 | Ou bien un bandeau « Restricted Mode » reste affiché en haut. | `vscode-workspace-trust` | f5 | When you open a new folder, it opens in Restricted Mode with a trust banner. Use the banner or the Workspace Trust editor to trust the folder and its subfolders when you're ready. | 57% |
| | |  | f2 | VS Code also enters Restricted Mode if you choose No, I don't trust the authors when prompted by the Workspace Trust dialog. | 29% |
| 23 | Tu as peut-être cliqué sur « No, I don't trust the authors ». | `vscode-workspace-trust` | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 50% |
| | |  | f2 | VS Code also enters Restricted Mode if you choose No, I don't trust the authors when prompted by the Workspace Trust dialog. | 50% |
| 24 | Tu peux aussi cliquer sur le badge Restricted Mode en bas à gauche pour approuver le dossier. | `vscode-workspace-trust` | f3 | Restricted Mode tries to prevent automatic code execution by disabling or limiting the operation of several VS Code features: AI agents, terminal, tasks, debugging, workspace settings, and extensions. | 30% |
| | |  | f4 | If you try to open a terminal while in Restricted Mode, VS Code displays a prompt to confirm that you trust the folder. | 30% |
| 25 | La palette de commandes ( ) donne aussi accès à . | `vscode-workspace-trust` | f6 | Workspaces: Manage Workspace Trust command from the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 80% |
| | |  | f1 | The Workspace Trust feature lets you decide whether code in your project folder can be executed by VS Code and extensions without your explicit approval. | 0% |
| 26 | **Cause** : tu as appuyé sur ( sur Mac) ou cliqué sur l'icône de l'Explorateur alors qu'elle était déjà ouverte. | `vscode-user-interface` | f7 | Like many other code editors, VS Code adopts a common user interface and layout of an explorer on the left, showing all of the files and folders you have access to, and an editor on the right, showing the content of the… | 9% |
| | |  | f8 | Primary Side Bar - Contains different views like the Explorer to assist you while working on your project. | 9% |
| 27 | **Correction** : appuie de nouveau sur ( sur Mac) pour réafficher la barre latérale. | `vscode-user-interface` | f12 | You can move the Primary Side Bar to the right hand side by right-clicking the Activity Bar and selecting Move Primary Side Bar Right or toggle its visibility (⌘B (Windows, Linux Ctrl+B)). | 43% |
| | |  | f8 | Primary Side Bar - Contains different views like the Explorer to assist you while working on your project. | 29% |

## Termes en gras absents du glossaire

- Sous Windows
- Yes, I trust the authors
- barre d'état
- étape
- Open Preview
- Manage
- Workspace Trust

## Sorties de commande sans date de relevé

- aucune
