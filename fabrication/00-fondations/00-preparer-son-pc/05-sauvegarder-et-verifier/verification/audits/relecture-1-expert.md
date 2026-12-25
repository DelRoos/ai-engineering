# Relecture expert — `0.0/verification`

Relecture de `lecon.mdx` et `assets/verification-schema.svg` par rapport aux sources (`sources.yaml`, `audits/tableau-faits.md`), au code réel de `outils/check.py` et aux règles du dépôt (`AGENTS.md`, `docs/guide-pedagogique.md`, `docs/format-contenu.md`, `docs/glossaire.md`).

## Bloquants

- [bloquant] `lecon.mdx:40-45, 49, 80, 201` et `assets/verification-schema.svg:28` — La leçon et le schéma affirment que `python outils/check.py <chemin>` exécute à la fois `pytest` et `ruff` sur `starter/` et affiche les erreurs `ruff` (comme `F401`) à l'apprenant — Preuve : dans `outils/check.py` (lignes 404–417 et 441–449), `python outils/check.py <chemin>` sans `--production` appelle uniquement `apprenant()`, qui lance `pytest` seul (`pytest(exercice, cible, ["--tb=short"])`). La fonction `ruff()` (lignes 350–362) n'est appelée que dans `production()` (`--production`, ligne 398), et analyse `solution` et `tests` (`ruff check --quiet solution tests`), jamais `starter/`. — Correction attendue : expliquer que `python outils/check.py <chemin>` exécute `pytest` sur `starter/`, et que pour vérifier la propreté du code avec `ruff`, l'apprenant doit lancer `ruff check starter/` (ou `ruff check <fichier>`) séparément ; mettre à jour le texte alternatif (ligne 49) et le schéma (`assets/verification-schema.svg:28`) en conséquence.

- [bloquant] `lecon.mdx:56, 76-77, 88, 121, 180, 189, 202` — La leçon affirme que l'option `--details` de `outils/check.py` est nécessaire pour voir le message précis d'échec d'un test (« Sans elle, tu vois seulement le résumé rouge du nombre de tests en échec ») — Preuve : dans `outils/check.py` (lignes 441–446), `args.details` est transmis uniquement à `r.afficher(args.details)` dans la branche `--production` ; la fonction `apprenant(e, args.cible)` ne reçoit pas `args.details`. Exécution vérifiée le 3 décembre 2026 : `python outils/check.py templates/exercice` et `python outils/check.py templates/exercice --details` produisent exactement la même sortie (`✗ templates/exercice : 6 failed ... → NotImplementedError: À toi de jouer : calcule la moyenne des ventes.`). — Correction attendue : supprimer l'explication erronée sur `--details` (lignes 76–77) et retirer `--details` des commandes apprenant (lignes 56, 88, 121, 180, 189, 202).

## Majeurs

- [majeur] `lecon.mdx:43, 80` — La leçon attribue à la source `ruff-linter` des informations absentes des faits et citations extraits dans `sources.yaml` (`f4`, `f5`) : détection des « erreurs de syntaxe » et « variables oubliées », affichage du « fichier » et de la « ligne concernée », et signification de `F401` (« import inutilisé ») — Preuve : `sources.yaml` (`f4` indique seulement que `ruff check` analyse les fichiers Python trouvés dans des fichiers ou dossiers ; `f5` indique seulement que les codes de règles sont de type Flake8, comme `F401`). — Correction attendue : soit sourcer ces précisions depuis la documentation officielle de Ruff dans `sources.yaml`, soit s'en tenir aux faits sourcés.

- [majeur] `lecon.mdx:42-43` — Les termes techniques **`pytest`** et **`ruff`** apparaissent en gras comme nouveaux termes mais sont absents de `docs/glossaire.md` (signalé aussi dans `audits/tableau-faits.md`) — Preuve : `docs/glossaire.md` ne contient ni `pytest` ni `ruff`, et `docs/guide-pedagogique.md` § 3.1 impose de consulter et compléter `docs/glossaire.md` pour chaque terme technique introduit. — Correction attendue : ajouter `pytest` et `ruff` dans `docs/glossaire.md` (catégorie A) et les reprendre dans l'encadré `<Vocabulaire>` du chapitre.

## Mineurs

- [mineur] `lecon.mdx:42` — L'expression `code de sortie` est employée sans explication pour un public débutant en module 0.0 — Preuve : `docs/guide-pedagogique.md` § 3 (« Chaque terme technique est défini à sa première apparition »). — Correction attendue : ajouter une brève définition entre parenthèses ou en une phrase (par exemple : le nombre que le programme renvoie au terminal quand il se termine).

- [mineur] `lecon.mdx:89` — « La commande `git status` indique que ton dépôt est propre et sans fichier cassé. » — Preuve : `git status` indique l'état des fichiers suivis/modifiés/non suivis dans Git, pas si un fichier est « cassé » (syntaxe ou fonctionnement). — Correction attendue : reformuler en « indique que ton dépôt est propre (aucun fichier modifié ou oublié) ».

- [mineur] `lecon.mdx:100-115` — Le titre de l'exemple 1 annonce la vérification des « cinq outils », mais `code --version` est absent du bloc de commandes (lignes 100–106) et de la sortie (lignes 108–113), seulement mentionné après coup dans le texte (ligne 115) — Preuve : lecture directe de `lecon.mdx:95-115`. — Correction attendue : inclure `code --version` dans les commandes et sa sortie, ou adapter le texte de l'exemple.

## Termes à ajouter au glossaire

- `pytest` — Cat. A — *test runner* Python — Outil qui exécute automatiquement les tests Python et vérifie les résultats attendus — « paï-test » — Module 0.0
- `ruff` — Cat. A — *linter* Python — Outil rapide qui repère les erreurs de style et les défauts dans le code Python — « reuf » — Module 0.0

## Faits non vérifiés

- `lecon.mdx:109-110` : les versions exactes `Python 3.14.4` et `git version 2.53.0` annoncées comme relevées le 3 décembre 2026 n'ont pas pu être reproduites sur l'environnement Windows d'audit (où `python --version` renvoie `Python 3.13.4` et `git --version` renvoie `git version 2.47.1.windows.1`), car elles proviennent vraisemblablement d'un environnement WSL/Ubuntu distinct. En revanche, `pytest 9.0.3` et `ruff 0.17.6` concordent avec `outils/requirements.txt` et avec l'exécution locale.
- `lecon.mdx:62, 73` : les temps d'exécution (`0.15s` et `1.2 s`) varient selon la machine (`0.36s`–`0.46s` et `1.5 s` lors de nos exécutions sur `templates/exercice`), mais le format des messages de sortie de `outils/check.py` est exact.
