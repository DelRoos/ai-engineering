# Journal de production — 0.2 / vscode

## Plan

### Décisions
- La leçon part du problème quotidien de Koffi et Aïcha (ouvrir des fichiers isolés et basculer entre deux fenêtres) pour montrer pourquoi ouvrir le dossier projet avec `code .` change tout.
- On couvre uniquement l'usage quotidien demandé (CLI `code .`, zones de l'interface et Explorer, Command Palette `Ctrl+Shift+P`, Quick Open `Ctrl+P`, recherche globale `Ctrl+Shift+F`, split d'éditeur `Ctrl+\`, terminal intégré ``Ctrl+` ``), sans refaire l'installation déjà vue en 0.0 ni anticiper les extensions/réglages (`vscode-extensions`) ou Git (`vscode-git`).
- Aucun assistant de code IA (Copilot, etc.) n'est mentionné, conformément à `AGENTS.md` § 6 pour l'étape 0.
- Le fil rouge reste le site de la coopérative de karité de Kara (Koffi et Aïcha à Lomé).

### Écarté
- Les workspaces multi-racines (multi-root workspaces) et le débogage avancé (breakpoints) : hors programme de cette leçon d'introduction à l'usage quotidien.
- Les réglages `settings.json` détaillés et les extensions : traités dans la leçon suivante `vscode-extensions`.

### Doutes
- Aucun doute bloquant sur les raccourcis : les touches Windows/Linux (`Ctrl+...`) et macOS (`Cmd+...`) sont toutes sourcées depuis la documentation officielle VS Code (`code.visualstudio.com/docs`).
- Attention sur clavier AZERTY français : la touche `` ` `` (backtick) pour ``Ctrl+` `` peut demander `AltGr+7` ou varier selon la disposition ; on le signale brièvement avec l'alternative du menu (`Terminal > New Terminal`) qui marche sur tous les claviers.

## Rédaction

### Décisions
- La leçon suit l'ordre logique du quotidien : ouvrir le projet (`code .`), comprendre les zones de l'interface et l'Explorer (`Ctrl+B`), naviguer au clavier (`Ctrl+P`, `Ctrl+Shift+P`, `Ctrl+Shift+F`), diviser l'éditeur (`Ctrl+\`, `Ctrl+1`/`2`), puis lancer les commandes dans le terminal intégré (``Ctrl+` ``).
- Deux exemples progressifs : un premier en bash (`code --version` relevé le 23 décembre 2026 + `code .`), un second en Python exécutable (`tarifs.py` pour la coopérative de karité de Kara) qui illustre le travail en split avec `README.md` et l'exécution dans le terminal intégré.
- Deux erreurs fréquentes ciblées : `code: command not found` (PATH / macOS) et l'ouverture d'un fichier isolé au lieu du dossier projet.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Dans ton terminal Ubuntu, place-toi à la racine du projet et tape `code .` » | f1 |
| « Tu peux aussi passer un nom de fichier ou un chemin relatif à `code` » | f3 |
| « Si le fichier n'existe pas encore, VS Code le crée pour toi » | f3 |
| « Sous Windows et Linux, l'installation place normalement `code` dans le **PATH** » | f2 |
| « Sur macOS, tu dois parfois lancer une fois la commande `Shell Command: Install 'code' command in PATH` » | f2 |
| « Deux options de la ligne de commande servent souvent : `-r` réutilise... `-n` ouvre... » | f4 |
| « De plus, VS Code rouvre automatiquement le dernier dossier et les derniers onglets » | f7 |
| « Une fois le dossier ouvert, la fenêtre de VS Code se divise en six zones principales » | f5 |
| « À l'extrême gauche, une bande verticale d'icônes forme la barre d'activité » | f5 |
| « Par défaut, elle montre l'**Explorer**... Tu peux y créer, renommer, déplacer ou supprimer... » | f8 |
| « En bas, le panneau (*Panel*) regroupe le **terminal intégré**, les sorties et les erreurs » | f6 |
| « Tout en bas, la **barre d'état** (*status bar*) indique le contexte du projet » | f6 |
| « Appuie sur `Ctrl+B` (ou `Cmd+B` sur macOS) pour la masquer ou la réafficher » | f9 |
| « Le premier est **Quick Open** (ouverture rapide), ouvert avec `Ctrl+P` » | f11 |
| « Le deuxième est la **Command Palette** (palette de commandes), ouverte avec `Ctrl+Shift+P` » | f10 |
| « Le troisième est la recherche dans tout le projet, lancée avec `Ctrl+Shift+F` » | f14 |
| « Avec `Ctrl+Shift+J` (ou le bouton `...`), tu peux filtrer certains dossiers » | f15 |
| « Tu peux diviser l'éditeur actif avec `Ctrl+\`... ou en cliquant sur l'icône *Split Editor* » | f12 |
| « Pour passer rapidement d'un groupe à l'autre au clavier, appuie sur `Ctrl+1`, `Ctrl+2` ou `Ctrl+3` » | f13 |
| « Appuie sur ``Ctrl+` ``... ou passe par `Terminal > New Terminal` » | f17 |
| « Ce terminal démarre automatiquement à la racine du dossier ouvert dans l'Explorer » | f16 |
| « Tu peux aussi ouvrir plusieurs terminaux avec ``Ctrl+Shift+` ``... ou en diviser un avec `Ctrl+Shift+5` » | f18 |
| « Si tu ouvres un dossier inconnu en mode restreint (*Restricted Mode*), VS Code bloque l'ouverture du terminal » | f19 |
