# Journal de fabrication — `0.2/git-log-avance`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « git log --author --since --grep -S pickaxe documentation », « Pro Git visualiser l'historique des validations limiter la longueur de l'historique », « git show commit:path file at revision documentation gitrevisions », « git log --follow rename single file documentation », « Pro Git Utilitaires Git Recherche git log -S recherche dans le journal ».
- Pages ouvertes avec `lire_page.py`. Six étaient déjà dans le cache de `fabrication/pages/`, lues par d'autres leçons ; je ne les ai pas relues (`--rafraichir`) pour ne pas changer leur date `lue_le`, dont dépendent d'autres `sources.yaml`. `date_consultation` = date `lue_le` du cache :
  - `git-scm.com/docs/git-log` (2026-12-23) : filtres, combinaison, `-S`, `-G`, `--follow`, codes de `--format`, `tformat:` ;
  - Pro Git fr « Visualiser l'historique des validations » (2026-12-23) : `-p`, `--stat`, `--pretty=format`, dates, `--author`, `--grep`, `-S`, `-- chemin`, auteur et validateur, pager ;
  - Pro Git fr « Recherche » (2026-12-26) : recherche par message ou par contenu des diffs, `-G` ;
  - `git-scm.com/docs/git-show` (2026-12-23) : contenu brut d'un blob, exemple `next~10:Documentation/README` ;
  - `git-scm.com/docs/gitrevisions` (2026-12-25) : syntaxe `<rev>:<path>` ;
  - `git-scm.com/docs/git-commit` (2026-12-23) : `--author` ;
  - `git-scm.com/docs/git-config` (2026-12-23) : `core.pager`, « usually less ».
- Page lue par moi le 2026-12-26 : Pro Git en anglais « Git Tools - Searching » (surnom « pickaxe » de `-S`, absent de la traduction française).

### Écarté
- `git-scm.com/docs/git-log/fr` : traduction de la page anglaise ; je cite l'original.
- Atlassian « Advanced Git log », Baeldung, git-tower, gun.io, dev.to, makandracards, sentry.io : la documentation officielle et Pro Git suffisent ; ce sont des pages secondaires.
- Fils de la liste de diffusion de Git (lore.kernel.org) sur les limites de `--follow` : précis mais hors du niveau visé.
- `git log -L` (Pro Git « Recherche ») : hors périmètre de la ligne 8.4.

### Doutes
- La page `git-log` affiche « last updated in 2.98.0 » (2026-12-21) : numérotation étonnante (déjà notée par la leçon `stash`), sans effet sur les options de base citées.

## Extraction — 2026-12-26

### Décisions
- 38 faits (f1 à f39, f36 retiré : nuance `./` des chemins de `gitrevisions`, inutile car tous les fichiers sont à la racine). `sources.py` : 0 bloquant.
- Codes de format : les citations de la doc anglaise sont trop courtes (« author name ») ; je cite le tableau de Pro Git fr pour `%h`, `%an`, `%ar`, `%s` (f27 à f30), et la doc pour `%as` (f31), absent de Pro Git.

### Contradiction entre deux sources
- f10 (Pro Git fr, note) : avec `--author` et `--grep` à la fois, « au moins un des critères » suffirait. La doc officielle (f2) dit qu'ajouter des options limite en général davantage la sortie. Relevé du 26 décembre 2026 (Git 2.54.0, `audits/releves/essais.txt`, partie AND/OR) : `git log --oneline --author="Koffi" --grep="prix"` ne donne que `d24c0fa Hausse du prix de la pommade` ; les deux conditions sont exigées. Deux `--author` (ou deux `--grep`) donnent bien l'union (même relevé), conforme à f3 et f4. La leçon suit la doc et le relevé, et signale la note de Pro Git en une phrase.

### Écarté
- `--all-match`, `--invert-grep`, `--committer`, `--no-merges`, `--pickaxe-regex`, `--since-as-filter` : utiles, mais la leçon est déjà à 1 900 mots.

### Doutes
- Quelle date (auteur ou committer) `--since`/`--until` comparent-ils ? La doc lue ne le dit pas. Sans effet ici : dans le dépôt relevé, les deux dates sont égales, et chez Awa aussi (commits du jour). La leçon n'en parle pas.

