# Relecture expert (étape 8) — `0.2/stash` — 25 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Pages ouvertes : c6a0532494a6f084.txt (git-stash), f7c43d803e07aadf.txt (Pro Git, remisage), 4b246607669898a6.txt (git-switch).

## Contrôles relancés par le relecteur

- `contenu.py` sur la leçon seule (sans `--lecon`) : 16 bloquants, tous sur le front matter et les sections du cadre (`Objectifs`, `Prerequis`, `Pourquoi`, `Resume`), attendus pour une leçon isolée.
- `sources.py` : 0 bloquant, 8 alertes (prix inventés du fil rouge, dates de relevé) : rien à corriger.
- Exemples 1 et 2 et les deux `<Erreur>` rejoués avec Git 2.54.0, `LANG=C` : sorties identiques au caractère près (hors hash).
- Schéma rendu à 360 px avec `rsvg-convert` : juste et lisible.

## Bloquant

Aucun.

## Majeur

- [majeur] lecon.mdx:196 — Cause du conflit trop large : « L'entrée touche un fichier modifié depuis la mise de côté. Git signale alors un conflit ». Une modification du même fichier sur une autre ligne ne crée pas de conflit. Preuve par exécution (Git 2.54.0) : entrée qui change la ligne 7, commit qui change la ligne 1 du même fichier ; `git stash pop` réussit (code 0). La phrase reprend une formule trop générale de Pro Git (f24, ligne 604 de la page) ; le plan disait bien « si la même ligne a changé depuis ». Correction : « Ton commit et l'entrée changent la même ligne de `catalogue.md`. Git ne peut pas choisir seul, il signale un conflit. » Garder le renvoi sur la notion de conflit ; ajouter une phrase sans renvoi, présentée comme un constat : un changement ailleurs dans le fichier se fusionne sans problème.
- [majeur] lecon.mdx:243 (et 58-60) — « `drop` la supprime sans retour » va plus loin que la source : la doc dit que l'entrée « cannot be recovered through the normal safety mechanisms », puis donne une méthode de récupération (`git fsck --unreachable | grep commit …`, lignes 880-886 de c6a0532494a6f084.txt). `pop` et `drop` affichent aussi le hash de l'entrée (`Dropped stash@{1} (9ef01c5…)`). La ligne 60 est juste ; la puce « À retenir » ne l'est pas. Correction : « `drop` la supprime, et la récupérer est difficile ».
- [majeur] lecon.mdx:9, 11, 19, 253 (et définition du glossaire proposé dans journal.md) — « modifications non enregistrées » / « fichier modifié et non enregistré » est ambigu : pour Awa dans VS Code, « enregistrer » = Ctrl+S. Git ne voit pas une modification non sauvegardée dans l'éditeur (`git stash` répond `No local changes to save`, et le texte de l'onglet finira sur `main` au prochain Ctrl+S). Le chapitre 6 écrit « non enregistrées dans un commit » (06-git-sur-ton-pc.mdx:1229, 1337, 1339, 1387, 1957). Correction : « non enregistrées dans un commit » (ou « pas encore dans un commit ») aux lignes 9, 11, 19, 253 et dans la définition du glossaire ; ajouter : sauvegarde tes fichiers dans VS Code avant `git stash`.

## Mineur

