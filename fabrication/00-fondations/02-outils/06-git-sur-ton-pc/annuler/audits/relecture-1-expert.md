# Relecture expert — 0.2 / annuler

Relecture effectuée selon `.claude/agents/relecteur-expert.md` sur le dossier `annuler/` (`lecon.mdx`, `sources.yaml`, `plan.yaml`, `journal.md`, `audits/tableau-faits.md`, `assets/annuler-schema.svg`).

## Constats par gravité

### Bloquant

Aucun constat bloquant.

### Majeur

- [majeur] `lecon.mdx:11,13,43` (et `docs/glossaire.md`) — Trois termes techniques en gras introduits dans la leçon et listés dans `<Vocabulaire>` (`working tree`, `HEAD`, `revert`) sont absents de `docs/glossaire.md` — Preuve : `audits/tableau-faits.md` § « Termes en gras absents du glossaire » et recherche dans `docs/glossaire.md` (aucune entrée pour ces trois termes) — Correction attendue : ajouter `working tree`, `HEAD` et `revert` dans `docs/glossaire.md` (section « Outils du développeur », module `0.2`) avec leur catégorie, genre, définition courte et prononciation.

- [majeur] `assets/annuler-schema.svg:31-35` — Chevauchement visuel entre la flèche verticale de `git restore --staged` (`x=230`, de `y=185` à `y=93`) et les deux lignes de texte de `git restore` (`y=145` et `y=168`, démarrant à `x=15` et s'étendant jusqu'à `x≈242–280`) — Preuve : en `monospace` `font-size="18"`, `"git restore <fichier>"` (21 caractères) mesure environ 227 px depuis `x=15` (`x≈242 > 230`), et `"Écrase les édits non indexés"` (28 caractères) dépasse également `x=230` — Correction attendue : décaler le texte des actions ou acheminer les flèches sans traverser les libellés (par exemple placer les trois flèches au-dessus des libellés ou décaler les libellés sous la zone des flèches).

- [majeur] `lecon.mdx:23,65,91,195` (et `assets/annuler-schema.svg:32`) — Emploi du faux-ami « édits » au sens de « modifications » (« édits non validés », « ses édits », « édits locaux », « édits non indexés ») — Preuve : en français standard (niveau B1, `docs/guide-pedagogique.md` § 3 et § 3.1), « édit » signifie décret officiel et non *edit* ; le terme ne figure pas dans `docs/glossaire.md` — Correction attendue : remplacer « édits » par « modifications » dans `lecon.mdx` (lignes 23, 65, 91, 195) et dans `assets/annuler-schema.svg` (ligne 32).

- [majeur] `lecon.mdx:195` — Phrase de 25 mots dépassant la limite de 20 mots (`AGENTS.md` § 5, `docs/guide-pedagogique.md` § 2) — Preuve : `python outils/contenu.py lecon.mdx` signale `! alerte phrases-longues : 1 phrase(s) de plus de 20 mots. 25 mots : « La seconde recopie cette version propre vers le working tree, ce qui e… »` — Correction attendue : couper la phrase en deux phrases courtes (≤ 20 mots chacune), par exemple : « La seconde recopie cette version propre vers le working tree. Tes modifications locales sont ainsi effacées[^git-restore]. »

### Mineur

- [mineur] `lecon.mdx:159` — Citation légèrement tronquée du message d'erreur de `git revert` sur un working tree non propre — Preuve : exécution réelle sur `git version 2.47.1.windows.1` le 23 décembre 2026 : Git affiche `error: Your local changes to the following files would be overwritten by merge:` suivi du nom du fichier, puis `Please commit your changes or stash them before you merge.`, `Aborting` et `fatal: revert failed`, et non `error: Your local changes would be overwritten by merge` — Correction attendue : citer le message exact (`error: Your local changes to the following files would be overwritten by merge:`) ou préciser qu'il est abrégé.

- [mineur] `sources.yaml:29-36` (et `lecon.mdx:37`) — L'affirmation « Le livre officiel Pro Git recommande désormais `git restore` et `git restore --staged` pour annuler des actions courantes[^progit-annuler] » renvoie vers `progit-annuler`, mais aucun fait dans `sources.yaml` ne cite le passage correspondant de Pro Git — Preuve : `audits/tableau-faits.md` ligne 30 (proximité 11 % face à `f6`/`f7`) ; le passage existe bien dans `pages/19b3a86e93ffb73a.txt` lignes 564–618 (qui précise Git `2.25.0` et montre `git restore --staged` et `git restore`) — Correction attendue : ajouter un fait `f15` dans `sources.yaml` citant `pages/19b3a86e93ffb73a.txt` (lignes 564–589) pour justifier le renvoi `[^progit-annuler]`.

- [mineur] `lecon.mdx:12` — Répétition du gras sur `**staging area**` à sa deuxième apparition (« La **staging area** (zone d'attente, aussi appelée *index*) »), alors que le terme a déjà été introduit en gras à la ligne 3 — Preuve : `docs/guide-pedagogique.md` § 3.1 (« ensuite : le terme anglais, en texte normal, sans traduction ») — Correction attendue : retirer le gras à la ligne 12 (`La staging area (appelée aussi *index*)`).

- [mineur] `lecon.mdx:200` — Note de contrôle : `outils/contenu.py` signale des bloquants de front matter et de sections (`<Objectifs>`, `<Prerequis>`, `<Pourquoi>`, `<Resume>`) ainsi que `erreurs-frequentes` (2 au lieu de 3), et `outils/production/sources.py` signale 4 alertes `fait-sans-renvoi` sur les lignes « Sortie relevée le 23 décembre 2026 ». Ces alertes sont normales au stade de leçon isolée avant assemblage du chapitre (`docs/format-contenu.md` § 3.1 exempte les sorties exécutées de renvoi), mais devront être vérifiées au vert après assemblage dans `cours/`.

## Vérifications exécutées

- `python outils/contenu.py .../lecon.mdx` : 1 alerte réelle (`phrases-longues`, 25 mots ligne 195) ; les autres bloquants sont liés au statut de leçon isolée hors fichier de chapitre.
- `python outils/production/sources.py .../annuler` : 0 bloquant, 4 alertes (faux positifs sur les sorties datées).
- Exécution réelle des 3 exemples et du cas d'erreur 2 dans un dépôt temporaire sous `git version 2.47.1.windows.1` : les sorties des exemples 1, 2 et 3 sont conformes ; seul le libellé de l'erreur 2 diffère légèrement (signalé ci-dessus).
- Longueur : ~1 696 mots (hors code et notes), dans la cible 1 200–2 000 mots.

## Faits non vérifiés

- Accessibilité en ligne des 4 URLs de `sources.yaml` au moment de la relecture (vérification faite sur les pages en cache dans `ai-engineer-fabrication/pages/`, datées du 23 décembre 2026).
- Cas particulier de `git restore` supprimant un fichier suivi absent de la source de restauration (`lecon.mdx:23`, `f5`) et option `-n` / `--no-commit` de `git revert` (`lecon.mdx:45`, `f14`) : conformes aux citations dans `sources.yaml`, non rejoués en terminal lors de cette relecture.
