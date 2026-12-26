# Journal de fabrication — `0.2/branches-distantes`

## Recherche — 2026-12-26

### Décisions
- Recherches (WebSearch) : « Pro Git branches de suivi à distance origin/master git fetch », « docs.github.com getting changes from a remote repository git fetch git pull », « docs.github.com pushing commits to a remote repository delete remote branch git push --delete ».
- Pages lues avec `lire_page.py` le 2026-12-26 : Pro Git fr « Branches de suivi à distance » (cœur de la leçon : marque-pages, fetch, push d'une branche, branche amont, `-vv`, nombres calculés en local, pull, `--delete`) ; `git-fetch/2.53.0` (description, `--prune`, section UPSTREAM BRANCHES, PRUNING, exemple `git fetch origin`) ; `git-pull/2.53.0` (fetch puis intégration de l'amont ; `--ff-only` par défaut ; `--no-rebase`) ; `git-push/2.53.0` (`-u`, `--delete`, signes `*` et `-`, échec sans amont) ; `git-switch/2.50.0` (`--guess`) ; `git-remote/2.53.0` (`set-head`, `refs/remotes/<nom>/HEAD`) ; `git-init/2.52.0` (`--bare`) ; deux pages de la doc de GitHub en anglais (« Getting changes… », « Pushing commits… »).
- Pages déjà en cache, ouvertes et citées : `git-branch/2.51.0` (lue le 2026-12-26 : `-r`, `-a`, `-vv`), `gitglossary/2.53.0` (lue le 2026-12-26 : *bare repository*, *remote-tracking branch*, *upstream branch*), licence du dépôt `github/docs` (README lu le 2026-12-25 : CC BY 4.0 pour la documentation).
- Règle commune 17 (pages versionnées) : `git-fetch`, `git-pull`, `git-push`, `git-status`, `git-remote` et `gitglossary` existent en `/2.53.0`. `git-switch/2.53.0` et `git-init/2.53.0` sont des pages de redirection (gardées dans le cache) ; d'après la liste « Changes in the … manual » des pages générales, la version en vigueur pour 2.53 est 2.50.0 pour `git-switch` (2.50.0 puis 2.55.0) et 2.52.0 pour `git-init` (2.52.0 puis 2.54.0) : ce sont elles que je cite. `git-branch/2.53.0` redirige vers 2.51.0 (constat de la leçon `reflog`).
- Règle commune 18 : seules les pages `docs.github.com/en/…` sont citées.

### Écarté
- `docs.github.com/fr/…` (traduction automatique, règle 18) ; Atlassian, DataCamp, Tower, freeCodeCamp, Baeldung, Coddy, gists : la doc officielle et Pro Git suffisent.
- `git-status/2.53.0` : lue, mais elle ne donne pas le texte « Your branch is ahead of… » ; le fait « git status montre l'avance et le retard » vient de la section UPSTREAM BRANCHES de `git-fetch`. Non citée.
- Pro Git fr « Travailler avec des dépôts distants » (en cache) : redondante avec « Branches de suivi à distance ».
- `git remote prune`, `git branch -u`, `@{u}`, `git fetch --all`, `push.autoSetupRemote`, `git checkout --track` : hors périmètre ou une option de plus sans besoin.

### Doutes
- Les pages versionnées affichent « last updated in 2.98.0 » (numérotation déjà notée au chapitre 8) ; sans effet.

## Extraction — 2026-12-26

### Décisions
- 51 faits, chacun avec sa citation exacte ; `sources.py` : 0 bloquant.
- f42 et f43 viennent de la même définition (*bare repository*) ; f33 et f34 des signes `-` et `*` de `git push`.
- f50 et f51 (`git pull` : `--ff-only` par défaut, `--no-rebase` lance `git merge`) ajoutés après la note de cohérence de l'intégrateur (alignement sur la leçon 9.3).