## Plan — 2026-12-26

### Décisions
- Une seule notion : trouver des commits dans l'historique et relire un fichier passé. Le périmètre 8.4 regroupe beaucoup d'options ; je les ordonne par question (fiche du commit, contenu changé, fichier), puis affichage, puis `git show commit:fichier`.
- Problème : une cliente de Sokodé a payé le savon 800 FCFA, le site affiche 900 FCFA. Il appelle `-S`, `git show commit:fichier` et les dates. Règle 16 : une phrase dit qu'on explique un prix, pas un coupable.
- Dépôt d'essai (règle 3) : `kara-git-log-avance`, 7 commits, deux auteurs, un renommage (`mv` puis `git add .`, commandes connues ; `git mv` n'est pas enseigné). Pour avoir deux auteurs chez Awa sans régler d'identité, chaque commit porte `--author="$K"` ou `--author="$A"` (f37, variables shell déjà vues). Awa reste committer : terme **committer** introduit (f32), car Git affiche une ligne `Author:` sous chaque commit chez elle.
- Règle 14 : l'historique daté (1er au 20 décembre 2026) est présenté comme celui du dépôt de Koffi et Aïcha ; la leçon prévient que chez Awa les commits datent du jour. Les mini-exercices marchent sans dates fixées (`--since="1 hour ago"` ou `"1 day ago"`, vérifié sur un dépôt non daté).
- Analogie : le cahier de caisse de la coopérative (une page par jour), avec deux limites : renommage (`--follow`) et `-S` qui compare avant et après au lieu de lire la page.
- Erreurs : `-S "Savon"` qui rate la correction (f12, relevé) et `git show 94c0b44:catalogue.md` sur un commit d'avant le renommage (relevé).
- Termes nouveaux : `committer`, `pickaxe` (2, sous la limite de 3).

### Écarté
- « placeholder » pour les codes `%h` : le glossaire le définit au sens Python (`pass`), ce serait un mot à double sens (défaut 16). J'écris « code qui commence par `%` ».
- Bolder « filtre » : le glossaire le définit au sens des compréhensions Python (0.1). Je l'emploie comme mot courant, défini dans la leçon (« une question posée à chaque commit »), sans gras.
- `git log -L` et `git blame` : périmètre de 8.1 ; un renvoi vers `git grep` (8.5) en une phrase.

