# Journal de fabrication — `0.2/upstream`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées : « GitHub docs syncing a fork upstream Sync fork button » (anglais), « Pro Git français GitHub contribution à un projet rester à jour avec le dépôt amont upstream » (français).
- Pages lues avec `lire_page.py` le 2026-12-26 (règle commune 18 : docs de GitHub en anglais, licence CC BY 4.0 vérifiée dans le README du dépôt `github/docs`, déjà dans le cache) :
  - `docs.github.com/en/pull-requests/how-tos/work-with-forks/syncing-a-fork` (bouton Sync fork, ligne de commande, push nécessaire) ;
  - `…/configuring-a-remote-repository-for-a-fork` (`git remote add upstream`, `git remote -v`) ;
  - `…/fork-a-repo` (bonne pratique : synchroniser régulièrement ; `git remote -v` après l'ajout) ;
  - `docs.github.com/en/pull-requests/reference/forks` (un fork part d'une copie du dépôt upstream, reste relié) ;
  - `docs.github.com/en/get-started/learning-about-github/github-glossary` (« upstream », « upstream branch ») ;
  - Pro Git fr « GitHub - Contribution à un projet » (fork jamais mis à jour automatiquement, `remote add upstream`, nom libre `progit`, jamais de commit sur la branche principale du fork, mise à jour d'une branche de PR) ;
  - pages versionnées 2.53.0 (règle commune 17) : `git-remote`, `git-fetch`, `git-merge`, `gitglossary`. Les quatre pages affichent « Version 2.53.0 » ; leurs tables disent « no changes » jusqu'aux versions suivantes, donc rien ne diffère pour Git 2.54 sur les faits cités.
- Les anciennes URL `…/collaborating-with-pull-requests/working-with-forks/…` redirigent vers `…/how-tos/work-with-forks/…` et `…/reference/forks` : j'ai relu et je cite les URL d'arrivée.

### Écarté
- Pages françaises `docs.github.com/fr/…` : interdites comme source (traduction automatique, règle commune 18).
- Atlassian (« Upstreams et forks Git »), documentation Godot : tutoriels secondaires, la doc de GitHub et Pro Git suffisent.
- `gh repo sync` (GitHub CLI, dans la page Syncing a fork) : `gh` hors formation à ce stade et interdit pour les relevés (règle 19).
- La configuration de Pro Git `git branch --set-upstream-to=progit/master master` + `remote.pushDefault` : elle rend `git pull`/`git push` implicites, mais Pro Git lui-même prévient qu'elle laisse passer un commit sur master sans avertir. Trop subtil pour Awa ; la leçon garde les trois gestes explicites.

### Doutes
- Le message « This branch is 5 commits behind progit:master » vient de Pro Git (livre de 2014, mis à jour depuis) : la leçon dit que le texte exact a pu changer.

## Extraction — 2026-12-26

### Décisions
- 32 faits, chacun avec sa citation exacte ; `sources.py` : 0 bloquant avant rédaction.
- f31 (`git remote set-head` : branche par défaut d'un remote, cible de `refs/remotes/<nom>/HEAD`) ajouté après le relevé, pour expliquer `upstream/HEAD` qui apparaît dans `git log`.
- f32 (glossaire de GitHub, fork synchronisé) gardé pour la trace, non cité.

### Écarté
- `git remote rename`, `set-url`, `remove` : hors périmètre 9.7.

### Doutes
- Le glossaire de GitHub ajoute « Also called origin » à « upstream » : c'est contraire à l'usage de la doc « Configuring a remote… » (origin = le fork). Je n'ai pas repris cette phrase ; la leçon suit les pages pratiques de GitHub (origin = fork, upstream = dépôt d'origine).

## Plan — 2026-12-26

### Décisions
- Ordre : problème (le fork d'Aïcha n'a ni les horaires ni le savon), trois dépôts, analogie, second remote et double sens d'« upstream », trois gestes, schéma, exemple 1 (ajouter le remote, fetch, comparer), exemple 2 (avancer `main`, pousser, créer `page-contact`), Sync fork, « aucun commit sur main », deux erreurs, deux mini-exercices.
- **`--ff-only` dans la mise à jour.** La doc de GitHub fait taper `git merge upstream/main` ; je fais taper `git merge --ff-only upstream/main` (f20) : il garantit que `main` reste une copie exacte de celui de Koffi, et il rend visible la faute « commit sur main » (erreur 2) au lieu de créer un merge commit en silence. C'est aussi ce qu'entraîne l'exercice 0.2-ex38 (`consignes-exercices.md`). La leçon dit que le fast-forward se fait même sans l'option quand `main` n'a rien à lui (f18).
- Double sens de « upstream » (défaut 16 de `redaction.md`) : remote `upstream` (nom de dépôt, f29, f1) contre branche amont (*upstream branch*, f30, leçon 9.4). « branche amont » n'est pas mis en gras : c'est le terme de 9.4.
- Analogie : le tableau des prix de la coopérative et la copie affichée sur le stand d'Aïcha ; trois gestes = relire, noter dans le cahier, afficher. Limite : Git ajoute des commits, il ne recopie pas ; une copie annotée n'est plus fidèle (lien avec `--ff-only`).
- Rien d'exécutable par Awa telle quelle (comptes fictifs, règle 22) : elle suit Aïcha en lisant ; la leçon annonce l'exercice de fin de chapitre (0.2-ex38, dépôts nus locaux). Les mini-exercices se font sur papier.
- Seul terme nouveau en gras : **upstream** (A). `remote`, `fetch`, `origin`, branche de suivi viennent de 9.3 et 9.4 : rappelés en une phrase, jamais redéfinis ni mis en gras.

### Écarté
- Mettre à jour une branche de PR en détail (fusion de `main` dans la branche, conflits) : une phrase avec renvoi au chapitre 7 (périmètre : « conflits (chapitre 7) »).
- `git pull upstream main` : une seule commande au lieu de deux, mais elle mélange fetch et fusion ; la leçon garde les trois gestes séparés pour qu'Awa voie ce qui bouge.
- Re-montrer le fork et la PR : périmètre de 9.5.

### Doutes
- La leçon cite les titres des leçons 9.3 (« Envoyer et récupérer ton travail : push et pull »), 9.2 (« Se connecter à GitHub avec une clé SSH »), 9.4 (« Les branches distantes ») et 9.5 (« Fork et pull request ») d'après `traces/contexte.md` ; elles sont écrites en même temps : l'intégrateur vérifiera que `git push -u` (9.4) et le refus de push (9.3) y sont bien.

## Rédaction — 2026-12-26

### Décisions
- **Relevés** le 26 décembre 2026, vers 13 h (heure de Lomé), avec **Git 2.54.0** (`git --version`) sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`), `LANG=C LC_ALL=C TZ=Africa/Lome`, couleurs coupées et pager `cat` dans un fichier de configuration propre au relevé (`GIT_CONFIG_GLOBAL`, avec `init.defaultBranch = main`), `HOME` du relevé (remplacé par `/home/awa` dans les fichiers gardés), `GIT_EDITOR=true`. Identités en local dans chaque dépôt (sans `--global`) : Koffi Mensah <koffi@example.com>, Aïcha Diallo <aicha@example.com>.
- **« GitHub » local (règle 20).** Deux dépôts nus dans le dossier temporaire : `github/koffi-kara-exemple/site-karite.git` (créé par `git init --bare`) et `github/aicha-kara-exemple/site-karite.git` (le fork, créé par `git clone --bare` du premier). Pour que Git affiche lui-même les adresses GitHub, les remotes ont les vraies URL (`git@github.com:…`) et `GIT_SSH_COMMAND` pointe vers un faux `ssh` (`scripts/faux-ssh.sh`, `GIT_SSH_VARIANT=simple`) qui lance la commande demandée (`git-upload-pack`, `git-receive-pack`) dans le dossier des dépôts nus. **Aucune connexion réseau, aucune connexion à github.com** (règle 19). Les lignes `From github.com:koffi-kara-exemple/site-karite` et `To github.com:aicha-kara-exemple/site-karite.git` sont donc écrites par Git, sans retouche. Le bouton Sync fork a été joué par `git -C <fork.git> fetch <koffi.git> main:main` (fast-forward du fork), seulement pour préparer la sortie de `git pull` ; il n'est pas montré comme une commande.
- Un seul lancement, dans l'ordre de la leçon (`prep`, `ex1`, `ex2`, `sync`, `err1`, `err2`, `mini2`) : tous les hash viennent de lui. Transcription dans `audits/releves/releve-complet.txt`, scripts dans `audits/releves/scripts/` (chemin du dossier temporaire remplacé par `<dossier-temporaire>`). Nettoyage (`nettoie.py`) : `\r` retirés, lignes de progression intermédiaires (`Counting objects:  12% (1/8)`…) retirées pour ne garder que la ligne finale que le terminal laisse affichée, espaces de fin retirés. Chaque ligne des blocs `text` de la leçon a été retrouvée dans la transcription (petit script de comparaison).
- Les lignes `remote:` montrées sont celles de Git (côté serveur) ; la leçon dit que les nombres changeront et que GitHub peut ajouter d'autres lignes `remote:` (règle 20).
- Constats du relevé dits comme tels dans la leçon : `upstream/HEAD` créé par `git fetch upstream` ; `git status` dit « up to date with 'origin/main' » même après `git fetch upstream` ; `git merge --ff-only` sort avec le code 128 ; `git remote add` d'un remote existant : `error: remote upstream already exists.` et code 3 (conforme à f12).
- Erreur 2 : le cas « commit déjà poussé » (pas de reset, `git merge upstream/main` sans `--ff-only`, éditeur) n'a pas été relevé ; il s'appuie sur la leçon `fusionner` (merge commit, éditeur) et sur 9.3 (push refusé quand le dépôt distant a des commits absents en local). Pas de `--force` (règle 24).
- Règle 12 : avant `git reset --hard upstream/main`, la leçon fait lancer `git status`, dit qu'il doit afficher `nothing to commit, working tree clean`, et dit ce que le reset retire (le commit des tarifs sort de `main`, gardé par `page-tarifs`).
- Note de l'intégrateur (9.3, `git pull` sur historiques divergents) : la leçon ne rencontre pas ce cas. Le seul `git pull` montré suit Sync fork, sur un `main` sans commit à lui (fast-forward relevé). Rien à reprendre.
- Libellés **Sync fork** et **Update branch** en gras, comme le demande la règle commune 21. `tableau_faits.py` les liste comme « termes hors glossaire » : ce sont des libellés d'interface, pas des termes à ajouter.
- Schéma `assets/upstream-schema.svg` : 8 éléments (trois dépôts, gestes 1 et 3 en flèches pleines, geste 2 dans le clone, Sync fork et `git pull` en pointillés, légende). Texte à 28 px dans un `viewBox` de 720 de large (14 px à 360 px), rendu vérifié avec `rsvg-convert -w 360`. Le sens ne repose pas sur la couleur seule : pointillés et légende écrite.
- Transparence (règle 11 de `commun.md`) : j'ai ouvert `outils/contenu.py` pour reproduire son compte des mots de la notion (il ne l'affiche pas quand tout passe) : 1 916 mots. Conclusion : dans la cible, proche du haut ; ne rien ajouter sans retirer ailleurs.
- `sources.py` : 11 alertes `fait-sans-renvoi`, toutes sur la date de mes relevés (« sortie relevée le 26 décembre 2026 », « constaté le … ») ou sur le commit fictif « Tarifs 2027 ». Pas de source externe possible.

### Écarté
- Montrer les deux `git remote -v` dans deux blocs séparés : un seul bloc de sortie, la prose dit où finit le premier.
- Montrer la sortie complète de `git pull` après Sync fork : extrait sans les lignes `remote:`, annoncé comme tel.

### Doutes
- Version 2.53 d'Awa : les lignes `hint:` de `--ff-only` peuvent manquer ou changer (le cadre du chapitre le dira, règle 6). `upstream/HEAD` créé au fetch : constaté avec 2.54 seulement.
- « L'exercice de fin de chapitre te fera tout pratiquer » : promesse fondée sur `consignes-exercices.md` (0.2-ex38) ; à retirer si l'exercice change.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un fork commence comme une copie d'un autre dépôt. Il a ses propres réglages, mais il reste relié… » | f1 |
| « Après le fork, ta copie vit sa vie… GitHub ne la met jamais à jour tout seul » | f2, f3 |
| « GitHub te prévient par un message. Pro Git en donne cet exemple… » | f4 ; « Le texte exact a pu changer » : prudence de l'auteur |
| « la doc de GitHub conseille de le synchroniser régulièrement » | f5 |
| « Quand Aïcha a cloné son fork, Git a créé le remote `origin` » | leçon 9.3 (déjà enseigné dans le chapitre) ; relevé (`git remote -v`) |
| « sans nom de remote, `git fetch` va vers `origin`, sauf si… » | f14 |
| « Son `git fetch` ne parle donc qu'à son fork » | déduction de f14 + relevé (erreur 1 : `git fetch` n'affiche rien) |
| « La doc de GitHub fait ajouter un remote nommé `upstream`… » | f6 |
| « `git fetch upstream` crée et met à jour les branches de suivi… » | f10 |
| « Pour récupérer à un endroit et pousser à un autre, prends deux remotes séparés » | f11 |
| « le dépôt upstream est le dépôt d'origine : c'est de là que viennent les changements » | f29 (et f1) |
| « Pro Git en français parle du « dépôt en amont » » | citation de f27 (« au dépôt en amont ») |
| « Pro Git prend `upstream` dans un exemple, et `progit` dans un autre » | f8, f9 (même renvoi que la phrase précédente) |
| « La branche amont d'une branche… est la branche qu'elle fusionne par défaut » | f30 |
| « C'est le suivi que tu règles avec `git push -u` » | leçon 9.4 (périmètre) |
| « `git fetch upstream` télécharge les commits de Koffi et les range dans `upstream/main` » | f15 |
| « Si ton `main` n'a aucun commit à lui, Git fait un fast-forward » | f18 ; « sans merge commit » : leçon `fusionner` |
| « Avec elle, Git fait le fast-forward quand c'est possible ; sinon, il refuse et sort avec un code non nul » | f20 |
| « Pour mettre à jour ton fork sur GitHub, il faut pousser » | f21 |
| Exemple 1, « Le second montre aussi `upstream`, avec l'adresse du dépôt de Koffi » | f7 + relevé |
| Exemple 1, « `upstream/HEAD` désigne la branche par défaut du remote » | f31 ; « créée pendant le fetch » : relevé |
| Exemple 2, commentaires (Fast-forward, `34cddd1..79e1261`, trois noms sur un commit) | relevé |
| Sync fork, les trois étapes | f23, f24, f25 |
| « Il faut l'accès en écriture au fork » | f22 |
| « Si les changements créent des conflits, GitHub te propose d'ouvrir une pull request » | f26 |
| « Ce bouton met à jour ton fork sur GitHub, pas ton clone » | déduction de f23–f25 (le bouton est sur la page du fork) et f21 ; sortie `git pull` relevée |
| « ne fais jamais de commit directement sur la branche principale de ton fork… appartient au dépôt en amont » | f27 |
| « C'est aussi la condition du fast-forward » | f18, f20 (déduction) |
| « Pro Git cite deux façons : la rebaser, ou fusionner » | f28 |
| « Pour une branche déjà poussée, choisis la fusion, car on ne rebase pas des commits partagés » | leçon `rebase` (déjà enseigné) |
| Erreur 1, « Sans nom, `git fetch` est allé vers `origin` » | f14 + relevé |
| Erreur 1, « `git status` compare `main` à sa branche amont… Même après `git fetch upstream`… » | relevé du 26 décembre 2026 ; f30 pour « branche amont » |
| Erreur 2, « `--ff-only` refuse et sort avec le code 128, non nul » | f20 ; 128 : relevé |
| Erreur 2, « Rien n'a changé dans le dépôt » | f20 (« refuse to merge ») + relevé (`git status` : ahead 1, propre) |
| Erreur 2, « `--hard` effacerait ces modifications » | leçon `reset` (déjà enseigné) |
| Erreur 2, « ton prochain push serait refusé » | leçon 9.3 (push refusé si le distant a des commits absents en local), déduction |
| Erreur 2, « Git crée un merge commit… il ouvre ton éditeur » | leçon `fusionner` ; non relevé ici |
| Mini-exercice 2, « `error: remote upstream already exists.`, avec le code de sortie 3 » | f12 + relevé |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/releve-complet.txt` |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| upstream (le) | A | dépôt en amont (Pro Git en français), dépôt d'origine | Dépôt d'origine d'un fork, d'où viennent les changements ; par habitude, nom du remote qui pointe vers lui (`git remote add upstream`). À ne pas confondre avec la branche amont (*upstream branch*) d'une branche | « eup-strim » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 2 majeurs, 14 mineurs). Décisions de l'intégrateur appliquées : `git pull --ff-only` après « Sync fork », promesse de l'exercice reformulée, « d'après la documentation de GitHub » pour ce que fait le bouton, règle 21 corrigée (libellés d'interface entre « » et sans gras, dans la leçon et le SVG), 2 000 mots au plus.

### Relevé refait
- Nouveau lancement complet le 26 décembre 2026 vers 13 h 40 (Git 2.54.0, même montage : dépôts nus locaux, faux `ssh`, aucune connexion réseau). Changements dans les scripts : `sync.sh` tape `git pull --ff-only` ; nouveau `err2b.sh` (commit déjà poussé sur le `main` du fork, puis la mise à jour suivante), lancé en dernier. Tous les hash de la leçon ont été remplacés par ceux du nouveau lancement (`79e1261`→`47d25f7`, `c53199d`→`d9f989b`, `34cddd1`→`0f91ba3`, `306517b`→`57023f0`, `74a4e8b`→`c104e88`, `a631570`→`7b65ef7`, `a2ba00c`→`929b47e`), ainsi que deux lignes d'octets (`683 bytes`, `703 bytes`). Chaque ligne des blocs `text` a été retrouvée dans la nouvelle transcription (script de comparaison). Transcription et scripts recopiés dans `audits/releves/`.
- Ce que montre `err2b` (Git 2.54.0) : après le push du commit sur `main`, `git status` dit `Your branch is up to date with 'origin/main'` ; `--ff-only` refuse (128) ; `git merge upstream/main` crée `Merge remote-tracking branch 'upstream/main'` et le push passe ; à la mise à jour suivante, `--ff-only` refuse de nouveau. Cela confirme le rejeu du relecteur.

### Changements
- [majeur 1] « Les deux chemins mènent au même résultat » → « Quand le `main` de ton fork n'a aucun commit à lui, les deux chemins mènent au même résultat. » Conflits : « D'après la documentation de GitHub, s'il y a des conflits, GitHub te propose d'ouvrir une pull request. Des conflits ne peuvent venir que de commits propres au `main` de ton fork : vois alors l'erreur 2. » (la seconde phrase est une déduction : sans commit propre, la mise à jour est un fast-forward, f18). Le bouton *discard* n'est pas décrit (pas de page lue). Phrase « Choisis la ligne de commande… » supprimée.
- [majeur 2] Cas « déjà poussé » : signe `git status` (`up to date with 'origin/main'`, relevé), conflit possible (chapitre 7), après : `--ff-only` refusera à chaque mise à jour tant que Koffi n'a pas intégré le commit ; mises à jour avec `git merge upstream/main` ; proposer le commit à Koffi par une pull request depuis `main`. Pas de `--force` (règle 24). La parade `git switch -c page-x upstream/main` n'est pas donnée (pas de source lue).
- [mineur l.42] La leçon dit que la doc de GitHub fait taper `git merge upstream/main` sans option (nouveau fait f35), et ce que cette commande ferait sur un `main` qui a un commit à lui (merge commit sans prévenir, déduction de la leçon `fusionner`). La citation git-merge « pass --ff-only when you do not have any work on your own » n'a pas été ajoutée : je ne l'ai pas retrouvée dans ma copie de la page, et le renvoi était facultatif.
- [mineur l.86] Le constat sur `upstream/HEAD` est remplacé par un renvoi à git-config 2.53.0 (`remote.<name>.followRemoteHEAD`, valeur par défaut « create », nouvelle source `doc-git-config`, fait f33, page déjà dans le cache, lue le 26/12/2026), avec « comme `origin/HEAD` dans la leçon « Les branches distantes » ».
- [mineur l.164] « Pro Git le dit clairement » → « Pro Git conseille… Elle appartient en fait au dépôt en amont. Sinon, chaque branche partie de ce `main` emporte ton commit dans sa pull request. » (raison concrète : déduction).
- [mineur l.166] Commande donnée : « Après les trois gestes, tape `git switch page-contact` puis `git merge main`. »
- [mineur l.229] Suite de `page-tarifs` : la pousser et ouvrir une pull request (leçon « Fork et pull request »).
- [mineur l.141-149] « GitHub peut aussi mettre à jour une branche de ton fork, en général `main`. »
- [mineur l.149] `git pull --ff-only` (décision de l'intégrateur), relevé ; nouvelle source `doc-git-pull` (git-pull 2.53.0, f34 : « Only update to the new history if there is no divergent local history ») ; verdict « vois alors l'erreur 2 » si l'option refuse. Le réglage `pull.rebase false` de 9.3 est cité sans être redécrit.
- [mineur l.17] « Relié, car GitHub connaît le lien : c'est lui qui permet la pull request[^gh-glossary]. Mais le contenu de ta copie ne suit pas l'original. » (f32).
- [mineur l.19] « GitHub l'indique sur la page de ton fork. C'est un message comme « … » » ; la phrase méta « Le texte exact a pu changer » est fondue dans « un message comme ».
- [mineur l.7] « Un exercice de fin de chapitre te fera garder un fork à jour sur ton PC. Des dépôts locaux y joueront GitHub. » (sans numéro d'exercice, qui pourrait changer).
- [mineur l.62-86] « Chez toi, les hash et les nombres d'objets des lignes `remote:` seront différents ».
- [mineur, `hint:`] Rien à changer (règle 6, verdict du relecteur).
- Règle 21 corrigée : « Sync fork » et « Update branch » entre « » sans gras, dans la leçon, l'« À retenir » et le SVG (étiquette « Sync fork » et `git pull` sans gras ; légende sur deux lignes avec `git pull --ff-only` ; `viewBox` 720 × 720 ; rendu revu à 360 px). Texte alternatif mis à jour (`git pull --ff-only`).
- Coupes pour la longueur (proposées par le relecteur ou équivalentes) : redite « Les trois gestes suivent l'image du tableau » ; seconde moitié de la limite de l'analogie ; « Choisis la ligne de commande… » ; « Le texte exact a pu changer » ; « Pense à une rivière… » ; « `git remote add` n'a rien affiché… » ; intro de l'exemple 2 raccourcie ; fin de l'erreur 1 raccourcie. Six phrases de plus de 20 mots coupées en deux.

### Refusé
- [mineur, suggestion facultative] Bloc « pour essayer chez toi » avec deux dépôts nus : pas fait, faute de place (1 991 mots après corrections, plafond 2 000). Le relecteur le jugeait lui-même conditionné aux coupes ; l'exercice de fin de chapitre joue ce rôle.

### Contrôles après corrections
- `contenu.py --lecon 0.2 upstream --executer` : 0 bloquant, 0 alerte. Longueur recalculée comme `contenu.py` : 1 991 mots.
- `sources.py` : 0 bloquant, 11 alertes `fait-sans-renvoi` (dates des relevés, commit fictif « Tarifs 2027 »).
- `tableau_faits.py` : 26 renvois face à leurs citations ; 1 terme hors glossaire (`upstream`, ligne « Glossaire proposé ») ; 0 sortie sans date.

### Affirmations ajoutées

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Relié, car GitHub connaît le lien : c'est lui qui permet la pull request » | f32 |
| « La doc de GitHub fait taper `git merge upstream/main`, sans option » | f35 |
| « si ton `main` avait un commit à lui, cette commande créerait sans prévenir un merge commit » | leçon `fusionner` (déduction) ; confirmé par `err2b` |
| « Par défaut, `git fetch` la crée si elle manque » | f33 |
| « GitHub peut aussi mettre à jour une branche de ton fork » | page Syncing a fork (titre « Syncing a fork branch from the web UI ») |
| « D'après la documentation de GitHub, s'il y a des conflits… pull request » | f26 |
| « Des conflits ne peuvent venir que de commits propres au `main` de ton fork » | déduction de f18 |
| « `git pull --ff-only`… Elle refuse s'il y a un historique local divergent » | f34 |
| « Quand le `main` de ton fork n'a aucun commit à lui, les deux chemins mènent au même résultat » | f18, f21, f25 (déduction) + relevés |
| Cas déjà poussé : `git status` « up to date », `--ff-only` refusera à chaque mise à jour | relevé `err2b` du 26 décembre 2026 |

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-9.md`, points 11 et 19. Pas de nouveau relevé : récit, commandes et sorties restent les mêmes.

### Changements
- [mineur 11] La leçon s'ouvre par « Voici une nouvelle situation, sans lien avec les leçons précédentes. » : Awa ne cherche plus les horaires, le savon et les points de vente fusionnés en 9.6.
- [mineur 19] La correction de l'erreur « Not possible to fast-forward » est réécrite en deux listes numérotées. `git status` dit dans quel cas on est :
  - **Cas A** (`ahead of 'origin/main' by 1 commit`, commit pas encore poussé), en 5 étapes : vérifier `working tree clean`, sinon commit ou `git stash`, car l'étape 3 effacerait ces modifications ; `git branch page-tarifs` garde le commit ; `git reset --hard upstream/main` retire ce commit de `main` seulement ; push ; vérifier que `page-tarifs` garde les tarifs.
  - **Cas B** (`up to date with 'origin/main'`, commit déjà poussé), en 4 étapes : « Ici, rien n'est effacé » ; pas de reset ; `git merge upstream/main` ; push ; ce qui se passe ensuite.
  - Règle 12 : ce que chaque commande efface est dit à l'étape concernée. Le bloc `bash` de quatre commandes disparaît : les commandes sont dans les étapes.
- Coupes pour la longueur : « Dans le relevé du 26 décembre 2026, la fusion affiche `Fast-forward`… » (solution du mini-exercice 2) et « Le clone, le dépôt de Koffi et le fork sont d'accord. » (exemple 2).

### Refusé
- Aucun.

### Contrôles
- `contenu.py --lecon 0.2 upstream --executer` : 0 bloquant, 0 alerte. 1 971 mots, recalculés comme le fait l'outil.
- `sources.py` : 0 bloquant, 9 alertes `fait-sans-renvoi`, toutes sur des dates de relevé ou le commit fictif « Tarifs 2027 ».
- `tableau_faits.py` : 26 renvois ; 0 terme hors glossaire ; 0 sortie sans date.
- Les lignes des blocs `text` restent toutes dans `audits/releves/releve-complet.txt`.
