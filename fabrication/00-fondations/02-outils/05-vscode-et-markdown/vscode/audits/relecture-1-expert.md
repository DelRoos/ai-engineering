# Relecture expert — 0.2 / vscode

- **Leçon relue** : `00-fondations/02-outils/05-vscode-et-markdown/vscode/lecon.mdx`
- **Objectif** : `O3` (module `0.2`)
- **Date** : 23 décembre 2026
- **Verdict** : **0 bloquant, 7 majeurs, 5 mineurs**

---

## Constats

### Bloquants

Aucun bloquant.

### Majeurs

- [majeur] `lecon.mdx:88` — Syntaxe Markdown/MDX cassée pour le raccourci du terminal intégré : ``(`Ctrl+``)`` — un backtick ouvrant simple suivi de deux backticks fermants ferme le code en ligne après `Ctrl+` et laisse un backtick parasite avant `)` — remplacer par ``(`` `Ctrl+` ``)`` (comme aux lignes 47, 151, 166 et 179).
- [majeur] `assets/vscode-schema.svg:28` — Risque de débordement du texte hors du cadre : `Palette (Ctrl+Shift+P) / Ctrl+P` (31 caractères en `font-size="22"` gras, soit environ 387 px de large) est centré dans un `<rect>` de `width="350"` (`guide-pedagogique.md` § 1.7 : schéma lisible à 360 px) — raccourcir le libellé (par exemple `Command Palette (Ctrl+Shift+P)` ou réduire la taille de police / séparer sur deux lignes) et vérifier avec `outils/production/visuel.py`.
- [majeur] `assets/vscode-schema.svg:24` — Incohérence entre le schéma SVG et son texte alternatif (`lecon.mdx:57` et `plan.yaml:20`) : le texte alternatif annonce « deux éditeurs côte à côte (tarifs.py et README.md) », mais le bloc `Éditeur 2` du SVG affiche `Ctrl+\` au lieu de `README.md` — afficher `README.md` dans `Éditeur 2` (et éventuellement `Split (Ctrl+\)` en sous-titre discret ou dans le texte).
- [majeur] `lecon.mdx:13` et `sources.yaml:44-47` — Affirmation sur macOS non prouvée par la citation de `sources.yaml` : la phrase sur `Shell Command: Install 'code' command in PATH` renvoie à `[^vscode-cli]`, mais le fait `f2` dans `sources.yaml` ne cite que `"Windows and Linux installations should add the VS Code binaries location to your system path."` (vérifié par recherche web le 23 décembre 2026 sur `code.visualstudio.com` : la commande macOS existe bien, parfois libellée `Shell Command: Install 'code' and optionally 'copilot' commands in PATH`) — ajouter la citation exacte de la page `vscode-cli` pour macOS dans `sources.yaml`.
- [majeur] `lecon.mdx:47` — Raccourci et commande de menu confondus : `Ctrl+\`` bascule l'affichage du panneau terminal (`View > Terminal` ou `View: Toggle Terminal`), alors que `Terminal > New Terminal` crée un *nouveau* terminal (équivalent à `Ctrl+Shift+\``) — remplacer `Terminal > New Terminal` par `View > Terminal` (également cité dans `sources.yaml` fait `f17`) pour l'action d'afficher/masquer, ou préciser la nuance.
- [majeur] `lecon.mdx:9,19,29,31,183-191` et `docs/glossaire.md` — Termes techniques en gras absents de `docs/glossaire.md` : `dossier du projet`, `Explorer`, `Quick Open` et `Command Palette` manquent dans `docs/glossaire.md` (confirmé par recherche dans `docs/glossaire.md` ; `barre d'état`, `terminal intégré`, `VS Code` et `PATH` y sont bien présents). De plus, `terminal intégré` (ligne 21) n'est pas accompagné de son équivalent anglais `(*integrated terminal*)` à sa première apparition (`guide-pedagogique.md` § 3.1) — ajouter les termes manquants à `docs/glossaire.md` (hors périmètre de cette relecture) et préciser `(*integrated terminal*)` à la ligne 21.
- [majeur] `lecon.mdx` (ensemble du fichier) — Phrases trop longues : `python outils/contenu.py` signale **17 phrases de plus de 20 mots** (ex. ligne 13 : 21 mots et 22 mots ; ligne 39 : 27 mots et 22 mots ; ligne 41 : 21 mots), en écart avec `AGENTS.md` § 5 et `docs/guide-pedagogique.md` § 2 (« Phrases courtes : 20 mots au plus ») — découper les phrases concernées en deux phrases courtes.