### Écarté
- Le passage de Pro Git sur le délai avant le nettoyage du serveur après `--delete` (« garde généralement les données pour un temps ») : vrai pour un serveur Git en général, rien ne dit que GitHub fait pareil ; non utilisé.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Problème : Koffi lit `up to date with 'origin/main'` alors qu'Aïcha vient de pousser. Ce piège porte toute la leçon : Git compare à sa copie locale, pas à GitHub.
- Terrain d'essai : un dépôt nu `github.git` joue GitHub, deux clones `koffi` et `aicha` jouent les deux PC. Raisons : Awa n'a pas de collègue pour pousser à sa place ; aucun forfait consommé ; dépôt neuf indépendant de l'état laissé par 9.3 (règle commune 3) ; mêmes commandes qu'avec GitHub sauf `git remote add` et `git clone`. L'exercice 0.2-ex36 utilise aussi des dépôts nus. « Dépôt nu » n'est pas mis en gras (pas un terme du glossaire, pour rester à 3 termes nouveaux) ; il est expliqué en une phrase (f41, f42, f43).
- Analogie : la photo du tableau d'affichage de la coopérative (`origin/main` = la photo, `git fetch` = nouvelle photo) ; deux limites dites (fetch télécharge vraiment les commits ; la photo ne montre pas les commits locaux).
- Vocabulaire, pour éviter un mot à double sens (défaut 16) : « branche distante » = la branche sur GitHub ; « branche de suivi à distance » = `origin/…` sur le PC (terme de Pro Git fr). Je n'emploie pas « branche de suivi » seul, que Pro Git fr donne à la branche locale reliée. « Branche amont » est distinguée en une phrase du remote nommé `upstream` de la leçon 9.7.
- Trois termes nouveaux : **branche de suivi à distance** (B, *remote-tracking branch*), **fetch** (A), **branche amont** (B, *upstream branch*). « remote » est rappelé sans gras : il est introduit par 9.3 (vérifié dans sa leçon finie : `**remote**`, « ri-mot »).
- Trois exemples : fetch puis fusion (fast-forward) ; nouvelle branche poussée avec `-u` puis récupérée par `git switch` ; suppression avec `--delete` puis `fetch --prune` et `branch -d`. Deux erreurs : `invalid reference` (pas de fetch) et `has no upstream branch` (push sans `-u`).
- Règle commune 12 : avant `git push origin --delete`, Aïcha lance `git status` et `git log --oneline origin/main..origin/page-recettes` (vide : rien ne se perd) ; la leçon dit que la suppression vaut pour toute l'équipe.

### Écarté
- Montrer `git checkout -b … origin/…` ou `--track` : `git switch <branche>` suffit (f38, f39).
- Parler de la fusion par pull request : renvoi en une phrase aux leçons suivantes (périmètres 9.5 et 9.6).

