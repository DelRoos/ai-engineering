# Journal de fabrication — `0.2/git-grep`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « git grep documentation pathspec tracked files untracked --no-index » (anglais), « Pro Git livre français git grep recherche utilitaires » (français), « git grep search in a tag or older commit "git grep" pattern v1.0 tree » (anglais).
- Pages lues avec `lire_page.py` :
  - `https://git-scm.com/docs/git-grep` (référence de la commande), lue le 2026-12-26 ;
  - `https://git-scm.com/book/fr/v2/Utilitaires-Git-Recherche` (Pro Git fr, section « Git grep »), lue le 2026-12-26 ;
  - `https://git-scm.com/docs/gitglossary` (entrées *pathspec* et *tree-ish*) : déjà en cache, lue le 2026-12-25 (par une autre leçon) ; `lire_page.py` a renvoyé le cache, donc `date_consultation: 2026-12-25` ;
  - `https://www.gnu.org/software/grep/manual/html_node/File-and-Directory-Selection.html` (rappel de `grep -r`) : déjà en cache, lue le 2026-12-18 (leçon `lire-chercher`) ; `date_consultation: 2026-12-18`.
- Licences : documentation Git sous GPL-2.0-only (comme dans les leçons du chapitre 7) ; Pro Git sous CC BY-NC-SA 3.0 (cité et paraphrasé, aucun texte ni schéma recopié ; les exemples du livre sur le dépôt de Git ne sont pas repris) ; manuel GNU grep sous GFDL 1.3 ou plus récente.

### Écarté
- Copies de la page `git-grep` (kernel.org, web.mit.edu, man.archlinux.org, pages versionnées `git-grep/2.x`) : même texte que git-scm.com, parfois plus ancien.
- `git-scm.com/docs/git-grep/fr` : traduction de la page anglaise ; je cite l'original pour ne pas doubler la source.
- Pro Git anglais « Git Tools - Searching » : même contenu que la version française, que je préfère pour Awa.
- Billet Stanford (`git grep $(git rev-list --all)`) et Baeldung : hors périmètre (chercher dans tous les commits) et sources secondaires.

### Doutes
- ~~Numérotation 2.98.0 étonnante~~ — **doute clos** (relecture 1) : Git 2.98.0 est une vraie version, publiée le 21 décembre 2026. Le relecteur expert a vérifié que les phrases citées sont identiques mot pour mot dans la page versionnée `git-grep/2.45.0`, valable de 2.45.1 à 2.54.1. Elles valent donc pour Git 2.53 (Ubuntu 26.04) et 2.54 (relevés). `date_publication: "2026-12-21"` est gardée.

## Extraction — 2026-12-26

### Décisions
- 26 faits, chacun avec sa citation exacte (contrôlée par `sources.py`, 0 bloquant).
- La documentation ne dit pas en toutes lettres que `git grep` ignore `.git/` : elle dit qu'il cherche dans « the tracked files in the work tree » (f2). Le dossier `.git/` n'est pas un fichier suivi : c'est une déduction, montrée par le relevé (exemple 1), écrite sans renvoi propre.
- Que `--untracked` laisse de côté les fichiers ignorés se déduit de f22 (`--no-exclude-standard` « Only useful with --untracked ») et se voit dans le relevé (erreur 1 : `ventes.log` absent).

