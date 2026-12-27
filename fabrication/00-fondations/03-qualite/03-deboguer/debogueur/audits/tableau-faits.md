# Tableau des faits — debogueur

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Le débogueur, lui, emploie l'interpréteur choisi dans VS Code. | `vscode-python-debug` | f24 | By default, the debugger uses the same interpreter selected for your workspace, just like other features of Python extension for VS Code. | 83% |
| | |  | f21 | The Python Debugger extension is automatically installed along with the Python extension for VS Code. It offers debugging features with debugpy for several types of Python applications | 17% |
| 2 | Or VS Code cherche les dans le dossier ouvert, et celui-ci n'en contient pas. | `vscode-environnements` | f26 | By default, the extension searches your entire workspace for virtual environments using the glob pattern ./**/.venv. | 43% |
| | |  | f27 | Command Palette: run Python: Select Interpreter and choose from the list | 0% |
| 3 | Le premier donne l'interpréteur à employer à la première ouverture. | `vscode-reglages-python` | f28 | Path to the default Python interpreter to be used by the Python extension on the first time it loads for a workspace, or the path to a folder containing the Python interpreter. | 50% |
| | |  | f29 | Changes to this setting made after an interpreter has been selected for a workspace will not be applied or considered by the Python extension. | 0% |
| 4 | Le second active pytest. | `vscode-tests` | f34 | If you enable pytest and it is not currently installed in the activated environment, the Python extension attempts to install it in the background. | 33% |
| | |  | f35 | If you have the pytest-cov coverage module installed, VS Code doesn't stop at breakpoints while debugging because pytest-cov is using the same technique to access the source code being run. To prevent this behavior, inc… | 33% |
| 5 | Sinon, VS Code bloque ou limite le débogage et ces réglages. | `vscode-confiance` | f31 | Restricted Mode tries to prevent automatic code execution by disabling or limiting the operation of several VS Code features: AI agents, terminal, tasks, debugging, workspace settings, and extensions. | 67% |
| 6 | S'il n'est pas dans la liste, cette commande permet aussi de donner un chemin. | `vscode-wiki-reglages` | f30 | When using the command on the Command Palette, a new option exists to specify an interpreter path. | 38% |
| 7 | **La ligne surlignée n'est pas encore exécutée** : c'est la prochaine. | `vscode-debug` | f3 | The highlighted execution line is the line that runs next. | 57% |
| | |  | f12 | Run the current line without stepping into function calls on that line. | 14% |
| 8 | Pour la Debug Console, tape . | `vscode-debug` | f7 | The Debug Console shows debugger output and lets you evaluate expressions in the context of the selected stack frame. | 67% |
| | |  | f8 | Open it with View: Debug Console (⇧⌘Y (Windows, Linux Ctrl+Shift+Y)). | 67% |
| 9 | Et voici les gestes, avec leur touche sous Windows et Linux : \| Touche \| Bouton \| Ce que fait le programme \| \| --- \| --- \| --- \| \| \| (marge de l'éditeur) \| Pose ou retire un point d'arrêt \| \| \| Start Debug… | `vscode-debug` | f1 | Set a breakpoint by selecting the editor margin next to a line of executable code or by pressing F9. | 23% |
| | |  | f9 | Start debugging with F5, or open the Run and Debug view (⇧⌘D (Windows, Linux Ctrl+Shift+D)) and select Run and Debug. | 23% |
| 10 | Si passe en plein écran, aucun débogage n'est en cours. | `vscode-ecran` | f38 | Full Screen - Set the editor to fill the full display screen. View: Toggle Full Screen (⌃⌘F (Windows, Linux F11)). | 43% |
| 11 | Dans le menu suivant, choisis **Python File** : il lance le fichier affiché. | `vscode-python-debug` | f22 | Two common options are to use the Python File configuration to run the currently open Python file | 50% |
| | |  | f23 | when no configuration exists will also bring up the debug configuration menu, but will not create a launch.json file. | 25% |
| 12 | Rien à installer : l'extension Python Debugger vient avec l'extension Python. | `vscode-python-debug` | f21 | The Python Debugger extension is automatically installed along with the Python extension for VS Code. It offers debugging features with debugpy for several types of Python applications | 50% |
| | |  | f24 | By default, the debugger uses the same interpreter selected for your workspace, just like other features of Python extension for VS Code. | 33% |
| 13 | Par défaut, le débogueur ne s'arrête que dans ton code. | `vscode-python-debug` | f24 | By default, the debugger uses the same interpreter selected for your workspace, just like other features of Python extension for VS Code. | 75% |
| | |  | f25 | When omitted or set to true (the default), restricts debugging to user-written code only. | 50% |
| 14 | Un **point d'arrêt conditionnel** (*conditional breakpoint*) ne met en pause que si une condition est vraie. | `vscode-debug` | f16 | A conditional breakpoint pauses execution only when a specified condition is met. | 89% |
| | |  | f40 | Expression condition: pause when an expression evaluates to true. | 56% |
| 15 | La section BREAKPOINTS de la vue *Run and Debug* les montre tous. | `vscode-debug` | f39 | Use the BREAKPOINTS section in the Run and Debug view to enable, disable, edit, or remove breakpoints. | 57% |
| | |  | f9 | Start debugging with F5, or open the Run and Debug view (⇧⌘D (Windows, Linux Ctrl+Shift+D)) and select Run and Debug. | 43% |
| 16 | Fais un clic droit dessus et choisis « Debug Test ». | `vscode-tests` | f32 | To debug tests, right-click on the gutter decoration next to the function definition and select Debug Test, or select the Debug Test icon next to that test in the Test Explorer. | 57% |
| | |  | f33 | Test: Debug Test at Cursor - Launches the debugger only for the method where you have your cursor focused on the editor. | 29% |
| 17 | Vide, VS Code n'a pas pu le placer : passe la souris dessus pour lire pourquoi. | `vscode-debug` | f20 | Hover over a hollow breakpoint to read why it couldn't be registered. | 33% |
| | |  | f1 | Set a breakpoint by selecting the editor margin next to a line of executable code or by pressing F9. | 11% |
| 18 | La doc cite une autre cause : , installé en leçon 2.1. | `vscode-tests` | f35 | If you have the pytest-cov coverage module installed, VS Code doesn't stop at breakpoints while debugging because pytest-cov is using the same technique to access the source code being run. To prevent this behavior, inc… | 33% |
| | |  | f32 | To debug tests, right-click on the gutter decoration next to the function definition and select Debug Test, or select the Debug Test icon next to that test in the Test Explorer. | 0% |

## Termes en gras absents du glossaire

- Vérifie avant de continuer.
- Ce fichier contient un bug.
- point d'arrêt
- La barre de débogage
- VARIABLES
- WATCH
- L'éditeur
- Debug Console
- Python File
- remplace
- prédit
- Ce fichier contient un nouveau bug.
- point d'arrêt conditionnel
- Cause et correction
- corrigée
- prédisant

## Sorties de commande sans date de relevé

- aucune
