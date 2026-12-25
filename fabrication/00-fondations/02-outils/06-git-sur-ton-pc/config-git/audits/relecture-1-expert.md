# Relecture expert — `0.2/config-git`

Relecture effectuée le 23 décembre 2026 sur `lecon.mdx`, `sources.yaml`, `plan.yaml`, `journal.md` et `assets/config-git-schema.svg`, à partir de `audits/tableau-faits.md` et des référentiels (`AGENTS.md`, `docs/guide-pedagogique.md`, `docs/format-contenu.md`, `docs/glossaire.md`, `00-fondations/02-outils/fiche.md`).

## Constats par gravité

### Bloquant

- [bloquant] lecon.mdx:113,133-136,167 — Les sorties relevées exposent le nom d'utilisateur Windows réel (`<utilisateur>`) et le nom de machine réel (`<machine>`) dans `C:/Users/<utilisateur>/AppData/Local/Temp/tmp.rYhxp7MNm5/...` et `<utilisateur>@<machine>.(none)` — `AGENTS.md` § 6 interdit de mettre des données personnelles réelles dans le dépôt ; de plus, ces chemins Windows temporaires rompent la cohérence avec le fil rouge (Koffi / Awa sous WSL Ubuntu) — Anonymiser le `HOME` et le nom de machine lors du relevé (ou utiliser un compte de test dédié comme `koffi` / `/home/koffi` sur WSL) et régénérer les trois sorties sans `<utilisateur>` ni `<machine>`.

### Majeur

- [majeur] lecon.mdx:24 — L'affirmation « Aujourd'hui, la convention courante est `main`[^pro-git-setup] » attribue à `pro-git-setup` une information absente de la citation correspondante — Dans `sources.yaml`, le fait `f10` cite Pro Git (« Par défaut Git crée une branche nommée master… Depuis Git version 2.28, vous pouvez définir un nom différent pour la branche initiale ») sans mentionner `main` ni une « convention courante » — Ajouter une source officielle qui documente l'usage de `main` (par exemple la documentation Git ou GitHub sur la branche par défaut) ou reformuler pour s'en tenir à ce que dit `f10` (que `main` est un choix courant pour remplacer `master`, sans attribuer cette convention à `pro-git-setup`).
- [majeur] lecon.mdx:38 — La configuration `core.editor` avec VS Code (`code --wait`) et le rôle de `--wait` ne portent aucun renvoi vers une source — `docs/format-contenu.md` § 3.1 exige un renvoi pour chaque fait vérifiable (option et comportement d'un outil), et `sources.yaml` ne contient aucune source sur VS Code — Lire et ajouter la page officielle de VS Code / Pro Git couvrant `code --wait` dans `sources.yaml` et poser le renvoi `[^...]` sur la ligne 38.
- [majeur] lecon.mdx:44 — Les chemins `/home/<ton-nom>/.gitconfig` (WSL) et `%USERPROFILE%` / `C:\Users\<ton-nom>\.gitconfig` (Windows) sont donnés sans source pour WSL et avec un renvoi `[^pro-git-setup]` qui ne les mentionne pas — `sources.yaml` (`f3`) indique uniquement `Fichier ~/.gitconfig : Spécifique à votre utilisateur…` sans parler de WSL ni de `%USERPROFILE%` — Sourcer les chemins Windows/WSL avec une documentation officielle (`git-config` ou Git for Windows / WSL) ajoutée à `sources.yaml`, ou signaler le point à vérifier si aucune source n'est lue.
- [majeur] lecon.mdx:124-128 — L'introduction de l'Exemple 3 annonce « Il lance `git config --list`, puis ajoute `--show-origin` », mais le bloc `bash` n'exécute que `git config --list --show-origin` — Comparaison directe entre la ligne 124 et les lignes 126-128 de `lecon.mdx` — Aligner l'introduction et le bloc de code : soit exécuter `git config --list` puis `git config --list --show-origin` avec leurs sorties, soit écrire directement qu'il lance `git config --list --show-origin`.

### Mineur

- [mineur] lecon.mdx:49 — L'alternative `($XDG_CONFIG_HOME/git/config)` cite `[^pro-git-setup][^git-config-doc]`, mais aucun fait extrait dans `sources.yaml` (`f1`-`f18`) ne mentionne `$XDG_CONFIG_HOME` — Vérification de `sources.yaml` (seul `~/.gitconfig` figure dans `f3` et `f18` ne détaille pas XDG) — Ajouter l'extrait correspondant de `git-config` dans `sources.yaml` ou retirer cette parenthèse secondaire.
- [mineur] lecon.mdx:48,52 — Ligne 48 écrit `[chemin]/etc/gitconfig` alors que ligne 52 et `assets/config-git-schema.svg:18` écrivent `/etc/gitconfig` — Lecture comparée de `lecon.mdx:48,52` et `assets/config-git-schema.svg:18` — Harmoniser la notation (ou préciser en une courte incise que sous Windows le fichier se trouve dans le dossier d'installation de Git).
- [mineur] lecon.mdx:42 — `ton **dossier personnel**` est mis en gras comme terme technique sans l'équivalent anglais en italique — `docs/glossaire.md` classe `dossier personnel (le)` en catégorie B (*home directory*) et `docs/guide-pedagogique.md` § 3.1 demande « **dossier personnel** (*home directory*) » à la première apparition en gras — Ajouter `(*home directory*)` ou retirer le gras si le terme est considéré comme déjà acquis en 0.0.
- [mineur] lecon.mdx:118,152,237 — Trois phrases dépassent légèrement la limite de 20 mots (`guide-pedagogique.md` § 2) : ligne 118 (21 mots), ligne 152 (22 mots) et ligne 237 (22 mots) — Comptage automatique sur `lecon.mdx` (la leçon totalise 1 418 mots de prose, dans la cible 1 200–2 000 mots) — Couper ou raccourcir ces trois phrases d'un à deux mots pour rester à 20 mots au plus.
- [mineur] lecon.mdx:217 — Le dépôt du deuxième mini-exercice est nommé `site-kara/` au lieu de `site-karite/` — Comparaison avec les exemples 2 et 3 (`site-karite`) — Remplacer `site-kara/` par `site-karite/` pour la cohérence du fil rouge.

## Faits non vérifiés

- `%USERPROFILE%\.gitconfig` et `$XDG_CONFIG_HOME/git/config` n'ont pas été vérifiés contre une page lue dans `sources.yaml` (absents des citations extraites dans `sources.yaml`).
- L'option `code --wait` de VS Code n'a pas été exécutée ni vérifiée contre une source dans `sources.yaml`.
- Les sorties de `git init`, `git branch --show-current` (`main`) et `git config` ont été vérifiées localement sur Git 2.47.1 (`git version 2.47.1.windows.1`) le 23 décembre 2026 ; le texte complet des pages archivées dans `pages/` n'a pas été trouvé localement (dossier vide), la comparaison s'est donc appuyée sur `sources.yaml` et `audits/tableau-faits.md`.

## Bilan chiffré

- **Bloquants** : 1
- **Majeurs** : 4
- **Mineurs** : 5
- **Total** : 10
