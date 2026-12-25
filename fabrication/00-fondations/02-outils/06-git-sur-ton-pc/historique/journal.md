# Journal de production — `0.2/historique`

## Plan

- **Décisions** :
  - Structurer la leçon autour du modèle des trois zones (`working tree`, `staging area`, `HEAD`/historique), qui rend immédiate la différence entre `git status`, `git diff`, `git diff --staged`, `git log` et `git show`.
  - Reprendre le fil rouge de Koffi et Aïcha à Lomé sur le dépôt `kara-karite` (coopérative de karité de Kara), en enchaînant un même scénario réaliste sur les 3 exemples : modification double de `catalogue.md` (`MM`), modification simple de `tarifs.md` (` M`), fichier non suivi `notes.txt` (`??`), puis commit et inspection avec `git log --oneline -n 3` et `git show 5d4d9f2`.
  - Garder 3 termes nouveaux au plus : `working tree`, `HEAD`, `hash` (en plus des termes déjà vus en 0.2 : `staging area`, `untracked`, `commit`, `diff`, `log`).
- **Écarté** :
  - Les filtres avancés de `git log` (`--author`, `--grep`, `-S`, `--graph`), qui sont réservés au chapitre 8 (`git-log-avance`).
  - L'option `-p` de `git log`, pour ne pas surcharger la leçon face à `git show <commit>`.
- **Doutes** :
  - Aucun doute technique : toutes les commandes ont été exécutées dans Git sur ce PC le 23 décembre 2026 et vérifiées contre Pro Git (fr) et la documentation officielle Git.

## Rédaction

- **Décisions** :
  - Exemples bash marqués `{/* ne pas exécuter : commande git dans un dépôt local temporaire */}` car ils supposent un dépôt Git déjà initialisé avec plusieurs commits ; toutes les sorties ont été relevées en vrai via `run_git_examples.sh` le 23 décembre 2026.
  - Schéma SVG `assets/historique-schema.svg` créé à la main (`viewBox="0 0 540 330"`, fond `#f8fafc`, textes >= 16 px en unité SVG, soit >= 10-14 px selon la largeur, couleurs contrastées sans noir/blanc purs).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « C'est la salle d'embarquement où tu places les modifications sélectionnées avec `git add` pour le prochain commit » | f1, f4 |
| « Un pointeur nommé **HEAD** désigne le commit actuel sur lequel tu travailles » | f1, f13 |
| « La commande `git status` dresse l'état des lieux entre ces trois zones » | f1 |
| « Git copie un fichier dans la staging area au moment exact où tu lances `git add` » | f4 |
| « Ajoute l'option `-s` (ou `--short`) pour obtenir un résumé compact » | f2 |
| « La colonne de gauche indique l'état dans la staging area / droite working tree » | f2 |
| « Les lettres les plus fréquentes sont `A`, `M` et `??` » | f3 |
| « Pour voir les lignes exactes ajoutées, modifiées ou supprimées, utilise `git diff` » | f5 |
| « Lancée sans argument, `git diff` compare ton working tree à la staging area » | f6 |
| « ajoute l'option `--staged` (synonyme de `--cached`) » | f8 |
| « La commande `git diff --staged` compare la staging area au dernier commit (`HEAD`) » | f7 |
| « `git log` affiche la liste des commits passés en ordre chronologique inversé » | f9 |
| « `--oneline` affiche chaque commit sur une seule ligne avec son hash abrégé » | f10 |
| « `-n <nombre>` limite l'affichage aux N derniers commits » | f11 |
| « `git show <commit>` affiche les informations, le message et le diff du commit (ou `HEAD` par défaut) » | f13, f14 |
| « Git envoie par défaut les sorties longues dans un outil de pagination » | f12 |
