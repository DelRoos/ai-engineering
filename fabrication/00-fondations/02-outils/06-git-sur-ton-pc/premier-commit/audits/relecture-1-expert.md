# Relecture expert — `premier-commit` (étape 8)

Leçon relue : `00-fondations/02-outils/06-git-sur-ton-pc/premier-commit/lecon.mdx` (1 546 mots hors code, notes et vocabulaire ; cible 1 200–2 000 mots respectée).
Vérifications exécutées :
- `python outils/contenu.py .../lecon.mdx` : les erreurs de front-matter et sections globales (`<Objectifs>`, `<Prerequis>`, `<Pourquoi>`, `<Resume>`) sont attendues sur une leçon isolée avant assemblage du chapitre ; 2 alertes remontées (`erreurs-frequentes` et 1 phrase de 21 mots).
- `python outils/production/sources.py .../premier-commit` : 0 bloquant, 3 alertes sur les dates de relevé des sorties de commande (normales).
- Exécution réelle des commandes Git (`git init -b main`, `git status`, `git add`, `git commit -m`) dans un dossier temporaire : toutes les sorties des exemples et de l'erreur 1 correspondent exactement.

## Défauts relevés

- [majeur] `lecon.mdx:25` — Définition incomplète de **untracked** : la phrase indique « absent du dernier instantané », ce qui omet les fichiers nouveaux déjà ajoutés à la staging area (absents du dernier instantané mais bel et bien suivis). — Preuve : `sources.yaml` (`f10`, `progit-enregistrer`) : « tout fichier de votre copie de travail qui n’appartenait pas à votre dernier instantané et n’a pas été indexé. » — Correction attendue : écrire « (non suivi, absent du dernier instantané et pas encore indexé) ».

- [majeur] `assets/premier-commit-schema.svg:13-38` — Taille de police insuffisante sur écran mobile : avec `viewBox="0 0 600 220"` et des textes en `16px`–`18px`, le rendu sur un écran de `360 px` de large réduit la taille effective à environ `9,6 px`–`10,8 px`. — Preuve : `docs/guide-pedagogique.md` § 1.7 (« lisible sur un écran de 360 px de large (texte de 14 px au moins une fois réduit, peu d'éléments) »). — Correction attendue : augmenter la taille de police dans le SVG (au moins `23px`–`24px` pour une largeur de `600`) ou réduire la largeur du `viewBox` / empiler les zones pour garantir au moins `14 px` effectifs à `360 px`.

- [mineur] `lecon.mdx:11` — Dépassement léger de la citation `[^git-init]` : la phrase attribue à `[^git-init]` la présence de « sa configuration » dans `.git/`, alors que le fait `f1` de `sources.yaml` cite uniquement `objects`, `refs/heads`, `refs/tags` et `template files`. — Preuve : `sources.yaml` (`f1`) et `tableau-faits.md` ligne 11. — Correction attendue : s'en tenir aux éléments de `f1` (ou sourcer `config` sur la page `git-init` / `progit-demarrer` si besoin).

- [mineur] `lecon.mdx:43` — Renvoi imprécis pour `git add .` : la phrase cite `[^git-init][^progit-enregistrer]` alors que `progit-enregistrer` n'a aucun fait sur `git add .` dans `sources.yaml` (`f13` vient d'un exemple de `git-init`). — Preuve : `sources.yaml` (`f10`, `f13`, `f18`). — Correction attendue : citer `[^git-add]` (ou garder `[^git-init]` seul pour l'exemple `f13` et retirer `[^progit-enregistrer]`).

- [mineur] `lecon.mdx:53` — Phrase de 21 mots (dépasse la limite de 20 mots). — Preuve : `outils/contenu.py` (`alerte phrases-longues`) et `docs/guide-pedagogique.md` § 2. — Correction attendue : scinder en deux phrases courtes, par exemple : « Chaque commit reçoit un identifiant unique : une empreinte SHA-1 de 40 caractères hexadécimaux (`0` à `9`, `a` à `f`). On l'appelle **hash**[^progit-rudiments]. »

- [mineur] `lecon.mdx:221` — Emploi du verbe francisé « commiter » dans la définition de **Source Control** (repris de `docs/glossaire.md:522`). — Preuve : `docs/guide-pedagogique.md` § 3.1 (« Pas de verbe inventé (« commiter »), sauf ceux listés dans le glossaire »). — Correction attendue : remplacer « relire et commiter les changements » par « relire et faire un commit des changements » (ou « valider les changements »).

## Faits non vérifiés

- Aucun fait technique non vérifié sur le comportement de Git (toutes les commandes et sorties ont été testées localement).
- Les 6 URL externes de `sources.yaml` n'ont pas été re-téléchargées en direct lors de cette relecture (vérification effectuée sur les citations exactes archivées dans `sources.yaml` et `audits/tableau-faits.md`).
