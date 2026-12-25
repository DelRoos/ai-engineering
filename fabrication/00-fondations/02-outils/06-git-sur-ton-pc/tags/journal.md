# Journal de fabrication — `0.2/tags`

## Plan

### Décisions
- Centrer la leçon sur les commandes locales du programme (`git tag`, `git tag -a ... -m "..."`, `git tag <nom>`, `git show <tag>`, `git tag -d <nom>`) et mentionner brièvement le fait que `git push` ne transfère pas les tags par défaut, avec renvoi explicite au chapitre 9 (« GitHub »).
- Utiliser l'analogie du marque-page dans un cahier de caisse de la coopérative de Kara, en précisant ses limites (un tag annoté embarque en plus auteur, date et message).
- Proposer deux exemples bash exécutés en réel dans un dépôt Git temporaire : le premier montre la création et l'inspection d'un tag annoté `v1.0.0`, le second compare tag léger vs tag annoté, tague un commit passé et supprime le tag temporaire avec `git tag -d`.

### Écarté
- Les tags signés cryptographiquement (`-s`, `-u`, `-v` avec GPG) et la suppression distante (`git push origin --delete`), hors périmètre de cette leçon d'introduction.
- `git checkout <tag>` (état HEAD détachée), réservé au chapitre 7 sur les branches.

### Doutes
- Aucun doute sur les faits sourcés depuis Pro Git (fr) et la documentation officielle `git-tag`.

## Rédaction

### Décisions
- Rédaction complète du déroulé pédagogique en 1 200 à 2 000 mots avec le fil rouge Koffi et Aïcha (coopérative de karité de Kara).
- Sorties des exemples et de l'erreur `already exists` relevées en réel le 23 décembre 2026 via Git Bash dans un dépôt temporaire.
- Schéma SVG créé dans `assets/tags-schema.svg` montrant la ligne de commits `c1 -> c2 -> c3` et la différence structurelle entre tag léger et tag annoté.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Git propose un repère lisible et fixe : le tag… » | f1 |
| « Un tag résout ce problème en collant un nom parlant… » | f1 |
| « Contrairement à une branche, ce repère ne bouge plus… » | f5 |
| « Tu obtiens ainsi un point de repère stable pour chaque release… » | f7 |
| « Git distingue deux types principaux de tags : le tag léger et le tag annoté. » | f4 |
| « Un tag léger (lightweight tag) est un simple nom posé sur un commit. » | f4 |
| « Git enregistre uniquement l'empreinte du commit ciblé dans un fichier… » | f5 |
| « Tu le crées avec la commande git tag suivie du nom choisi… » | f4 |
| « Un tag annoté (annotated tag) est un objet Git à part entière… » | f6 |
| « En plus de viser un commit, il stocke une somme de contrôle… » | f6 |
| « Il peut aussi recevoir une signature cryptographique avec GPG. » | f6 |
| « Tu crées un tag annoté avec l'option -a (annotate) et l'option -m… » | f8 |
| « Si tu omets -m, Git ouvre automatiquement ton éditeur… » | f8 |
| « Pour une publication officielle ou une version partagée… la documentation recommande le tag annoté… » | f6, f7 |
| « Réserve le tag léger à un repère temporaire ou personnel… » | f7 |
| « Pour afficher tous les tags du dépôt, tape simplement git tag… » | f2 |
| « Git les classe par ordre alphabétique, et non dans l'ordre chronologique… » | f2 |
| « Pour filtrer les noms avec un motif joker, ajoute obligatoirement l'option -l… » | f3 |
| « Pour consulter les détails d'un tag précis, utilise git show… » | f9 |
| « Sur un tag annoté, git show v1.0.0 affiche d'abord le créateur, la date et le message… » | f9 |
| « Sur un tag léger, git show affiche directement les informations du commit… » | f9 |
| « Tu peux étiqueter un commit plus ancien en ajoutant son identifiant… » | f11 |
| « …supprime-le avec l'option -d (delete) : git tag -d v1.1-test. » | f12 |
| « Par défaut, Git refuse aussi de créer un tag si ce nom existe déjà, sauf avec -f… » | f10 |
| « Par défaut, git push ne transfère pas les tags vers un dépôt distant. » | f13 |