### Doutes
- aucun.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, vers 13 h (heure de Lomé), dans le dossier temporaire `ch9-branches-distantes/` (hors du dépôt), avec **Git 2.54.0** (`git --version`) sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`), `LANG=C LC_ALL=C TZ=Africa/Lome`, configuration propre au relevé (`GIT_CONFIG_GLOBAL` : `init.defaultBranch = main`, `color.ui = never`, `core.pager = cat`), `HOME` du relevé pour que `cd ~` y mène, `GIT_TERMINAL_PROMPT=0`, `GIT_SSH_COMMAND=false`. Identités réglées en local (sans `--global`) : Koffi Mensah <koffi@example.com> dans `koffi`, Aïcha Diallo <aicha@example.com> dans `aicha`. Les retours chariot des lignes de progression ont été traités comme dans un terminal (seul le dernier état de la ligne est gardé).
- Règle 20 : le « GitHub » est un dépôt nu local (`git init --bare -b main github.git`). Un seul lancement de `tout.sh` dans l'ordre de la leçon (dépôt d'essai, exemples 1 à 3, mini-exercice 2) ; les scénarios des erreurs et du mini-exercice 1 sont joués dans des copies (`err1`, `err2`, `mini1`, puis `mini1b`), pour ne pas changer le parcours d'Awa. Tous les hash de la leçon viennent de ce lancement. Transcription dans `audits/releves/releve-complet.txt` et `releve-mini1b.txt` (chemins remplacés par `/home/awa/…`), scripts dans `audits/releves/scripts/` (chemin temporaire remplacé par `<dossier-temporaire>`).
- Règle 20, lignes `To` et `From` : dans les sorties montrées, le chemin local est remplacé par l'adresse GitHub. Le format exact (`To github.com:koffi-kara-exemple/site-karite.git`, `From github.com:koffi-kara-exemple/site-karite`, sans `git@` ni, pour `From`, le `.git`) a été vérifié avec un faux `ssh` local (script qui lance la commande Git dans un dossier local, aucune connexion) : `audits/releves/releve-format-url-ssh.txt` et `scripts/faux-ssh.sh`. La leçon dit à Awa que chez elle ces lignes montreront le chemin de `github.git`.
- Lignes `remote:` : les lignes de progression (`Enumerating objects…`, `remote: Counting objects…`, `Unpacking objects…`) sont retirées des sorties, annoncées comme extraits ; la leçon dit que GitHub peut ajouter ses propres lignes `remote:`. Aucune ligne de GitHub n'est inventée.
- `cat horaires.md` plutôt que `ls` (macOS sépare les colonnes de `ls` par des tabulations ; le message de `cat` pour un fichier absent est le même sous Ubuntu).
- Constat du relevé : après le premier `git fetch`, le dépôt de Koffi (créé par `git init`, pas par un clone) a aussi `origin/HEAD -> origin/main`. La leçon l'explique en une phrase (f40) et dit de l'ignorer.
- Note de cohérence de l'intégrateur (9.3 finie) : sur des historiques divergents, la leçon reprend le choix de 9.3 (`git pull --no-rebase`, renvoi à la leçon précédente) dans le tableau des messages et dans la solution du mini-exercice 1, au lieu de `git merge origin/main` de ma première version. Relevé `mini1b` : `git pull` seul → `fatal: Need to specify how to reconcile divergent branches.` ; `git pull --no-rebase` → `Merge made by the 'ort' strategy.` ; `git push` passe ; `git status` → `up to date`. La phrase sur l'invitation d'Aïcha comme collaboratrice renvoie à 9.3 sans refaire la manipulation.
- Schéma `assets/branches-distantes-schema.svg` : 7 éléments (3 cadres, 3 flèches numérotées, une note). Cadre de la photo en pointillés, flèche du push d'une autre couleur et étiquetée : le sens ne repose pas sur la couleur seule. Texte à 28 px dans un `viewBox` de 720 de large (14 px à 360 px), rendu vérifié avec `rsvg-convert -w 360`. Mêmes noms et mêmes numéros que le texte et le résumé (`git pull = 1 puis 2`).
- Transparence (règle 11 de `commun.md`) : j'ai ouvert `outils/contenu.py` (fonction `verifier_notion`) pour mesurer la longueur comme lui : 1 874 mots de prose. Conclusion : dans la cible ; mes premières mesures (2 132) comptaient les définitions des notes et le texte alternatif, que l'outil retire.
- Alertes `fait-sans-renvoi` de `sources.py` (12) : toutes portent sur la date de mes relevés (« Sortie relevée le 26 décembre 2026 », « relevé du … ») ou sur un prix inventé du fil rouge dans un bloc. Pas de source externe possible.

### Écarté
- Montrer la sortie complète des push et fetch : longue, et ses lignes de progression varient (octets, vitesse).
- Montrer `git branch -vv` dans le mini-exercice 1 : la copie `mini1` contient déjà `page-contact`, ce qui dévoilerait le mini-exercice 2.

### Doutes
- Version de Git d'Awa (2.53) : les messages relevés avec 2.54 (`invalid reference`, `has no upstream branch`, `gone`, `can be fast-forwarded`) n'ont pas été relevés sur 2.53 ; le cadre du chapitre le dira (règle commune 6). Les lignes `hint:` peuvent changer.
- Sur le vrai GitHub, la branche par défaut et `origin/HEAD` sont réglées par GitHub ; je n'ai pas relevé ce cas (règle 19).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Les serveurs qui publient des dépôts utilisent en général ce genre de dépôt » | f42, f43 |
| « `git init --bare` en crée un » | f41 |
| « Ici, l'adresse du remote est un chemin de ton PC… » | relevé (`git remote add origin ~/…/github.git`, push réussi) |
| « Sur GitHub, Aïcha ne pourrait pousser que si Koffi l'avait invitée comme collaboratrice » | renvoi à la leçon 9.3 (déjà écrite), pas de renvoi propre |
| « Les sorties… relevées le 26 décembre 2026, avec Git 2.54 » | relevé |
| « GitHub peut ajouter ses propres lignes `remote:` » | règle commune 20 |
| « Ce nom n'a rien de spécial : c'est celui que `git clone` choisit par défaut » | f18 |
| « Son nom a la forme `remote/branche` » | f3 |
| « Elle te dit où était `main` sur le dépôt distant la dernière fois… » | f2 |
| « Git la déplace pendant les échanges réseau… Tant que ton dépôt ne contacte pas le serveur, `origin/main` ne bouge pas » | f1, f4 (renvoi pro-git-suivi) |
| « On n'y fait pas non plus de commit » | f44 |
| « `git fetch` télécharge les nouveaux commits et les nouvelles branches. Puis il déplace tes branches de suivi à distance » | f19 (et f5) |
| « Il ne fusionne rien dans tes branches » | f46 |
| « et ne touche pas à ton dossier de travail » | f13 |
| « Sans argument, il parle au remote de ta branche, ici `origin` » | f22 |
| « `git log --oneline main..origin/main` liste… (vu dans la leçon sur les branches) » | leçon `branches` (cours/07, ligne 125) + relevé |
| « Il lance d'abord `git fetch`. Puis il intègre la branche suivie… » | f28, f29 |
| « La documentation de GitHub le décrit comme un raccourci… » | f47 |
| « Pro Git préfère en général les deux commandes séparées, car `pull` peut surprendre » | f15 |
| « fais d'abord un commit de ton travail en cours » | f48 |
| « Le nom `origin/HEAD` dit seulement quelle est la branche par défaut… tu peux l'ignorer » | f40 (« not required ») |
| « C'est un fast-forward, comme dans la leçon « Fusionner deux branches » » | relevé (`Fast-forward`) + leçon `fusionner` |
| « Cette branche suivie est sa **branche amont** » | f8 |
| « C'est elle que `git pull` fusionne par défaut » | f45 |
| « Grâce à elle, `git push` et `git pull` sans argument savent où aller » | f9 |
| « `git clone` le fait pour la branche par défaut » | f25 |
| « Git range ce lien dans le fichier `.git/config` » | f24 |
| « le remote nommé `upstream`, que tu verras plus loin pour les forks » | périmètre 9.7 (règles communes) |
| « `git status` compare ta branche à sa branche amont, et compte les commits de chaque côté » | f23 |
| « `git branch -vv`… montre aussi le nom de la branche amont » | f37 (et f10) |
| Tableau des messages (textes des messages) | relevés du 26 décembre 2026 ; ligne « diverged » : `git pull --no-rebase` d'après 9.3 et f51, relevé `mini1b` |
| « ces nombres se calculent seulement avec les données de ton PC… fais d'abord un `git fetch` » | f11, f12 (et f14 implicite) |
| « Git ne les envoie pas seul : tu pousses celles que tu veux partager » | f6 |
| « Le `-u` lui donne aussi une branche amont, que `git pull` sans argument utilisera ensuite » | f30 |
| « Mais il n'a pas encore de branche locale où faire ses commits » | f7 |
| « `git switch page-recettes` la crée… avec cette branche amont… C'est le comportement par défaut » | f38, f39 (+ f26) |
| « `git branch -r`… `git branch -a`… » | f35, f36 |
| « Le `*` marque une branche nouvelle sur le dépôt distant » | f34 |
| « Dans les leçons suivantes, l'équipe fusionnera par une pull request » | périmètres 9.5 et 9.6 |
| « `git push origin --delete page-recettes` supprime la branche sur le dépôt distant » | f31 (et f16) |
| « Seule l'étiquette part, sur le serveur. Les commits déjà fusionnés restent donc dans `main` » | f17 ; seconde phrase = déduction (fusion vérifiée par `git log` vide), sans renvoi |
| « une autre écriture, `git push origin :page-recettes`, qui fait la même chose » | f49 (et f31 : « same as prefixing all refs with a colon ») |
| « Par défaut, Git garde ses données, même les étiquettes de branches supprimées… » | f21 |
| « `git fetch --prune` retire, avant de récupérer… » | f20 |
| « Le `-` marque une branche supprimée sur le dépôt distant » | f33 |
| « `gone` veut dire que la branche amont n'existe plus » | relevé (`[origin/page-recettes: gone]` après la suppression), constat |
| Erreur 1 (`invalid reference`) et sa cause | relevé `err1` (`git branch -a` sans `origin/page-recettes`) ; f7, f38 |
| Erreur 2 : « Avec le réglage par défaut, `git push` sans argument peut alors échouer » | f32 |
| Erreur 2 : « `--set-upstream`… est la forme longue de `-u` » | f30 (`-u, --set-upstream`) |
| Mini 1, solution 3 : « Un `git pull` seul s'arrêterait ici, car les historiques ont divergé » | f50 + relevé `mini1b` |
| Mini 1, solution 3 : « Git crée un merge commit et ouvre l'éditeur… `git push` passe… `up to date` » | relevé `mini1b` (`Merge made by the 'ort' strategy.`, `hint: Waiting for your editor…`) |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/` |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| branche amont (la) | B | *upstream branch*, *upstream* ; branche suivie | Branche distante (comme `origin/main`) reliée à une branche locale ; cible par défaut de `git pull` et `git push` sans argument, réglée par `git clone` ou `git push -u`. À ne pas confondre avec le remote nommé `upstream` | « eup-strim » | 0.2 |
| branche de suivi à distance (la) | B | *remote-tracking branch* | Étiquette locale (`origin/main`) qui montre où était une branche du dépôt distant au dernier échange réseau ; Git la déplace lui-même (`git fetch`, `git pull`, `git push`), on n'y fait pas de commit | — | 0.2 |
| fetch (le) | A | récupération ; `git fetch` | Commande Git qui télécharge les nouveaux commits et branches d'un dépôt distant et met à jour les branches de suivi à distance, sans rien fusionner dans tes branches (« faire un fetch ») | « fètch » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`.

