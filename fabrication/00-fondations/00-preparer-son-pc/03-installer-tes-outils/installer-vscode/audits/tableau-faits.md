# Tableau des faits — installer-vscode

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Où l'installer : dans Windows Avec WSL, VS Code s'installe côté Windows, pas dans Ubuntu. | `vscode-wsl` | f1 | Install Visual Studio Code on the Windows side (not in WSL). | 71% |
| | |  | f2 | Note: When prompted to Select Additional Tasks during installation, be sure to check the Add to PATH option so you can easily open a folder in WSL using the code command. | 29% |
| 2 | L'extension WSL permet à VS Code de travailler dans Ubuntu. | `vscode-wsl-tutoriel` | f9 | The WSL extension enables you to run Visual Studio Code within the Windows Subsystem for Linux (WSL). | 67% |
| | |  | f10 | The Remote Status bar item can quickly show you in which context VS Code is running (local or remote) and clicking on the item will bring up the WSL extension commands. | 50% |
| 3 | La fenêtre de VS Code, dans Windows, dialogue avec ce serveur. | `vscode-wsl-tutoriel` | f14 | VS Code is installing a small server on the Linux side that the desktop VS Code will then talk to. | 80% |
| | |  | f9 | The WSL extension enables you to run Visual Studio Code within the Windows Subsystem for Linux (WSL). | 40% |
| 4 | Les extensions liées au code, comme Python, s'installent aussi de ce côté. | `vscode-wsl-tutoriel` | f14 | VS Code is installing a small server on the Linux side that the desktop VS Code will then talk to. | 38% |
| | |  | f17 | You will see a section titled WSL: Ubuntu – Installed, and you can see any extensions that are installed on the WSL side. | 25% |
| 5 | Elle ne demande pas de droits d'administrateur, et se met à jour plus facilement. | `vscode-windows` | f3 | The User setup is the recommended installation for most people because it does not require administrator permissions and supports smoother background updates. | 100% |
| | |  | f8 | VS Code ships weekly releases and supports auto-update when a new release is available. When VS Code prompts you for an update, accept the prompt to install the new version. | 33% |
| 6 | **La page des tâches supplémentaires.** Coche l'option **Add to PATH**. | `vscode-wsl` | f2 | Note: When prompted to Select Additional Tasks during installation, be sure to check the Add to PATH option so you can easily open a folder in WSL using the code command. | 43% |
| | |  | f13 | Note: If this command does not work, you may need to restart your terminal or you may not have added VS Code to your path when it was installed. | 14% |
| 7 | Grâce à cette option, la commande marchera dans ton terminal. | `vscode-windows` | f6 | Copilot CLI is a separate GitHub product with its own license terms, and it requires a GitHub Copilot subscription. | 20% |
| | |  | f7 | Don't add the copilot command: Setup doesn't add copilot to %PATH%. | 20% |
| 8 | Sans elle, tu ne pourras pas ouvrir un dossier d'Ubuntu avec . | `vscode-wsl` | f2 | Note: When prompted to Select Additional Tasks during installation, be sure to check the Add to PATH option so you can easily open a folder in WSL using the code command. | 50% |
| | |  | f1 | Install Visual Studio Code on the Windows side (not in WSL). | 0% |
| 9 | C'est un produit séparé, qui demande un abonnement. | `vscode-windows` | f6 | Copilot CLI is a separate GitHub product with its own license terms, and it requires a GitHub Copilot subscription. | 80% |
| | |  | f3 | The User setup is the recommended installation for most people because it does not require administrator permissions and supports smoother background updates. | 20% |
| 10 | Choisis « Don't add the copilot command » : la commande n'est pas ajoutée. | `vscode-windows` | f7 | Don't add the copilot command: Setup doesn't add copilot to %PATH%. | 62% |
| | |  | f6 | Copilot CLI is a separate GitHub product with its own license terms, and it requires a GitHub Copilot subscription. | 25% |
| 11 | Accepte quand il le propose. | `vscode-windows` | f8 | VS Code ships weekly releases and supports auto-update when a new release is available. When VS Code prompts you for an update, accept the prompt to install the new version. | 100% |
| | |  | f3 | The User setup is the recommended installation for most people because it does not require administrator permissions and supports smoother background updates. | 0% |
| 12 | Le réglage les désactive et les cache. | `vscode-desactiver-ia` | f19 | This setting disables and hides features like chat or inline suggestions in VS Code and disables the Copilot extension. | 100% |
| | |  | f26 | This setting is available in the Settings editor (⌘, (Windows, Linux Ctrl+,)) | 0% |
| 13 | Ouvre l'éditeur des réglages avec . | `vscode-desactiver-ia` | f26 | This setting is available in the Settings editor (⌘, (Windows, Linux Ctrl+,)) | 67% |
| | |  | f19 | This setting disables and hides features like chat or inline suggestions in VS Code and disables the Copilot extension. | 0% |
| 14 | Ouvre la vue des extensions avec . | `vscode-wsl-tutoriel` | f17 | You will see a section titled WSL: Ubuntu – Installed, and you can see any extensions that are installed on the WSL side. | 67% |
| | |  | f25 | open the Extensions view again (⇧⌘X (Windows, Linux Ctrl+Shift+X)) | 67% |
| 15 | Cherche « WSL », puis installe l'extension WSL de Microsoft. | `vscode-wsl` | f1 | Install Visual Studio Code on the Windows side (not in WSL). | 17% |
| | |  | f2 | Note: When prompted to Select Additional Tasks during installation, be sure to check the Add to PATH option so you can easily open a folder in WSL using the code command. | 17% |
| 16 | Il dit où travaille VS Code : sur Windows ou dans Ubuntu. | `vscode-wsl-tutoriel` | f9 | The WSL extension enables you to run Visual Studio Code within the Windows Subsystem for Linux (WSL). | 40% |
| | |  | f10 | The Remote Status bar item can quickly show you in which context VS Code is running (local or remote) and clicking on the item will bring up the WSL extension commands. | 40% |
| 17 | Mais elle ne contient pas Python lui-même. | `vscode-python` | f18 | Python extension: adds Python language support to VS Code, such as IntelliSense, running, and debugging. The extension doesn't include Python itself. | 100% |
| 18 | Le point, après , veut dire « le dossier actuel ». | `vscode-wsl-tutoriel` | f11 | The '.' argument tells VS Code to open the current folder. | 83% |
| | |  | f9 | The WSL extension enables you to run Visual Studio Code within the Windows Subsystem for Linux (WSL). | 0% |
| 19 | Il ne le fait qu'une fois. | `vscode-wsl` | f12 | When doing this for the first time, you should see VS Code fetching components needed to run in WSL. This should only take a short while, and is only needed once. | 67% |
| | |  | f1 | Install Visual Studio Code on the Windows side (not in WSL). | 0% |
| 20 | Regarde en bas à gauche : la barre d'état affiche . | `vscode-wsl-tutoriel` | f15 | Tip: In the lower left corner of the Status Bar, you can see that you're connected to your WSL: Ubuntu instance. | 67% |
| | |  | f10 | The Remote Status bar item can quickly show you in which context VS Code is running (local or remote) and clicking on the item will bring up the WSL extension commands. | 50% |
| 21 | Dans la vue des extensions, une section « WSL: Ubuntu – Installed » liste celles installées côté Ubuntu. | `vscode-wsl-tutoriel` | f17 | You will see a section titled WSL: Ubuntu – Installed, and you can see any extensions that are installed on the WSL side. | 90% |
| | |  | f14 | VS Code is installing a small server on the Linux side that the desktop VS Code will then talk to. | 30% |
| 22 | C'est un terminal bash d'Ubuntu, dans VS Code. | `vscode-wsl-tutoriel` | f11 | The '.' argument tells VS Code to open the current folder. | 60% |
| | |  | f16 | You'll start a new instance of the bash shell in WSL, again from VS Code running on Windows. | 60% |
| 23 | Ouvre-le, puis glisse Visual Studio Code dans le dossier Applications. | `vscode-mac` | f20 | Drag Visual Studio Code.app to the Applications folder. | 50% |
| | |  | f21 | Open the Command Palette (Cmd+Shift+P), type shell command, and run Shell Command: Install 'code' and optionally 'copilot' commands in PATH. | 12% |
| 24 | Cherche « shell command », puis lance la commande qui installe dans le PATH. | `vscode-mac` | f21 | Open the Command Palette (Cmd+Shift+P), type shell command, and run Shell Command: Install 'code' and optionally 'copilot' commands in PATH. | 50% |
| | |  | f22 | No: add only code to PATH. | 12% |
| 25 | Quand VS Code propose aussi d'installer « Copilot CLI », réponds **No** : seul est ajouté. | `vscode-mac` | f22 | No: add only code to PATH. | 30% |
| | |  | f20 | Drag Visual Studio Code.app to the Applications folder. | 10% |
| 26 | Installe-le avec apt, en remplaçant le nom par celui de ton fichier : Le dit à apt que c'est un fichier du dossier actuel. | `vscode-linux` | f23 | sudo apt install ./<file>.deb | 30% |
| | |  | f24 | The .deb package prompts to install the apt repository and signing key, which enables auto-update through the system package manager. | 10% |
| 27 | Le paquet propose aussi d'ajouter la source de logiciels de Microsoft, pour les mises à jour par apt. | `vscode-linux` | f24 | The .deb package prompts to install the apt repository and signing key, which enables auto-update through the system package manager. | 50% |
| | |  | f23 | sudo apt install ./<file>.deb | 20% |
| 28 | **Cause** : le terminal était ouvert avant l'installation de VS Code, ou l'option Add to PATH n'a pas été cochée. | `vscode-wsl` | f13 | Note: If this command does not work, you may need to restart your terminal or you may not have added VS Code to your path when it was installed. | 46% |
| | |  | f2 | Note: When prompted to Select Additional Tasks during installation, be sure to check the Add to PATH option so you can easily open a folder in WSL using the code command. | 38% |

## Termes en gras absents du glossaire

- User setup
- La page des tâches supplémentaires.
- Add to PATH
- La page de la commande `copilot`.
- barre d'état
- Sur Mac
- Sous Ubuntu

## Sorties de commande sans date de relevé

- aucune