### Écarté
- `-p`, `--break --heading`, `--and`, `-e`, `--cached`, `-O`, `--max-depth` : hors du périmètre fixé (ligne 8.5). f25 (`-e`) est gardé dans `sources.yaml` mais pas utilisé.
- `git log -S` (Pro Git, même page) : périmètre de la leçon 8.4.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Problème : la présidente fixe le savon à 900 FCFA ; Aïcha corrige le catalogue et fait un commit, mais la page d'accueil dit encore 800 FCFA. Le nombre « 800 » se cherche bien, et il fait apparaître un vrai piège pour `-w` (l'huile à 2800 dans `prix.py`).
- Ordre : ce que voit `grep -r` (rappel, `.git/`, fichiers ignorés, brouillons) ; ce que voit `git grep` (fichiers suivis, contenu actuel) ; options (`-n -i -c` déjà connues, `-l -w` nouvelles) ; pathspec ; version passée (tag, hash) ; fichiers non suivis et hors dépôt.
- Analogie : le bureau de la coopérative (tout le bureau, corbeille comprise, contre le classeur des pages validées et les classeurs des mois passés), avec deux limites (classeur pas figé ; nouveau fichier seulement après `git add`).
- Un seul terme nouveau en gras : **pathspec** (A), absent du glossaire. **motif**, **fichier suivi**, **working tree**, **untracked** sont déjà au glossaire, rappelés à leur première apparition dans le fichier.
- Dépôt d'essai `kara-git-grep` (règle commune 3) : 2 commits, un tag `v1.0`, un fichier ignoré (`ventes.log`) et un fichier non suivi (`notes.md`). Tout se crée par `echo`, sans `sed -i` ni éditeur.

### Écarté
- `git grep -p` (fonction englobante) : utile, mais demande du code avec des fonctions et sort du périmètre.
- `HEAD~1` pour viser le commit d'avant : notation non enseignée ; je prends le tag `v1.0` et un hash court.
- `--no-index` détaillé : une seule phrase, `grep -r` suffit hors d'un dépôt.

### Doutes
- Les lignes de `.git/` que trouve `grep -rn 800 .` dépendent des identifiants et de l'horodatage : chez Awa, un hash ou une date peut contenir « 800 » par hasard. La leçon dit que ces lignes porteront son nom et d'autres identifiants ; elle ne promet pas un nombre exact pour son terminal.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, avec **Git 2.54.0** (`git --version`) sous macOS, dans `<dossier-temporaire>/ch8-git-grep/` (hors du dépôt de la formation), avec un `HOME` de relevé : `cd ~` y mène, et les chemins sont remplacés par `/home/awa/…` dans les fichiers gardés.
- Pseudo-terminal (règle commune 1) : `script -q /dev/null run.sh <commandes>`, stdin sur `/dev/null`, `LANG=C LC_ALL=C`, `TZ=Africa/Lome`, `color.ui = never` et `core.pager = cat` dans le `.gitconfig` du `HOME` de relevé, `\r` retirés.
- Identité locale (sans `--global`) : `Aïcha Diallo <aicha@example.com>` (règle commune 4) ; `init.defaultBranch = main` et `git init -b main`.
- Dates fixées (règle commune 14) : premier commit le 10 décembre 2026 à 09:00, second le 15 décembre 2026 à 10:30, fuseau `+0000`, par `GIT_AUTHOR_DATE` et `GIT_COMMITTER_DATE` dans des lignes cachées du script de relevé. La leçon ne demande jamais à Awa de régler ces variables ; elle prévient que ses identifiants, son nom et sa date seront différents. Aucun mini-exercice ne dépend d'une date.
- Transcriptions gardées dans `audits/releves/` (règle commune 2) : `depot.txt` (dépôt d'essai), `ex.txt` (exemples 1 et 2, comparaison `grep -rn`, erreur 2 avec `echo`, `fatal: not a git repository`, mini-exercice 2), `ex3-et-erreurs.txt` (exemple 3 et erreur 1, commandes exactes de la leçon), `mini.txt` (mini-exercices 1 et 2, sur une copie `kara-mini` du dépôt), `constats-pager-sous-dossier.txt` (pager, sous-dossier, version de `grep`). Les fichiers `commandes-*.txt` et `run.sh` permettent de refaire les relevés.
- `grep -rn` de la comparaison : la machine de relevé n'a que le `grep` de macOS (BSD grep 2.6.0, « GNU compatible »), pas GNU grep. Le format des lignes (`fichier:numéro:texte`) est le même ; l'ordre des fichiers dépend du système de fichiers. La leçon dit : « l'ordre des lignes peut changer chez toi ». Aucune ligne `binary file matches` n'est apparue, donc pas d'écart de message attendu sur ce point.
- Deux comportements constatés et écrits comme tels, sans renvoi (« constaté le 26 décembre 2026 ») : `git grep` passe par le pager quand la sortie va vers un terminal (relevé avec un `GIT_PAGER` témoin) ; lancé depuis `pages/`, il ne cherche que dans ce sous-dossier.
- « Une modification enregistrée avec Ctrl+S compte donc, même sans commit » : déduction de f4 (« recherche dans le répertoire de travail »), confirmée par le relevé du mini-exercice 1 ; écrite « constaté le 26 décembre 2026 ».
- Prix en FCFA déclarés inventés pour l'exemple. Hash cités dans la prose par 7 caractères (`d590f11`) ; les empreintes complètes n'apparaissent que dans un bloc `text` (lignes de `.git/logs`).
- Schéma `assets/git-grep-schema.svg` : vertical, 7 éléments (4 groupes numérotés dans le dossier, 3 commandes), rendu vérifié avec `rsvg-convert -w 360` (texte de 28 unités pour 720 de large, soit 14 px à 360 px). Chaque groupe porte son numéro et son nom en texte ; les bordures diffèrent aussi par le trait (plein, tirets, pointillés, double) : la couleur ne porte aucun sens seule.
- Transparence (règle 11) : `contenu.py` n'affiche que 5 phrases longues ; j'ai importé ses fonctions `phrases`, `nb_mots` et `sans_code` dans un petit script du dossier temporaire pour lister toutes les phrases de plus de 20 mots et calculer le total de mots comme l'outil. Conclusion : 6 phrases coupées en deux ou reformulées, sans style télégraphique. Total mesuré : 1 816 mots (calcul de l'outil) en version 1.
- Alertes `fait-sans-renvoi` de `sources.py` (16) : toutes portent sur les prix inventés du fil rouge ou sur la date de mes relevés (« sortie relevée le 26 décembre 2026 », « constaté »). Ce ne sont pas des faits externes : pas de renvoi possible ni utile (même traitement que dans la leçon `stash`).