### Doutes
- `blame` (8.1) et `git-grep` (8.5) sont écrites en même temps : je renvoie à `git grep` par le titre de sa leçon (« Chercher dans tout un dépôt »), sans rien lui emprunter.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, **Git 2.54.0** (`git --version`), sous macOS, dans `<dossier-temporaire>/ch8-git-log-avance/` (hors du dépôt), chaque script lancé par `script -q /dev/null bash … < /dev/null` (règle 1), `\r` retirés, `HOME` de relevé avec `color.ui = never`, `core.pager = cat`, `init.defaultBranch = main`, `LC_ALL=en_US.UTF-8` (messages anglais, accents gardés).
- Identité locale du dépôt daté : `Koffi Mensah <koffi@example.com>` (committer) ; auteurs fixés par `--author` (Koffi Mensah, Aïcha Diallo). Dépôt témoin non daté, « comme chez Awa » : committer `Awa Test <awa@example.com>`, pour vérifier les sorties sans dates fixées (`depot-awa.txt`, `essais4.txt`) ; ce nom n'apparaît dans aucune sortie montrée.
- Règle 14 : dates fixées par `GIT_AUTHOR_DATE` et `GIT_COMMITTER_DATE` avant chaque commit, `TZ=Africa/Lome` (+0000) : 1er, 3, 8, 11, 15, 18 et 20 décembre 2026. Ces variables sont dans les scripts de relevé seulement (`audits/releves/scripts/depot.sh`), jamais dans la leçon.
- Bornes de date de l'exemple 1 (5 et 16 décembre) choisies un jour sans commit, pour que l'heure du relevé n'influe pas sur le résultat.
- Sous macOS, `sed -i` est remplacé dans le script de relevé par une fonction qui appelle `sed -i ''` ; la leçon montre la forme d'Ubuntu (leçon `sed`). `sed` n'affiche rien : les sorties montrées n'en dépendent pas.
- Chemins : la ligne `Initialized empty Git repository in …` n'est pas montrée ; dans `audits/releves/`, le chemin du dossier temporaire est remplacé par `/home/awa`, et par `<dossier-temporaire>` dans les scripts (règle 13).
- Transcriptions gardées (règle 2) : `audits/releves/depot.txt` (dépôt daté, `git log --oneline`), `essais.txt` (filtres, AND/OR, `-S`, `-G`, chemins, `--follow` à deux fichiers), `essais2.txt` (`--stat`, `-p`, `git show`), `essais3.txt` (toutes les sorties montrées, dans l'ordre de la leçon, et `%ar`), `depot-awa.txt` et `essais4.txt` (dépôt non daté : dates vides, `--since="1 hour ago"`, `"1 day ago"`, mini-exercices).
- Hash dans la prose sur 7 caractères (règle 15) ; l'empreinte complète n'apparaît que dans le bloc de sortie de `git log -p -1`.
- Schéma `assets/git-log-avance-schema.svg` : vertical, 6 éléments (parcours, filtres sur la fiche, filtres sur le contenu, règle « gardé s'il dit oui à chaque filtre », affichage, `git show commit:fichier` à part). Rendu vérifié avec `rsvg-convert -w 360` sur fond clair et sombre : texte de 14 px à 360 px. Cadre plein ou pointillé, et libellés écrits : la couleur ne porte aucun sens seule.
- Transparence (règle 11) : l'alerte « phrases longues » de `contenu.py` n'affiche que 5 phrases ; j'ai importé ses fonctions `phrases`, `nb_mots`, `sans_code` et `notions_du_texte` dans un petit script du dossier temporaire, pour lister toutes les phrases de plus de 20 mots et mesurer la longueur comme le contrôle. Conclusion : 5 phrases coupées en deux, aucune compressée ; aucune règle contournée.

### Écarté
- Montrer `git log -p -S "800 FCFA" -- catalogue.md` : avec un chemin, Git ne voit plus le renommage, et le commit `ecd5a8d` apparaît comme « new file » (relevé `essais2.txt`). Juste, mais trop subtil ici ; l'exemple 2 utilise `-S` sans chemin.
- Messages de Git en français : non relevés (règle 6 : le cadre du chapitre en parle).

### Doutes
- Version de Git d'Awa (Ubuntu 26.04 : Git 2.53) : les messages `fatal:` montrés peuvent changer légèrement d'une version à l'autre ; la règle 6 laisse ce rappel au cadre du chapitre. Aucun fait de la leçon ne dépend de la version, sauf le résultat AND de `--author` avec `--grep`, relevé avec 2.54 et dit comme tel.
- Alertes `fait-sans-renvoi` de `sources.py` (21) : toutes portent sur des prix du fil rouge (déclarés inventés) ou sur mes propres relevés (« relevé du 26 décembre 2026 »). Ce ne sont pas des faits externes : pas de renvoi possible ni utile.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'option `--author` de `git commit` fixe l'auteur du commit, au format `Nom <adresse>` » | f37 |
| « Toi, tu restes le committer… Pro Git en français l'appelle « validateur »… » | f32 |
| « Comme l'auteur n'est pas toi, Git affiche une ligne `Author:`… » | relevé `depot-awa.txt` (pas de renvoi) |
| « Git le reconnaît et l'annonce : `rename produits.md => catalogue.md (100%)` » | relevé `depot.txt` |
| « Sans option, `git log` part du dernier commit et remonte… » | f1 |
| « Chaque option ajoutée réduit donc en général la liste : avec `--since` et `--grep`… » | f2 |
| « Les secondes portent sur ce que le commit a changé : un texte, un fichier » | f11 |
| « `--author="Aïcha"` garde les commits dont la ligne d'auteur correspond à ce motif, une regex » | f3 (et f9) |
| « Cette ligne contient le nom et l'adresse. Un morceau suffit : `--author=aicha`… » | f3 (« header lines ») ; relevé `essais.txt` |
| « `--since` garde les commits plus récents…, `--until` les plus anciens » | f6, f7 |
| « une date précise… ou relative, comme `"1 hour ago"` » | f8 ; `"1 hour ago"` vérifié (`depot-awa.txt`) |
| « `--grep="prix"` garde les commits dont le message correspond au motif… `-i`… » | f4, f5 ; « Prix ne trouve rien » : relevé `essais.txt` |
| « En général, deux options différentes s'additionnent… un commit doit passer les deux » | f2 ; relevé `essais.txt` |
| « Une note de Pro Git en français dit pourtant qu'un seul des deux critères suffit » | f10 (sans renvoi dans la phrase ; source déjà citée plus haut) |
| « deux `--author`, ou deux `--grep`, forment un seul filtre à deux motifs : un motif suffit » | f3, f4 |
| « `-S "800 FCFA"` garde les commits qui changent le nombre de fois où ce texte apparaît » | f12 |
| « Ce sont donc les commits qui ajoutent ce texte, ou qui le retirent » | f13 |
| « Les développeurs surnomment cette option la pickaxe » | f16 (« la pioche » : traduction ; « elle creuse » : image) |
| « `-G "Savon"` pose une autre question : une ligne ajoutée ou retirée… » | f14 |
| « Comme `--grep`, `-G` accepte une regex, pour une recherche plus précise » | f15 |
| « `git log -- catalogue.md` ne garde que les commits qui ont modifié ce fichier » | f17 |
| « Les deux tirets `--` séparent les chemins des options. Ils deviennent nécessaires quand Git risque de confondre » | f18, f19 (renvoi doc-git-log, f19) |
| « sans eux, Git refuse un fichier qui n'existe plus » + bloc `fatal: ambiguous argument` | relevé `essais.txt` |
| « `--follow` continue la liste au-delà des renommages, pour un seul fichier à la fois » | f20 |
| « Avec deux fichiers, Git répond `fatal: --follow requires exactly one pathspec` » | relevé `essais.txt` |
| « `--stat` ajoute sous chaque commit la liste des fichiers modifiés… » | f22 |
| « `-p` va plus loin : il montre le diff de chaque commit » | f21 (même renvoi pro-git-historique, en tête de paragraphe) |
| « Par défaut, Git envoie sa sortie dans un outil qui l'affiche page par page, en général `less` » | f23, f38 |
| « Avec `--format`, tu décris toi-même chaque ligne » | f24 |
| Tableau des codes `%h`, `%as`, `%ar`, `%an`, `%s` | f27, f31, f29, f28, f30 ; exemple `6 days ago` : relevé `essais3.txt` |
| « Un format écrit en entier… ne change pas avec les mises à jour de Git » | f25 |
| « `--pretty=format:"…"`… la dernière ligne ne finit pas par un retour à la ligne » | f26, f39 |
| « Ce `:` suivi d'un chemin désigne le fichier tel qu'il est rangé dans ce commit » | f35 |
| « Pour un fichier, `git show` affiche alors son contenu brut » | f33 (et f34) |
| « Après elle, `git status -s` n'affiche rien » | relevé `essais3.txt` |
| « `>` écrase le fichier visé » | leçon `redirections` (déjà enseigné) |
| « `git show 7a7b783 catalogue.md`, avec une espace, affiche le commit et son diff, limité à ce fichier » | relevé `essais2.txt` |
| Exemple 2, « Git y a reconnu un renommage… sans être ajouté ni retiré » | déduction de f12 et du relevé `essais.txt` (dite « constaté ») |
| Erreur 1, « `-S` compte les apparitions de « Savon » avant et après chaque commit » | f12 |
| Erreur 1, « Prends `-G`, qui regarde les lignes ajoutées ou retirées » | f14 |
| Erreur 2, message `fatal: path 'catalogue.md' exists on disk, but not in '94c0b44'` | relevé `essais2.txt` / `essais3.txt` |
| Mini-exercice 2, « Un commit placé entre les deux… donnerait le même fichier » | déduction (contact.md ne change qu'aux commits 3163e8a et 5710bae, relevé `essais.txt`, partie PATH ; vérifié dans `essais5.txt`) |
| Toutes les sorties `text` | relevés du 26 décembre 2026 (Git 2.54.0) |
| « Les prix de cette leçon sont inventés pour l'exemple » | règle de la formation (guide § 4) |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 3 importants, 6 mineurs). Toutes les corrections sont appliquées ; aucune n'est refusée.

### Importants
1. **Note de Pro Git fr sur `--author` et `--grep`** : c'est une erreur de traduction. L'original anglais de la même page dit « which will limit the commit output to commits that match any of the --author patterns and any of the --grep patterns » (`fabrication/pages/7db8ebb825059ea5.txt`, l. 735, Pro Git en « Viewing the Commit History », lue le 26 décembre 2026 par l'expert). La phrase sur Pro Git est supprimée de la leçon. Le paragraphe devient : « En général, deux options différentes se combinent : un commit doit passer les deux. Avec `--author="Koffi" --grep="prix"`, un commit doit être de Koffi et parler de prix[^doc-git-log]. » (« s'additionnent », ambigu, remplacé). La phrase sur deux `--author` ou deux `--grep` passe dans un paragraphe à part, avec son propre renvoi. f10 garde la citation française, avec une affirmation qui note l'erreur de traduction ; il n'est plus utilisé dans la leçon.
2. **Regex de base** : ajout de « Attention : sans l'option `-E`, des symboles du module 0.1 comme `|` ou `+` y comptent comme de simples caractères[^doc-git-log]. » Nouveau fait f40 (« Consider the limiting patterns to be basic regular expressions; this is the default. », git-log 2.53.0). Mon relevé du 26 décembre 2026 (`audits/releves/essais6.txt`) le confirme : `--author="Koffi|Aïcha"` et `--author="Ko+ffi"` ne donnent rien ; avec `-E`, ils donnent 7 et 4 commits. J'ai retiré « comme au module 0.1 », qui faisait croire à la syntaxe de Python.
3. **Règle commune 17** : les 5 sources de la doc officielle pointent maintenant vers les pages versionnées mises en cache par l'expert, avec `date_consultation` = `lue_le` (2026-12-26) : `git-log/2.53.0`, `git-show/2.53.0`, `git-commit/2.53.0`, `git-config/2.53.0`, `gitrevisions/2.42.0` (valable de 2.42.1 à 2.55.1 selon la page). Le titre de chaque source et chaque définition de renvoi indiquent la version. `sources.py` retrouve toutes les citations dans ces textes (0 bloquant) : elles sont identiques mot pour mot.
   - **Écarts entre la doc 2.53.0 (celle d'Awa) et la dernière (2.98)**, aucun cité par la leçon. **Le QCM doit les éviter** :
     - (a) `--follow` devient `--follow[=merges]` en 2.98, avec la phrase « This does not work well on non-linear history, unless merges is given ». En 2.53, l'option s'appelle `--follow` tout court, et cette phrase n'existe pas.
     - (b) `--since` : « As a special case, today means the last midnight » n'existe qu'en 2.98.
     - (c) `-n` / `--max-count` : texte reformulé en 2.98 (« the first <number> commits that would be shown »), et `--max-count-oldest` n'existe qu'en 2.98.

### Mineurs
1. Ajout de « Tape tout le bloc dans le même terminal : une variable disparaît quand tu le fermes. » Si `$K` est vide, `git commit --author=""` réussit avec l'identité d'Awa (constaté par l'expert). En échange, j'ai coupé la dernière phrase de la solution du mini-exercice 2.
2. Renvoi `[^pro-git-historique]` ajouté à « … un texte, un fichier » (f17 pour le fichier, f11 pour le texte).
3. « Git affiche une ligne `Author:` après chaque commit » devient « chaque `git commit` répond avec une ligne `Author:` ».
4. Le paragraphe « Les sorties de cette leçon viennent du dépôt de Koffi et Aïcha… » est placé avant la sortie de `git log --oneline`.
5. « deux-points et un nom de fichier » devient « deux-points et le chemin du fichier depuis la racine du dépôt » (gitrevisions 2.42.0, renvoi déjà sur la phrase suivante).
6. `pickaxe` : Vocabulaire et « Glossaire proposé » élargis (« la doc de Git emploie aussi le mot pour `-G` »). Nouveau fait f41 : sous `-G`, la doc 2.53.0 renvoie à « the pickaxe entry in gitdiffcore[7] ». Le fait n'a pas de renvoi dans l'encadré Vocabulaire, qui n'en porte aucun.

### Notes pour la suite
- `--since` et `--until` comparent la **date du committer**. L'expert l'a constaté le 26 décembre 2026 avec Git 2.54.0 : un commit daté du 1er décembre pour l'auteur et du 20 pour le committer est exclu par `--until="2026-12-05"` et gardé par `--since="2026-12-10"`. La doc (2.53.0 et 2.98) ne le dit pas. Rien n'est ajouté dans la leçon : les deux dates y sont égales, dans le dépôt relevé comme chez Awa. Le QCM ne doit pas mélanger `%as` (date d'auteur) et `--since` après un `rebase` ou un `cherry-pick`.
- Longueur après corrections : 1 966 mots de prose (mesure de `contenu.py`).
- Contrôles : `contenu.py` 0 bloquant, 0 alerte ; `sources.py` 0 bloquant, 20 alertes `fait-sans-renvoi` (prix du fil rouge, relevés datés) ; `tableau_faits.py` : 31 renvois, 2 termes hors glossaire (`committer`, `pickaxe`, proposés), 0 sortie sans date.

### Table des affirmations (lignes modifiées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tape tout le bloc dans le même terminal : une variable disparaît quand tu le fermes » | leçon `variables-shell` / `alias-config` (déjà enseigné) ; constat de l'expert |
| « une regex. Attention : sans l'option `-E`, des symboles… comptent comme de simples caractères » | f40 ; relevé `essais6.txt` |
| « En général, deux options différentes se combinent… un commit doit être de Koffi et parler de prix » | f2 ; relevé `essais.txt` (AND/OR) |
| « deux `--author`, ou deux `--grep`, forment un seul filtre à deux motifs » | f3, f4 |
| « le chemin du fichier depuis la racine du dépôt » | f35 (gitrevisions 2.42.0 : chemin dans l'arbre du commit) |
| Vocabulaire, `pickaxe` « … aussi pour `-G` » | f41 |

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-8.md` (Awa : 0 bloquant ; pour cette leçon, gênant 1, mineurs 7 et 8). Rien n'est refusé.

- **Gênant 1 (hash du cours dans les commandes à taper)**. Une consigne est ajoutée avant chaque commande qui contient un hash. Elle dit quel commit chercher dans `git log --oneline` :
  - section `git show commit:fichier` : ton hash du commit « Renommage de produits.md en catalogue.md » ;
  - exemple 2 : ton hash du commit « Renommage » ;
  - erreur 2 : ton hash du commit « Ajout de la pommade au catalogue » ;
  - le mini-exercice 2 avait déjà « Remplace `8e050e1` par ton hash ».
- **Ligne 1145 (`git show … > catalogue-avant.md` qui crée un fichier vide)**. Les trois phrases sur la redirection sont retirées. Ce détail ne fait pas partie du périmètre, il causait le piège, et la coupe compense les ajouts.
- **Mineur 7 (`-E`)**. La phrase est réécrite en un court paragraphe avec un exemple qui marche : `git log --oneline -E --author="Koffi|Aïcha"` affiche les commits des deux ; sans `-E`, la liste est vide. Preuve : relevé `audits/releves/essais6.txt` du 26 décembre 2026. Les faits restent f40 et `[^doc-git-log]`.
- **Mineur 8 (*pathspec*)**. Ajout de « c'est-à-dire un seul chemin de fichier » après le message `--follow requires exactly one pathspec`.
- **Coupes pour rester sous 2 000 mots** : la redirection (voir plus haut) et « Un script peut donc lire sa sortie sans surprise. »
- Longueur : 1 991 mots de prose (mesure de `contenu.py`).
- Contrôles :
  - `contenu.py` : 0 bloquant, 0 alerte ;
  - `sources.py` : 0 bloquant, 21 alertes `fait-sans-renvoi` (prix du fil rouge, relevés datés) ;
  - `tableau_faits.py` : 31 renvois, 0 terme hors glossaire, 0 sortie sans date.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| committer (le) | A | validateur (Pro Git en français) | Personne qui a enregistré un commit dans Git ; elle peut différer de l'auteur, qui a fait le travail (`git commit --author`) | « ko-mi-teur » | 0.2 |
| pickaxe (la) | A | la pioche, l'option `-S` | Surnom de l'option `-S` de `git log`, qui trouve les commits qui ajoutent ou retirent un texte donné ; la doc de Git emploie aussi le mot pour `-G` | « pik-aks » | 0.2 |
