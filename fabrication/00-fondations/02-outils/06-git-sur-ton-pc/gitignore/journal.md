# Journal de production — `0.2/gitignore`

## Plan

- **Décisions** : centrer la leçon sur l'usage concret de `.gitignore` dans un projet Python/web (fil rouge de la coopérative de karité de Kara : `.venv/`, `__pycache__/`, `*.log`, `.env`, exports lourds), la syntaxe des motifs (`*.log`, `dossier/`, `!exception`, `**/`), l'ordre de priorité (du haut vers le bas, piège du dossier parent exclu) et le réflexe `git rm --cached` quand un fichier est déjà suivi. Mentionner brièvement `.git/info/exclude` pour les règles personnelles non partagées.
- **Écarté** : `core.excludesFile` global en détail, `git check-ignore -v` (hors programme de la leçon), et la réécriture complète d'historique (`git filter-repo`) pour purger un secret déjà poussé sur un dépôt distant (mentionner seulement que si un secret a déjà été commité/poussé, il faut le révoquer/changer).
- **Doutes** : aucun ; les faits Git viennent directement de `git-scm.com/docs/gitignore`, `git-scm.com/docs/git-rm` et Pro Git FR. Les sorties seront relevées en réel avec Git Bash.

## Rédaction

- **Structure** : Problème (fil rouge Koffi & Aïcha à Lomé/Kara) -> Pourquoi ignorer (`.venv/`, `__pycache__/`, `*.log`, fichiers volumineux, `.env`/secrets) -> Comment Git lit `.gitignore` (untracked, `#`, `.git/info/exclude`) -> Syntaxe et ordre de lecture (`*`, `/`, `dossier/`, `**/`, `!`, piège du dossier exclu) -> Piège du fichier déjà suivi (`git rm --cached`) -> Analogie du hangar de Kara -> Schéma SVG -> 3 exemples exécutés -> 2 erreurs fréquentes -> 2 mini-exercices -> À retenir -> `<Vocabulaire>`.
- **Nouveaux termes proposés pour `docs/glossaire.md`** : `fichier suivi` (catégorie B), `secret` (catégorie B).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour dire à Git de ne pas les voir, tu crées un fichier nommé `.gitignore` » | f1 |
| « Les journaux d'exécution (`*.log`) changent aussi à chaque lancement » | f13 |
| « Ajoute `.env` dans `.gitignore` dès la création du projet, avant même ton premier `git add` » | f14 |
| « Le fichier `.gitignore` est un simple fichier texte placé à la racine du projet » | f14 |
| « Ainsi, Koffi et toute l'équipe partagent exactement les mêmes règles d'exclusion quand ils clonent le dépôt » | f4 |
| « Chaque ligne de `.gitignore` contient un motif qui décrit un nom de fichier ou de dossier » | f3 |
| « Une ligne vide aère le fichier sans rien exclure » | f2 |
| « Une ligne qui commence par `#` est un commentaire ignoré par Git » | f2 |
| « Lorsque tu lances `git status` ou `git add`, Git parcourt les fichiers untracked (non suivis) de ton dossier » | f1 |
| « Il ne l'affiche plus dans `git status` et ne l'ajoute pas lors d'un `git add .` » | f13 |
| « Au lieu de modifier `.gitignore`, écris ce motif dans `.git/info/exclude` » | f5 |
| « `*.log` : l'astérisque `*` remplace n'importe quelle suite de caractères, sauf le slash `/` » | f9 |
| « Sans slash dans le motif, Git cherche cette fin de nom partout, à la racine comme dans les sous-dossiers » | f7 |
| « `/TODO.txt` : un slash au début (ou au milieu, comme `docs/brouillon.txt`) ancre le motif par rapport au dossier qui contient le `.gitignore` » | f7 |
| « `dossier/` : un slash à la fin cible uniquement un dossier et tout ce qu'il contient » | f8 |
| « Un fichier ordinaire nommé `dossier` n'est pas touché » | f8 |
| « `**/cache/` : deux astérisques suivis d'un slash (`**/`) ciblent `cache/` à n'importe quelle profondeur » | f10 |
| « À l'inverse, `abc/**` ignore tout le contenu du dossier `abc`, et `a/**/b` traverse zéro ou plusieurs dossiers intermédiaires » | f11 |
| « `!important.log` : le point d'exclamation `!` au début inverse la règle pour ré-inclure un fichier exclu plus haut » | f6 |
| « Au sein d'un même fichier, le dernier motif qui correspond décide du résultat » | f3 |
| « Si tu exclues un dossier entier avec `logs/`, Git n'entre pas dans ce dossier » | f6 |
| « Une exception placée ensuite, comme `!logs/important.log`, n'a alors aucun effet » | f6 |
| « Retiens bien cette règle : `.gitignore` n'agit jamais sur un fichier déjà suivi » | f1 |
| « Pour que Git oublie `.env` sans l'effacer de ton disque dur, tu dois le retirer de la staging area (zone d'attente, aussi appelée index) avec `--cached` » | f12, f15 |
| « Cette commande supprime le fichier de l'index uniquement et le laisse intact sur ton disque » | f15 |
| « Comme `.env` est déjà listé dans `.gitignore`, il ne réapparaîtra plus dans les prochains commits » | f12 |