### Mineurs

- [mineur] `lecon.mdx:13` — Incohérence terminologique : « depuis la palette de commandes » est écrit en français à la ligne 13 alors que le terme **Command Palette** est introduit à la ligne 31 puis utilisé en anglais aux lignes 47 et 123 — écrire « depuis la Command Palette (voir plus bas) » ou harmoniser.
- [mineur] `lecon.mdx:55` — Formulation imprécise pour un débutant : « chaque fenêtre reste centrée sur un seul dossier projet par défaut » laisse entendre qu'il existe un autre mode non expliqué — écrire simplement « chaque fenêtre reste centrée sur un seul dossier projet ».
- [mineur] `lecon.mdx:88` — Imprécision dans l'exemple 2 : « appuie sur `Ctrl+\` pour ouvrir `README.md` dans un second éditeur à droite » laisse croire que `Ctrl+\` ouvre `README.md`, alors qu'il duplique l'onglet actif (`tarifs.py`) — préciser qu'elle divise l'éditeur avec `Ctrl+\` puis ouvre `README.md` à droite (ou qu'elle utilise `Ctrl+P` puis `Ctrl+Entrée`).
- [mineur] `lecon.mdx:75` — Jargon non redéfini à la première apparition : « l'identifiant du build » emploie `build` sans rappel court (`docs/guide-pedagogique.md` § 3) — ajouter une courte glose (« version compilée ») ou parler d'« identifiant interne de la version ».
- [mineur] `lecon.mdx:113` — Détail hors sujet : « Dans `tarifs.py`, `for label, price in batches` extrait directement le nom et le prix de chaque tuple. » — cette explication de dépaquetage Python détourne l'attention du sujet VS Code et emploie `tuple` sans rappel — simplifier en « `tarifs.py` parcourt chaque produit et affiche son prix ».

---

## Vérifications effectuées

- **Longueur** : ~1 587 mots de prose (hors blocs de code, balises MDX et notes de bas de page), conforme à la cible `1 200 à 2 000 mots` (`docs/guide-pedagogique.md` § 2).
- **Contrôle automatique (`python outils/contenu.py`)** : les erreurs `front-matter` et sections de chapitre (`<Objectifs>`, `<Prerequis>`, `<Pourquoi>`, `<Resume>`) sont normales sur un fichier `<Notion>` isolé avant assemblage du chapitre ; alerte `17 phrase(s) de plus de 20 mots` retenue en majeur.
- **Code exécuté** : le script `tarifs.py` de l'exemple 2 (`lecon.mdx:90-102`) a été exécuté avec Python ; sa sortie correspond exactement aux lignes 107–110 (`Total catalogue : 23000 FCFA`).
- **Conformité `AGENTS.md` § 4–7** : aucun assistant de code IA recommandé à l'étape 0, tutoiement respecté, ancrage local cohérent (Lomé, Kara, karité, FCFA), coût zéro.

## Faits non vérifiés

- **Sortie de `code --version`** (`lecon.mdx:70-72` : `1.148.0`, `661626d0e72f97806550790a98fb87116c9db825`, `x64`, relevée le 23 décembre 2026) : non exécutée dans cet environnement.
- **Pages archivées locales** : les fichiers `.txt` des 4 sources (`vscode-cli`, `vscode-ui`, `vscode-editing`, `vscode-terminal`) n'étaient pas présents dans `pages/` ; la vérification s'est appuyée sur `sources.yaml`, `audits/tableau-faits.md` et une recherche web sur `code.visualstudio.com` (23 décembre 2026).