### Écarté
- Messages de Git en français : non relevés (règle commune 6, le cadre du chapitre en parle).
- Montrer la ligne `Initialized empty Git repository in …` : elle contient le chemin du relevé ; seule la fin (`git log --oneline`, `git status -s`) est montrée.
- Un second exemple de « sortie trop longue » dans `less` : le pager est dit en une phrase, comme pour `git log`.

### Doutes
- Ordre et nombre exacts des lignes de `grep -rn 800 .` chez Awa (GNU grep, ext4 sous WSL, autres hash) : non relevés sur Ubuntu. La leçon l'annonce (« l'ordre des lignes peut changer chez toi », « des identifiants différents »).
- Chevauchement possible : la leçon 8.4 (`git-log-avance`) emploie aussi `-- <chemin>` ; si elle introduit le mot **pathspec**, l'intégrateur gardera une seule définition (ici, en 8.5, ou là-bas).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Rappel : avec `-r`, `grep` lit tous les fichiers du dossier donné, puis ceux de chaque sous-dossier » | f24 |
| « Il ne sait rien de Git. Dans un dépôt, « tous les fichiers » veut dire… » | déduction de f24 (aucun renvoi), montrée par le relevé de l'exemple 1 |
| « le dossier caché `.git/`, où Git range l'historique (leçon « Ton premier dépôt ») » | leçon déjà enseignée `premier-commit` (pas de renvoi) |
| « Certains de ses fichiers sont du texte lisible : ils gardent par exemple les messages de commit » | relevé de l'exemple 1 (`.git/COMMIT_EDITMSG`, `.git/logs/HEAD`) |
| « `git grep` affiche, lui aussi, les lignes qui contiennent un motif… » | f1 (renvoi groupé en fin de phrase suivante sur `doc-git-grep`) |
| « `git grep` cherche dans chaque fichier suivi du working tree » | f2 |
| « Un fichier suivi est un fichier que Git connaît : déjà ajouté avec `git add`, ou présent dans le dernier commit » | glossaire (fichier suivi), leçon `premier-commit` ; pas de renvoi |
| « Par défaut, `git grep` lit le contenu actuel de ces fichiers sur le disque » | f4 (pro-git-recherche) |
| « Une modification enregistrée avec Ctrl+S compte donc, même sans `git add` ni commit » | déduction de f4 + relevé `mini.txt` (` M pages/accueil.md`, constaté) |
| « Le livre Pro Git lui reconnaît aussi un avantage sur `grep` : il est vraiment rapide » | f20 |
| « Le motif se lit comme une regex de base… comme dans `grep` » ; « Chaque ligne trouvée commence par le nom de son fichier » | f26 ; f5 (un seul renvoi `doc-git-grep` en fin de paragraphe) |
| Tableau des options `-n -i -c -l -w` et « Toutes viennent de la documentation de `git grep` » | f6, f7, f9, f10, f8 |
| « `-w` … début de ligne, ou après un caractère qui ne fait pas partie d'un mot… Il doit finir de la même façon » | f8 |
| « Ainsi, `800` trouve « = 800 »… il ne trouve plus « 2800 » » | relevé de l'exemple 2 (`git grep -w 800`) |
| « Comme `git log`, `git grep` passe sa sortie à un outil de pagination, souvent `less` » | constat du 26 décembre 2026 (`constats-pager-sous-dossier.txt`) |
| « Si tu n'as rien réglé, Git demande à `less` de quitter seul quand tout tient sur un écran » | f27, f28 (doc-git-config) |
| Erreur 3, « Lancé depuis un sous-dossier, `git grep` ne cherche que dans ce sous-dossier… chemins à partir de là » | constat du 26 décembre 2026 (`constats-pager-sous-dossier.txt`, `v2-corrections.txt`) |
| « Attention : pour Git, une lettre accentuée compte comme un séparateur. `git grep -w karit` trouve donc « karité » » | constat du 26 décembre 2026 (`v2-corrections.txt`) ; confirmé par le relecteur avec `C.UTF-8` et `fr_FR.UTF-8` |
| « Le `--` marque la fin des options : ce qui suit est un pathspec » | f12 (renvoi `doc-git-grep` en fin de paragraphe) |
| « C'est un motif qui limite les chemins traités par une commande Git, comme `git add` ou `git grep` » | f14 |
| « Il peut être un dossier, comme `pages/`, ou un motif avec jokers » | f13 |
| « Dans un pathspec, c'est Git qui compare… pour Git, `*` peut traverser les dossiers » | f15 |
| « Donc `'*.md'` trouve `README.md`, mais aussi `pages/accueil.md` » | relevé de l'exemple 2 (et MINI2) |
| « La documentation donne le même usage pour… `.c` et `.h` suivis, sous-dossiers compris » | f16 |
| « Sans eux, le shell développe `*.md` lui-même… Il ne regarde que le dossier courant » | leçon `jokers` (déjà enseignée) + relevé de l'erreur 2 (`echo`) |
| « Il peut chercher dans n'importe quelle version enregistrée, pas seulement dans tes fichiers actuels » | f19 |
| « Git lit alors les fichiers tels qu'ils étaient dans cette version, à la place de ceux du disque » | f17 |
| « Git lit la version passée dans `.git/`, sans toucher à tes fichiers » | déduction (l'historique vit dans `.git/`, leçon `premier-commit`) + relevé (`git status -s` inchangé) |
| « Chaque ligne trouvée commence alors par le nom de la version, puis par celui du fichier » | relevé de l'exemple 3 |
| « L'option `--untracked` l'ajoute à la recherche, en plus des fichiers suivis » | f21 (renvoi groupé en fin de paragraphe) |
| « Les fichiers ignorés par `.gitignore` restent pourtant de côté : il faudrait une autre option » | f22 |
| « Hors d'un dépôt, Git répond `fatal: not a git repository (or any of the parent directories): .git` » ; « Il est en français si ton Ubuntu est réglé en français » | relevé `ex.txt` (HORS) ; règle commune 6 |
| « L'option `--no-index` de Git fait à peu près le même travail » | f23 |
| Erreur 1, « `git grep` ne cherche que dans les fichiers suivis » | f2 |
| Erreur 1, « Relance la même recherche avec `--untracked`, qui inclut les fichiers non suivis » | f21 ; sortie : `v2-corrections.txt` |
| Erreur 1, « Avec `git grep --untracked -n 800`, `notes.md` sort aussi, mais pas `ventes.log` » | relevés `ex3-et-erreurs.txt`, `v2-corrections.txt` |
| Erreur 2, « Git reçoit alors `*.md` tel quel, et son `*` traverse les dossiers » | f15 |
| Toutes les sorties `text` | relevés du 26 décembre 2026 (Git 2.54.0), `audits/releves/` |
| Les prix (800, 900, 2 500, 2800 FCFA) | exemple inventé du fil rouge, dit dans la leçon |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 5 importants, 12 mineurs).