### Relevé refait
- Un seul nouveau lancement de `tout.sh` le 26 décembre 2026 (Git 2.54.0, pseudo-terminal, `LANG=C`, `TZ=Africa/Lome`), dans l'ordre de la leçon. Ajouts : `git fetch` avant `git log --oneline origin/main..origin/page-recettes` dans l'exemple 3, et `git branch -a` chez Aïcha après la suppression (preuve que sa photo est partie). Les hash changent par position : `aedbda4`→`24d1970`, `59fa03d`→`c14d754`, `28ed710`→`442f332`, `4d74b7b`→`82073bc`. Une comparaison du relevé, hash et octets masqués, avec la version 1 ne montre aucune autre différence que les lignes ajoutées.
- `mini1b.sh` relancé sur ce nouveau dépôt : `git pull` seul s'arrête (`fatal: Need to specify how to reconcile divergent branches.`), `git pull --no-rebase` fusionne. Nouveau scénario `mini1c` : avec `git config pull.rebase false`, un `git pull` seul fusionne (`Merge made by the 'ort' strategy.`).
- Transcriptions et scripts mis à jour dans `audits/releves/`, chemins remplacés.

### Changements
- [majeur 1] Exemple 3 : `git fetch` ajouté avant la vérification. Le texte dit : « Vérifie donc d'abord, après un `git fetch`, que la branche n'a plus aucun commit absent de `main` : `git log --oneline origin/main..origin/page-recettes` doit être vide. Sans le fetch, tu vérifierais une vieille photo, et un commit récent d'un collègue t'échapperait. » « Rien ne se perd » est remplacé par « tous les commits de la branche sont déjà dans `main`. La suppression n'en efface donc aucun. » ; le fetch vide est commenté (« la photo était déjà à jour »). La demi-phrase facultative sur `git branch -d` qui refuserait chez le collègue n'est pas ajoutée : je ne l'ai pas relevée moi-même, et la limite des 2 000 mots est atteinte.
- [majeur 2] Mini-exercice 1, solution : « Sans réglage, un `git pull` seul s'arrêterait ici… Si tu as réglé `pull.rebase false` à la leçon précédente, un simple `git pull` fusionne. » ; tableau : « `git pull --no-rebase` (ou `git pull` si tu as réglé `pull.rebase false`, leçon précédente) ». Nouveaux faits f52 (`--ff-only` par défaut « when no method for reconciling divergent histories is provided ») et f53 (réglages `pull.rebase`, `pull.squash`, `pull.ff`), renvoi `[^doc-git-pull]` en fin de la seconde phrase ; relevé `mini1c`.
- [majeur 3] Raisonnement du mini-exercice 2 réécrit selon la proposition de l'expert (simple `git push` → erreur ; `git push origin page-contact` sans `-u` → push réussi mais sans branche amont ; `[origin/page-contact]` prouve le réglage fait par le `git switch` d'Aïcha).
- [mineur] `git switch` : « Il trouve une branche de suivi à distance de ce nom dans un seul remote, ici `origin`. » (f38).
- [mineur] Mini-exercice 1 : `git merge origin/main` accepté aussi (« Le fetch est déjà fait »).
- [mineur] Erreur 2 : « ne sait pas où envoyer cette branche, et il s'arrête ».
- [mineur] Terrain d'essai : le dépôt nu et `git clone github.git aicha` remplacent aussi la création du dépôt et le clone SSH ; formes exactes des lignes `To …/github.git` et `From …/github` chez Awa.
- [mineur] « Avant un `git pull`, fais d'abord un commit… C'est pareil avant un `git merge`, puisque `pull` fusionne lui aussi. » (la seconde phrase est une déduction, sans renvoi).
- [mineur] « Au même point que la photo » (tableau et exemple 2).
- [mineur] « Chez Aïcha, le push a aussi retiré la photo. » (relevé `git branch -a`).
- [mineur] Prononciation « eup-strim » (Vocabulaire et Glossaire proposé).
- Règle 21 (libellés de GitHub entre « », sans gras) : la leçon et le schéma ne citent aucun libellé de l'interface de GitHub ; le gras n'est porté que par les trois termes proposés au glossaire et par « Symptôme / Cause / Correction » des encadrés.
- Longueur : pour rester sous 2 000 mots après les ajouts, trois phrases sont raccourcies sans changer leur sens (invitation comme collaboratrice, dossier personnel, commentaire de l'exemple 3).

### Corrections refusées
- Aucune. Seule la demi-phrase facultative du majeur 1 n'est pas reprise (voir plus haut).

### Contrôles
- `contenu.py --lecon 0.2 branches-distantes --executer` : 0 bloquant, 0 alerte ; 1 996 mots de prose (mesure de `verifier_notion`).
- `sources.py` : 0 bloquant, 12 alertes `fait-sans-renvoi` (dates des relevés).
- `tableau_faits.py` : 39 renvois, 3 termes hors glossaire (lignes proposées), 0 sortie sans date.