- [mineur] lecon.mdx:198-202 et 245 — Après la résolution, `git add catalogue.md` laisse le fichier dans la staging area (`git status -s` : `M  catalogue.md`, M en première colonne) ; après un `pop` sans conflit, le fichier revient hors de la staging area. Correction : une phrase qui le dit, avec `git restore --staged catalogue.md` (leçon `annuler`, et proposé par Git dans sa sortie).
- [mineur] lecon.mdx:54 — « Le fichier revient modifié, mais il n'est plus dans la staging area » est faux pour un nouveau fichier ajouté avec `git add` (constaté : revient en `A  new.md`). Correction : « Un fichier déjà suivi revient modifié, mais plus dans la staging area. »
- [mineur] lecon.mdx:21 et 241 — « Ton dossier redevient propre : `git switch` ne trouve plus rien à écraser » oublie les fichiers non suivis ; `git switch` peut refuser aussi (`error: The following untracked working tree files would be overwritten by checkout: t.md … Aborting`). Correction : « les fichiers suivis redeviennent propres » et renvoi à la section sur les fichiers non suivis.
- [mineur] lecon.mdx:39 — Les numéros glissent aussi dans l'autre sens : après `pop` ou `drop`, `stash@{1}` devient `stash@{0}`. Correction : une phrase.
- [mineur] lecon.mdx:37, 50, 54 — Même renvoi répété dans un paragraphe (`doc-git-stash` ×2 l. 37, ×3 l. 50 ; `pro-git-remisage` ×3 l. 54), contraire à consignes/redaction.md. Correction : un seul renvoi en fin de paragraphe.
- [mineur] lecon.mdx:11 — « si le changement ferait perdre » → « si le changement faisait perdre ».
- [mineur] lecon.mdx:77 — Sorties chez Awa : Ubuntu 24.04 fournit Git 2.43.0 ([Ubuntu Packages, noble, git](https://packages.ubuntu.com/noble/git), vérifié le 25 décembre 2026) ; non exécuté. La langue peut aussi différer si Ubuntu est en français. Correction : ajouter « ou si ton Ubuntu est en français ».
- [mineur] lecon.mdx:234 — `git status -s` affiche ` M contact.md` (espace en tête) ; le code en ligne avale l'espace. Correction : préciser « M dans la deuxième colonne » ou montrer un bloc `text`.
- [mineur] lecon.mdx:254 — Vocabulaire « untracked » : « n'a encore jamais enregistré » est faux pour un fichier ajouté avec `git add` mais jamais dans un commit ; la ligne 64 a la bonne définition. Même défaut dans docs/glossaire.md:539 (à signaler à l'intégrateur). Correction : « … que Git voit sur le disque mais qui n'a jamais été ajouté avec `git add` ».
- [mineur] assets/stash-schema.svg:20-21 — Lignes `galerie.md` en `font-size="26"` : 13 px à 360 px ; minimum 14 px. Correction : 28.
- [mineur] lecon.mdx:117 et 161 — Différence entre `Dropped refs/stash@{0}` (après `pop`) et `Dropped stash@{1}` (après `drop`) et hash entre parenthèses non expliqués. Correction : une demi-phrase.
- [mineur] lecon.mdx:25, 90, 129 — « Huile de karite », « marche de Kara » : accents manquants dans la prose et les messages. Remettre les accents et refaire les relevés, ou justifier au journal.

## Points vérifiés et justes

Refus de `git switch` et message `would be overwritten by checkout` ; `git stash` seul = `push`, `save` obsolète ; format de `git stash list` ; `pop`, `apply`, `drop` et `stash@{0}` par défaut ; `-u` et `-a` ; `No local changes to save` avec un seul fichier non suivi, puis `?? galerie.md` sur `main` ; marqueurs `Updated upstream` / `Stashed changes` et `The stash entry is kept in case you need it again.` ; mini-exercice 1 sans seconde réponse défendable, solution du 2 juste ; catégories (stash, untracked : A ; working tree déjà au glossaire) ; licences (paraphrases seulement ; Atlassian, licence inconnue, ne donne que le sens de WIP) ; sécurité ; profondeur.

## Faits non vérifiés

- Sorties avec Git 2.43.0 (Ubuntu 24.04 sous WSL).
- Langue par défaut des messages de Git dans un Ubuntu WSL neuf (probablement `C.UTF-8`, donc anglais).
- Mention « last updated in 2.98.0 » de la page git-stash (sans effet).

## Note de l'intégrateur

Le rapport propose « si elle ne veut pas le commiter » : verbe interdit (guide § 3.1), à écrire « l'enregistrer dans un commit ». La définition de `untracked` du glossaire (l. 539) sera corrigée par l'intégrateur.