### Nouveaux relevés
- `audits/releves/v2-corrections.txt` (commandes : `commandes-v2-corrections.txt`), Git 2.54.0, même méthode (pseudo-terminal, `LANG=C`, chemins remplacés par `/home/awa`) : `git grep --untracked -n "écoles"` (erreur 1) ; `cd pages` puis `git grep -n 800`, puis `cd ..` et la même commande (erreur 3) ; `git grep -n -w karit` (lettre accentuée) ; `git status -s` du dépôt principal.

### Changements
- [important 1] « `catalogue.md` n'apparaît pas : Aïcha l'a déjà corrigé, il dit 900 FCFA. » (la raison suit le mécanisme : fichier sur le disque, pas commit).
- [important 2] Pager : nouvelle source `doc-git-config`, dans sa page versionnée `git-scm.com/docs/git-config/2.53.0` (règle commune 17, lue le 26 décembre 2026 ; texte de `core.pager` identique à celui de la page de la dernière version, lue le 23 décembre 2026), faits f27 et f28 (`LESS=FRX`, « quit if one screen »). Phrase : Git passe sa sortie à un outil de pagination (constaté) ; si rien n'est réglé, `less` quitte seul quand tout tient sur un écran (renvoi) ; sinon `q`. « outil de pagination » reprend le mot de la leçon `historique` (pas de nouveau terme en gras).
- [important 3] « Au moins cinq lignes de plus » ; ajout : une ligne de plus peut sortir de `.git/` si un identifiant ou une date contient 800 par hasard (doute du journal remonté dans la leçon).
- [important 4] Erreur 1 : la correction relance `git grep --untracked -n "écoles"` (sortie relevée) ; la recherche de `800` avec `--untracked` reste en une phrase, pour dire que `ventes.log` reste exclu.
- [important 5] « fichiers Markdown (`.md`) de tout le dépôt, dans la version `v1.0` » dans le mini-exercice 2, et « fichiers Markdown » au début de la section pathspec.
- [mineur 1] Le cas du sous-dossier devient la 3e `<Erreur>` (symptôme : `prix.py` manque, chemin `accueil.md` sans `pages/` ; cause ; correction `cd ~/kara-git-grep`, « dossier principal du dépôt »). La phrase de la section des options est retirée.
- [mineur 2] Demi-phrase sur les lettres accentuées avec `-w` (`git grep -w karit` trouve « karité »), constat.
- [mineur 3] « même sans `git add` ni commit ».
- [mineur 4] « présent dans le dernier commit ». L'imprécision de `docs/glossaire.md` (ligne 226) est laissée à l'intégrateur.
- [mineur 5] Message `fatal: …` cité en entier, plus la demi-phrase de la règle commune 6 (français si Ubuntu en français).
- [mineur 6] L'avertissement « dossier déjà présent » passe avant le bloc du dépôt d'essai.
- [mineur 8] « Git sait en effet passer d'un commit à l'état du dossier racine du projet dans cette version ».
- [mineur 9] Vocabulaire et « Glossaire proposé » : « souvent placé après `--` ».
- [mineur 10] « En revanche, les fichiers ignorés… ».
- [mineur 11] « donne les mêmes lignes » (le préfixe change).
- [mineur 12] Doute sur 2.98.0 clos (partie Recherche).

