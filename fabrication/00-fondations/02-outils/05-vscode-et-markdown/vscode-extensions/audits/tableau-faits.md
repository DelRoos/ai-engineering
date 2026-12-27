# Tableau des faits — vscode-extensions

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Tu peux aussi utiliser le raccourci sous Windows et Linux. | `vscode-marketplace` | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 57% |
| | |  | f2 | An extension is uniquely identified by its publisher and extension IDs. | 0% |
| 2 | Chaque extension possède un identifiant unique de la forme . | `vscode-marketplace` | f2 | An extension is uniquely identified by its publisher and extension IDs. | 83% |
| | |  | f3 | Extensions have the same permissions as VS Code itself. As of VS Code release 1.97, when you first install an extension from a third-party publisher, VS Code shows a dialog prompting you to confirm that you trust the ex… | 17% |
| 3 | Tu peux chercher un identifiant précis en tapant suivi de son nom dans la barre de recherche. | `vscode-marketplace` | f2 | An extension is uniquely identified by its publisher and extension IDs. | 33% |
| | |  | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 11% |
| 4 | De plus, les extensions ont les mêmes droits que VS Code sur ta machine. | `vscode-marketplace` | f3 | Extensions have the same permissions as VS Code itself. As of VS Code release 1.97, when you first install an extension from a third-party publisher, VS Code shows a dialog prompting you to confirm that you trust the ex… | 60% |
| | |  | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 20% |
| 5 | Depuis la version 1.97, VS Code demande si tu fais confiance à un éditeur tiers lors de sa première installation. | `vscode-marketplace` | f3 | Extensions have the same permissions as VS Code itself. As of VS Code release 1.97, when you first install an extension from a third-party publisher, VS Code shows a dialog prompting you to confirm that you trust the ex… | 91% |
| | |  | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 0% |
| 6 | Voici trois règles simples pour rester léger et efficace à l'étape 0 : - **Limite-toi à l'essentiel.** Sous WSL, trois extensions suffisent pour Python : **WSL**, **Python** ( ) et **Ruff** ( ). | `vscode-wsl` | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 12% |
| | |  | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 12% |
| 7 | Voici trois règles simples pour rester léger et efficace à l'étape 0 : - **Limite-toi à l'essentiel.** Sous WSL, trois extensions suffisent pour Python : **WSL**, **Python** ( ) et **Ruff** ( ). | `vscode-marketplace` | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 12% |
| | |  | f3 | Extensions have the same permissions as VS Code itself. As of VS Code release 1.97, when you first install an extension from a third-party publisher, VS Code shows a dialog prompting you to confirm that you trust the ex… | 6% |
| 8 | Voici trois règles simples pour rester léger et efficace à l'étape 0 : - **Limite-toi à l'essentiel.** Sous WSL, trois extensions suffisent pour Python : **WSL**, **Python** ( ) et **Ruff** ( ). | `vscode-python-formatting` | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 18% |
| | |  | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 12% |
| 9 | - **Évite les packs d'extensions.** Un pack d'extensions (*Extension Pack*) installe plusieurs modules d'un coup. | `vscode-marketplace` | f4 | Extension Packs bundle separate extensions together so they can be easily installed at one time. | 50% |
| | |  | f7 | In a single folder workspace, the command creates an extensions.json file located in the workspace .vscode folder where you can add a list of extension identifiers in the form publisher.extension. | 20% |
| 10 | L'extension **Python** ( ) active l'autocomplétion (IntelliSense). | `vscode-python` | f12 | The selected environment is used for IntelliSense, auto-completions, linting, formatting, and any other language-related feature. | 80% |
| 11 | Elle repère aussi l'interpréteur Python actif, affiché à droite de la **barre d'état** (*status bar*). | `vscode-python` | f12 | The selected environment is used for IntelliSense, auto-completions, linting, formatting, and any other language-related feature. | 55% |
| 12 | L'extension **Ruff** ( ), conseillée en version 2024.32.0 ou ultérieure, repose sur un serveur écrit en Rust ( ). | `ruff-editors-setup` | f15 | It is recommended to have the Ruff extension version 2024.32.0 or later to get the best experience with the Ruff Language Server. | 50% |
| 13 | L'extension **Ruff** ( ), conseillée en version 2024.32.0 ou ultérieure, repose sur un serveur écrit en Rust ( ). | `ruff-editors` | f13 | The server is written in Rust and is available as part of the ruff CLI via ruff server. | 40% |
| 14 | Elle réunit en un seul outil léger la vérification du style (**linter**) et la mise en forme (**formatter**). | `ruff-editors` | f13 | The server is written in Rust and is available as part of the ruff CLI via ruff server. | 0% |
| 15 | Elle réunit en un seul outil léger la vérification du style (**linter**) et la mise en forme (**formatter**). | `vscode-python-formatting` | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 0% |
| | |  | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 0% |
| 16 | Désactive ou désinstalle ceux qui ne servent plus via le bouton engrenage de l'extension. | `vscode-marketplace` | f5 | If you don't want to permanently remove an extension, you can instead temporarily disable the extension by selecting the gear button at the right of an extension entry. You can disable an extension globally or only for … | 38% |
| | |  | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 12% |
| 17 | Pour filtrer rapidement tes ajouts, tape ou dans la vue Extensions. | `vscode-marketplace` | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 33% |
| | |  | f6 | @installed - Show installed extensions. | 33% |
| 18 | Tu peux aussi recommander une liste courte à ton équipe via un fichier . | `vscode-marketplace` | f7 | In a single folder workspace, the command creates an extensions.json file located in the workspace .vscode folder where you can add a list of extension identifiers in the form publisher.extension. | 25% |
| | |  | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 12% |
| 19 | VS Code sépare les extensions en deux emplacements distincts : - **Côté Windows (Local).** Les extensions d'apparence, comme les thèmes de couleurs ou les snippets, restent sur Windows. | `vscode-wsl` | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 40% |
| | |  | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 20% |
| 20 | - **Côté Ubuntu (WSL).** La plupart des extensions techniques, dont Python et Ruff, tournent dans Ubuntu via VS Code Server. | `vscode-wsl` | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 46% |
| | |  | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 23% |
| 21 | Quand tu ouvres un dossier WSL, tu vois en bas à gauche. | `vscode-wsl` | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 14% |
| | |  | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 14% |
| 22 | Si tu installes une extension depuis cette fenêtre, VS Code la place automatiquement au bon endroit. | `vscode-wsl` | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 11% |
| | |  | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 11% |
| 23 | Une extension Windows qui doit tourner sous Linux apparaît grisée dans la section *Local - Installed*. | `vscode-wsl` | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 73% |
| | |  | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 9% |
| 24 | Un bouton te propose alors de l'installer dans WSL. | `vscode-wsl` | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 60% |
| | |  | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 20% |
| 25 | Tes **réglages** (*settings*) existent à deux niveaux principaux dans VS Code : 1. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 43% |
| | |  | f19 | VS Code stores workspace settings at the root of the project in a .vscode folder. This makes it easy to share settings with others in a version-controlled (for example, Git) project. | 43% |
| 26 | **Les réglages utilisateur (*User settings*).** Ils s'appliquent à toutes les fenêtres VS Code ouvertes sur ton ordinateur. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 80% |
| | |  | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 30% |
| 27 | C'est l'endroit adapté pour la taille de police ou le thème de couleurs. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 0% |
| | |  | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 0% |
| 28 | **Les réglages d'espace de travail (*Workspace settings*).** Un **espace de travail** (*workspace*) désigne le dossier de projet ouvert. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 60% |
| | |  | f20 | For enhanced security, such settings can only be defined in user settings and not at workspace scope. | 50% |
| 29 | Ces réglages vivent dans un fichier caché à la racine du projet. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 50% |
| | |  | f19 | VS Code stores workspace settings at the root of the project in a .vscode folder. This makes it easy to share settings with others in a version-controlled (for example, Git) project. | 50% |
| 30 | D'abord, un réglage d'espace de travail prime sur le même réglage utilisateur. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 43% |
| | |  | f20 | For enhanced security, such settings can only be defined in user settings and not at workspace scope. | 29% |
| 31 | Ensuite, ce fichier se partage facilement avec l'équipe via Git. | `vscode-settings` | f19 | VS Code stores workspace settings at the root of the project in a .vscode folder. This makes it easy to share settings with others in a version-controlled (for example, Git) project. | 43% |
| | |  | f24 | If you try to change a setting (for example turning on Auto Save or selecting a new Color Theme) and you see "Unable to write into user settings. Please open user settings to correct errors/warnings in it and try again.… | 29% |
| 32 | La première passe par l'interface graphique avec . | `vscode-settings` | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 25% |
| | |  | f24 | If you try to change a setting (for example turning on Auto Save or selecting a new Color Theme) and you see "Unable to write into user settings. Please open user settings to correct errors/warnings in it and try again.… | 25% |
| 33 | Ouvre la **palette de commandes** (*Command Palette*) avec . | `vscode-settings` | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 75% |
| | |  | f17 | Workspace settings are specific to a project and override user settings. | 0% |
| 34 | Tape ensuite ou . | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 0% |
| | |  | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 0% |
| 35 | Par sécurité, VS Code ignore dans les réglages qui pointent vers un programme externe. | `vscode-settings` | f20 | For enhanced security, such settings can only be defined in user settings and not at workspace scope. | 38% |
| | |  | f17 | Workspace settings are specific to a project and override user settings. | 25% |
| 36 | C'est le cas de ou du terminal externe Linux. | `vscode-settings` | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 20% |
| | |  | f20 | For enhanced security, such settings can only be defined in user settings and not at workspace scope. | 20% |
| 37 | Ces options restent réservées aux réglages utilisateur. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 40% |
| | |  | f18 | Select the Preferences: Open User Settings (JSON) command in the Command Palette (⇧⌘P (Windows, Linux Ctrl+Shift+P)) | 20% |
| 38 | Tu peux isoler des règles pour un seul langage avec un bloc dédié, comme dans . | `vscode-settings` | f21 | Language-specific editor settings always override non-language-specific editor settings, even if the non-language-specific setting has a narrower scope. | 38% |
| | |  | f20 | For enhanced security, such settings can only be defined in user settings and not at workspace scope. | 12% |
| 39 | Tu peux isoler des règles pour un seul langage avec un bloc dédié, comme dans . | `vscode-python-formatting` | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 12% |
| | |  | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 12% |
| 40 | Dans l'ordre de priorité de VS Code, un réglage spécifique à un langage prime sur un réglage général. | `vscode-settings` | f21 | Language-specific editor settings always override non-language-specific editor settings, even if the non-language-specific setting has a narrower scope. | 38% |
| | |  | f17 | Workspace settings are specific to a project and override user settings. | 12% |
| 41 | Même un bloc dans les réglages utilisateur l'emporte sur un réglage général de l'espace de travail. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 33% |
| | |  | f21 | Language-specific editor settings always override non-language-specific editor settings, even if the non-language-specific setting has a narrower scope. | 33% |
| 42 | Si le même bloc existe des deux côtés, celui de l'espace de travail a le dernier mot. | `vscode-settings` | f21 | Language-specific editor settings always override non-language-specific editor settings, even if the non-language-specific setting has a narrower scope. | 20% |
| | |  | f17 | Workspace settings are specific to a project and override user settings. | 10% |
| 43 | Pour ne plus te soucier des espaces ni des retours à la ligne, active deux options sous : - désigne Ruff comme **formatter** par défaut pour tous les fichiers Python. | `vscode-python-formatting` | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 31% |
| | |  | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 19% |
| 44 | - lance ce formatter automatiquement chaque fois que tu enregistres avec . | `vscode-python-formatting` | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 0% |
| | |  | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 0% |
| 45 | Par défaut, l'extension Ruff lit aussi les fichiers de configuration du projet, comme ou . | `ruff-editors-settings` | f16 | The default behavior, if configuration is unset, is to load the settings from the project's configuration (a ruff.toml or pyproject.toml in the project's directory), consistent with when running Ruff on the command-line. | 67% |
| 46 | Tu peux aussi formater à la main avec sous Windows ou sous Linux. | `vscode-python-formatting` | f23 | You can format your code by right-clicking on the editor and selecting Format Document, or by using the ⇧⌥F (Windows Shift+Alt+F, Linux Ctrl+Shift+I) keyboard shortcut. | 43% |
| | |  | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 14% |
| 47 | Elle souhaite supprimer un ajout inutile et tester son éditeur sans aucune extension. | `vscode-cli` | f8 | You can install and manage VS Code extensions from the command line. | 12% |
| | |  | f9 | Disable all installed extensions. Extensions will still be visible in the Disabled section of the Extensions view but they will never be activated. | 12% |
| 48 | La commande affiche la liste des identifiants . | `vscode-marketplace` | f6 | @installed - Show installed extensions. | 25% |
| | |  | f1 | Open the Extensions view by selecting the Extensions icon in the Activity Bar, or by running the View: Extensions command (⇧⌘X (Windows, Linux Ctrl+Shift+X)). | 0% |
| 49 | La commande affiche la liste des identifiants . | `vscode-cli` | f8 | You can install and manage VS Code extensions from the command line. | 50% |
| | |  | f9 | Disable all installed extensions. Extensions will still be visible in the Disabled section of the Extensions view but they will never be activated. | 0% |
| 50 | L'option ouvre une fenêtre propre sans rien désinstaller définitivement. | `vscode-cli` | f9 | Disable all installed extensions. Extensions will still be visible in the Disabled section of the Extensions view but they will never be activated. | 14% |
| | |  | f8 | You can install and manage VS Code extensions from the command line. | 0% |
| 51 | **Cause :** L'option manque sous . | `vscode-python-formatting` | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 25% |
| | |  | f23 | You can format your code by right-clicking on the editor and selecting Format Document, or by using the ⇧⌥F (Windows Shift+Alt+F, Linux Ctrl+Shift+I) keyboard shortcut. | 25% |
| 52 | Ou bien l'extension Ruff est restée installée côté Windows au lieu de WSL. | `vscode-wsl` | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 33% |
| | |  | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 22% |
| 53 | VS Code affiche l'erreur . | `vscode-settings` | f24 | If you try to change a setting (for example turning on Auto Save or selecting a new Color Theme) and you see "Unable to write into user settings. Please open user settings to correct errors/warnings in it and try again.… | 67% |
| | |  | f17 | Workspace settings are specific to a project and override user settings. | 33% |
| 54 | **Cause :** Ton fichier contient une erreur de syntaxe JSON. | `vscode-settings` | f24 | If you try to change a setting (for example turning on Auto Save or selecting a new Color Theme) and you see "Unable to write into user settings. Please open user settings to correct errors/warnings in it and try again.… | 83% |
| | |  | f19 | VS Code stores workspace settings at the root of the project in a .vscode folder. This makes it easy to share settings with others in a version-controlled (for example, Git) project. | 33% |
| 55 | Repère le soulignement rouge indiqué par VS Code et corrige le JSON. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 29% |
| | |  | f19 | VS Code stores workspace settings at the root of the project in a .vscode folder. This makes it easy to share settings with others in a version-controlled (for example, Git) project. | 29% |
| 56 | #### À retenir - Sur 8 Go de RAM, garde seulement WSL, Python ( ) et Ruff ( ). | `vscode-python` | f12 | The selected environment is used for IntelliSense, auto-completions, linting, formatting, and any other language-related feature. | 14% |
| 57 | #### À retenir - Sur 8 Go de RAM, garde seulement WSL, Python ( ) et Ruff ( ). | `vscode-python-formatting` | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 29% |
| | |  | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 29% |
| 58 | - Sous Windows avec WSL, les extensions d'outils comme Python et Ruff doivent tourner dans WSL, pas seulement côté Windows. | `vscode-wsl` | f11 | Local extensions that actually need to run remotely will appear dimmed and disabled in the Local - Installed category. Select Install to install an extension on your remote host. | 33% |
| | |  | f10 | VS Code runs extensions in one of two places: locally on the UI / client side, or in WSL. While extensions that affect the VS Code UI, like themes and snippets, are installed locally, most extensions will reside inside … | 25% |
| 59 | - Les réglages d'espace de travail ( ) priment sur les réglages utilisateur et se partagent avec l'équipe dans Git. | `vscode-settings` | f17 | Workspace settings are specific to a project and override user settings. | 62% |
| | |  | f20 | For enhanced security, such settings can only be defined in user settings and not at workspace scope. | 50% |
| 60 | - Un bloc avec et formate le code Python à chaque . | `vscode-settings` | f21 | Language-specific editor settings always override non-language-specific editor settings, even if the non-language-specific setting has a narrower scope. | 40% |
| | |  | f17 | Workspace settings are specific to a project and override user settings. | 20% |
| 61 | - Un bloc avec et formate le code Python à chaque . | `vscode-python-formatting` | f22 | You can also add the following setting to your User settings.json file to enable formatting on save for your code: "[python]": { "editor.formatOnSave": true } | 40% |
| | |  | f14 | Ruff https://marketplace.visualstudio.com/items?itemName=charliermarsh.ruff | 20% |

## Termes en gras absents du glossaire

- Limite-toi à l'essentiel.
- [^vscode-wsl],
- Évite les packs d'extensions.
- barre d'état
- Côté Windows (Local).
- Côté Ubuntu (WSL).
- Un
- réglages utilisateur

## Sorties de commande sans date de relevé

- aucune