### Règle commune 17 (version de la documentation)
- Options ajoutées pendant cette passe : aucune nouvelle option de `git grep` (`--untracked` et `-w` étaient déjà cités ; l'expert a vérifié leurs phrases dans `git-grep/2.45.0`, valable de 2.45.1 à 2.54.1 : il n'existe pas de page 2.53.0 distincte, l'historique de la page indiquant « 2.45.1 → 2.54.1 no changes »). Seule source nouvelle : `git-config`, citée dans sa page 2.53.0 (paragraphe `core.pager` identique mot pour mot à la dernière version).

### Corrections refusées ou non appliquées
- [mineur 7, facultatif] Demi-phrase sur `*.md` qui « marche par hasard » dans un dossier sans fichier `.md` : non ajoutée, pour la longueur (1 948 mots après les ajouts obligatoires, limite 2 000). L'erreur 2 et l'habitude des guillemets couvrent déjà la conduite à tenir.

### Longueur et contrôles
- 1 948 mots de prose (calcul de l'outil, même script de mesure que la version 1). Deux phrases de plus de 20 mots apparues avec les corrections ont été coupées.
- `contenu.py --executer` : 0 bloquant, 0 alerte ; `sources.py` : 0 bloquant, 20 alertes `fait-sans-renvoi` (prix inventés, dates de relevé, comme en version 1) ; `tableau_faits.py` : 20 renvois, 1 terme hors glossaire (`pathspec`, ligne proposée), 0 sortie sans date.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx` (état après l'harmonisation de l'intégrateur). Rapport : `../relecture-eleve-chapitre-8.md`.

- [gênant 1] Exemple 3 : la consigne « remplace `d590f11` par le hash de ton premier commit (ton `git log --oneline`) » passe **avant** le bloc, avec le message obtenu sinon : `fatal: unable to resolve revision` (relevé `audits/releves/v3-hash-inconnu.txt`, Git 2.54.0, avec un hash inexistant). La phrase d'après la sortie est retirée.
- [mineur 9] Phrase « Git sait en effet passer d'un commit à l'état du dossier racine… » supprimée. Son renvoi `[^doc-gitglossary]` reste utilisé ailleurs (pathspec, erreur 2) ; le fait f18 n'est plus cité dans la leçon (gardé dans `sources.yaml`).
- [mineur 10] « Ce message s'affiche en français si ton Ubuntu est réglé en français. »
- Longueur : 1 948 mots de prose (calcul de l'outil). Contrôles : `contenu.py` 0 bloquant, 0 alerte ; `sources.py` 0 bloquant, 21 alertes `fait-sans-renvoi` (prix inventés, dates de relevé) ; `tableau_faits.py` 19 renvois, 0 terme hors glossaire, 0 sortie sans date.
- Ligne de f18 retirée de la table des affirmations.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| pathspec (le) | A | motif de chemin | Motif qui limite les chemins traités par une commande Git (`git add`, `git grep`, `git diff`), souvent placé après `--` : un dossier (`pages/`) ou un motif avec jokers (`'*.md'`), dont le `*` traverse les dossiers | « pass-spèk » | 0.2 |

## Harmonisation des sources par l'intégrateur — 2026-12-26

- À l'assemblage, `doc-gitglossary` avait une autre définition dans une autre leçon du chapitre (page générale ici, page versionnée là). Règle commune 17 : la source pointe maintenant vers la page `/2.53.0`, avec la même note de bas de page que dans la leçon `bisect`. Chaque citation a été retrouvée mot pour mot dans la page versionnée (cache `fabrication/pages/`). Version d'avant : `brouillons/v2-avant-harmonisation.mdx`.

## Harmonisation des notes par l'intégrateur — 2026-12-26

- La note `[^doc-git-config]` reprend mot pour mot celle de la leçon `git-log-avance` (même page versionnée), pour qu'une seule définition existe dans le chapitre assemblé.

- Règle 17, suite : `doc-git-grep` pointe maintenant vers la page versionnée `git-scm.com/docs/git-grep/2.45.0` (cache `c97743f85d8b4ce0`, lue le 2026-12-26 ; la page indique « 2.45.1 → 2.54.1 » sans changement, donc valable pour Git 2.53 et 2.54). Les 17 citations de cette source y ont été retrouvées mot pour mot. Même note dans `cadre.mdx`.
