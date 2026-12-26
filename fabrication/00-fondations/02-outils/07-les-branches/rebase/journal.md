# Journal de fabrication — `0.2/rebase`

## Recherche — 2026-12-25

### Décisions
- Recherches (WebSearch) en français et en anglais : « Pro Git français rebaser rebasing git-scm », « git rebase documentation --continue --abort conflict », « docs.github.com resolving merge conflicts after a git rebase ».
- Pages lues avec `lire_page.py` (texte exact dans `fabrication/pages/`) :
  - Pro Git fr, « Rebaser (Rebasing) » : mécanisme, comparaison avec la fusion, fast-forward, dangers (règle d'or), bonne pratique.
  - Documentation officielle `git-rebase` (anglais) : description simplifiée en 4 étapes, conflit (`--continue`, `--abort`, `--skip`), inversion ours/theirs, mode interactif, « recovering from upstream rebase ».
  - GitHub Docs fr, « Résolution des conflits de fusion après un rebasage Git » et « À propos de git rebase » : déroulé du conflit, `--abort`, `--skip` très rare, avertissement sur les commits déjà poussés.
  - Pro Git fr, « Les branches en bref » (un commit contient l'adresse de son parent) et « Rudiments de Git » (empreinte SHA-1, déjà en cache depuis le 30 novembre 2026).
  - Documentation `git-log` (déjà en cache depuis le 23 décembre 2026) pour `--graph` et `--all`.
- Sources primaires : `git-rebase` et `git-log` (Git Project), GitHub Docs. Pro Git sert pour les explications ; il est paraphrasé, jamais recopié (CC BY-NC-SA 3.0).

### Écarté
- Atlassian (« Comparaison entre un merge et un rebase »), DataCamp, coddy.tech, GitLab blog : redondants avec les sources primaires et Pro Git ; licences moins claires.
- Copie Scribd de Pro Git (ancienne traduction, domaine interdit par `sources.py`).
- Pro Git « Réécrire l'historique » (rebase interactif en détail) : hors périmètre, une phrase suffit et la doc officielle la prouve.
- `--onto`, `pull --rebase`, `push --force`, identifiant de patch : hors périmètre (avancé, ou chapitre 9).

### Doutes
- Aucun sur les faits retenus.

## Plan — 2026-12-25

### Décisions
- Une seule notion : `git rebase main` depuis une branche, conflit pendant le rebase, règle d'or. Le rebase interactif tient en deux phrases dans une `<Note>`.
- Explication du changement de hash par un raisonnement (parent nouveau + empreinte calculée sur le contenu), présenté comme un raisonnement puis confirmé par Pro Git (f8).
- Analogie : le classeur papier de la coopérative (agrafer = fusion, recopier au propre = rebase), avec trois limites (recopie automatique et nouveaux numéros, conflit, photocopies = règle d'or).
- Trois exemples relevés en vrai : dépôt de départ + fusion ; même situation + rebase (hash avant/après, fast-forward) ; conflit (--continue, puis --abort sur une copie).
- Deux erreurs fréquentes relevées en vrai : `cannot rebase: You have unstaged changes` et `--continue` sans `git add`.

### Écarté
- `git rebase --skip` en détail : seulement mentionné (GitHub : « très rare »).
- `git status` pendant le conflit (« interactive rebase in progress ») : expliqué dans un premier jet avec f17, puis retiré pour tenir sous 2 000 mots, car l'exemple ne montre pas `git status` pendant le conflit. f17 reste dans `sources.yaml` mais n'est plus utilisé.

### Doutes
- La leçon `branches` (écrite en parallèle) enseigne-t-elle `git switch` ou `git checkout` ? J'emploie `git switch` et `git switch -c` ; l'intégrateur doit vérifier la cohérence.
- La leçon `fusionner` montre-t-elle `git merge -m "…"` ? Je l'emploie dans l'exemple 1 pour éviter l'ouverture de l'éditeur, avec une demi-phrase d explication (« -m donne son message au commit de fusion »).

## Rédaction — 2026-12-25

### Décisions
- **Relevés réels** le 25 décembre 2026, Git 2.54.0 (macOS), dans `/private/tmp/…/releves/rebase/final`, avec une configuration Git isolée (`GIT_CONFIG_GLOBAL` vers un fichier de relevé : `user.name` « Aïcha Agbodjan », `user.email` `aicha@example.com`, `init.defaultBranch` `main`). Aucun chemin `/Users/…` ni nom réel n'apparaît dans la leçon (les sorties ne contiennent pas de chemin).
- Le script de relevé exécute exactement les commandes des blocs `bash` de la leçon, dans l'ordre (un seul enchaînement : exemple 1, exemple 2, exemple 3, abort, erreur 1).
- Retouches de présentation, dites ici :
  - Git affiche la progression `Rebasing (1/2)` suivie d'un retour chariot ; dans un terminal, la ligne suivante l'écrase. La leçon montre donc seulement la ligne visible (`Successfully rebased…`, `Auto-merging…`).
  - Les espaces de fin de ligne des graphes (`|/  `, `|\  `) ont été retirées.
  - Dans le relevé de `--abort`, le message de conflit (identique à celui de l'exemple 3) est remplacé par `…`, et c'est annoncé dans la leçon.
- **Éditeur pendant `git rebase --continue`** : mon environnement force `GIT_EDITOR=true`. J'ai relancé le cas sans cette variable avec un faux éditeur qui signale son ouverture : Git ouvre bien l'éditeur sur `COMMIT_EDITMSG`, avec le message `Fermer à 18 h` déjà écrit. La sortie de Git, hors éditeur, est identique. La leçon dit d'enregistrer et quitter avec nano (éditeur réglé dans la leçon `config-git`).
- Les hash changent à chaque exécution (date) : la leçon le dit dans l'exemple 1 (« tes hash seront différents »).
- Contrôle d'outil ouvert : `outils/contenu.py` (lignes 300-325) pour comprendre comment la longueur est comptée (prose de la notion sans code, renvois, balises ni texte alternatif). Conclusion : la première version faisait 2 062 mots ; j'ai resserré des phrases redondantes et retiré la note sur « interactive rebase in progress », sans style télégraphique. Mesure actuelle : voir le rapport de `contenu.py`.
- L'alerte `fait-sans-renvoi` de `sources.py` porte sur les phrases « Sortie relevée le 25 décembre 2026 » : ce sont des relevés réels, sans page web possible (`docs/format-contenu.md` § 3.1 : un code exécuté et sa sortie n'ont pas besoin de renvoi).
- (v1) Prononciation « ri-béïz » proposée, corrigée en « ri-béïss » après la relecture 1 pour le glossaire : approximation pour un francophone, sans source (comme les autres prononciations du glossaire).

### Écarté
- Montrer `git log` avec les dates pour illustrer le doublon de la règle d'or : il faudrait simuler un partage (chapitre 9) ; la leçon l'explique avec les hash de l'exemple 2.
- Un exemple Python : la leçon ne contient que des commandes Git.

### Doutes
- Sur Ubuntu (WSL), la version de Git fournie peut être plus ancienne que 2.54.0 : certaines lignes `hint:` (par exemple `Disable this message with "git config set advice.mergeConflict false"`) peuvent différer. Non vérifié sur une autre version ; la leçon date la version utilisée (« avec Git 2.54.0 ») sans affirmer l'identité des messages.

### Table des affirmations (v1, remplacée par celle de la partie « Corrections (relecture 1) »)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Git propose une deuxième façon de faire, qui garde l'historique en ligne droite » | f1, f5 |
| « Il les applique de nouveau, une par une, à partir du bout de main » | f2, f3 |
| « La documentation officielle parle de transplanter une série de commits… » | f12 |
| « Voici ce que Git fait, dans l'ordre » (étapes 1 à 4) | f13 (et f3 pour l'ancêtre commun, étape 1) |
| « Il part du dernier commit commun… ancêtre commun » | f3 |
| « Pendant l'opération, aucune branche n'est active » | f13 (`git checkout --detach`) |
| « Ta branche main, elle, ne bouge pas » | f13 (seule la branche courante est mise à jour) ; confirmé par le relevé de l'exemple 2 |
| « chaque commit garde l'adresse du commit qui le précède, son parent » | f25 |
| « tout ce que Git stocke reçoit une empreinte qui lui sert de référence » / « Le contenu ne peut pas changer sans que Git s'en aperçoive » | f26, f30 |
| « le premier commit rejoué reçoit un nouveau parent… donc son hash aussi » | déduction (f25 + f26 + f30), écrite comme un raisonnement |
| « rebaser remplace les commits existants par de nouveaux, semblables mais différents » | f8 |
| « La documentation note ces copies avec une apostrophe : A devient A' » | f12 (notation A', B', C' de la doc) |
| « Une fusion crée un nouveau commit qui réunit les deux lignes » | f29 |
| « Cette fusion se fait en fast-forward » | f4 |
| « Les fichiers obtenus à la fin sont les mêmes… seule la forme de l'historique change » | f5, f6 |
| « chaque équipe et chaque projet ont leurs habitudes » | f10 |
| « L'option --graph dessine les lignes de l'historique à gauche » | f27 |
| « L'option --all affiche toutes les branches » | f28 |
| « C'est le cas quand deux commits ont modifié la même ligne… » | f20 |
| « Git s'arrête alors sur le commit qui pose problème et laisse les marqueurs » | f14 |
| « corrige le fichier comme pour un conflit de fusion, … git add, puis git rebase --continue » | f23 |
| « Git reprend alors le rebase là où il s'était arrêté » | f15 |
| « git rebase --abort : ta branche revient exactement dans l'état d'avant » | f21 (et f14) |
| « git rebase --skip… jette tout le commit… très rarement » | f22 |
| « la partie sous HEAD est celle de main… C'est l'inverse… » | f16 |
| « La mention detached HEAD vient de l'étape 2 » | f13 + relevé |
| « rebase interactif… réordonner ou supprimer des commits » | f18 |
| « Pro Git résume le danger… Ne rebase jamais des commits déjà envoyés sur un dépôt public » | f7 |
| « GitHub donne le même conseil » | f24 |
| « un rebase ne déplace pas tes commits, il les remplace par des copies » | f8 |
| « Koffi devra réparer son historique à la main » | f19 |
| « le journal montrera deux fois les mêmes messages, avec la même date d'auteur » | f9 |
| « rebase seulement tes commits locaux, ceux que personne n'a encore reçus » | f11 |
| « Tu verras au chapitre 9 comment on partage des commits sur GitHub » | règle de la formation (fiche du module) |
| « Avec nano, l'éditeur réglé dans la leçon sur la configuration de Git, c'est Ctrl+O, Entrée, puis Ctrl+X » | leçons `nano` et `config-git` (déjà enseigné) |
| Sorties des exemples et des erreurs | relevés réels du 25 décembre 2026, Git 2.54.0 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| rebase (le) | A | rebasage | Opération Git (`git rebase`) qui rejoue les commits d'une branche, un par un, sur un autre point de départ ; les commits rejoués reçoivent de nouveaux hash | « ri-béïss » | 0.2 |

`fast-forward` n'est plus en gras (rappel de la leçon `fusionner`, qui l'introduit).

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md` (1 bloquant, 6 majeurs, 7 mineurs). Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre appliquées : `../regles-communes.md`.

### Règles communes appliquées
- Dépôt d'essai neuf `~/kara-rebase` (`cd ~`, `git init -b main`), avec la marche à suivre si le dossier existe (`rm -r ~/kara-rebase ~/kara-rebase-fusion`). Une seule copie (`~/kara-rebase-fusion`) pour comparer avec la fusion ; l'exemple 3 se fait dans le même dépôt (abort d'abord, puis reprise et correction), ce qui supprime la copie `kara-horaires-copie`.
- Tous les relevés refaits dans un pseudo-terminal (`script -q`, `TERM=xterm-256color`, `color.ui=never`, `core.pager=cat`), identité Aïcha Diallo <aicha@example.com>, `HOME` isolé, chemins remplacés par `/home/awa`. Traitement : pour chaque ligne, on garde le texte après le dernier `\r` et on retire les séquences d'échappement (ce que montre le terminal). Conséquence : la ligne `hint: Waiting for your editor to close the file...` est effacée par Git dans un vrai terminal (`\r\033[K`, vérifié) et n'est pas montrée. `GIT_EDITOR=true` pendant le relevé ; l'ouverture de l'éditeur a été vérifiée à part (partie Rédaction).
- Transcription complète et script dans `audits/releves/` (`releve-2026-12-25.txt`, `script-releve.sh`). Décorations `(HEAD -> main)` désormais visibles dans les `git log`.
- Phrase sous le dépôt de départ : nom, adresse et hash seront ceux d'Awa. Demi-phrase sur les lignes `hint` qui peuvent manquer selon la version.

### Corrections faites
- **Bloquant (HEAD dans les marqueurs)** : la comparaison fausse avec la fusion est remplacée. « La partie sous HEAD montre toujours le commit actuel. Pendant une fusion, c'est la branche où tu te trouves. Pendant un rebase, tu es parti de ta branche. Pourtant, la partie HEAD montre main, avec tes commits déjà rejoués. Ton commit est en bas. » Renvois vers `gitmergeconflicts` (f38, f39).
- **Sources GitHub Docs en français retirées** (mention de traduction automatique ou par IA, commun.md règle 3) : `github-conflits-rebase` et `github-about-rebase`, faits f20 à f24 supprimés. Remplacés par `gitmergeconflicts` (f35 lignes qui se chevauchent, f36 git add puis --continue, f37 --abort, f38 ours = HEAD, f39 rebase « upside down ») et `git-rebase` (f14 --abort, f32 --skip, f33 éditeur, f31 ORIG_HEAD). Une phrase gardée de GitHub, lue en anglais (« It is very rare that you would choose this option », f40) ; licence CC BY 4.0 vérifiée dans le README et le LICENSE du dépôt github/docs, lus avec lire_page.py le 25 décembre 2026. La phrase « GitHub donne le même conseil » est supprimée (f7 et f19 suffisent).
- **Règle d'or** : « ne rebase jamais des commits déjà envoyés ailleurs, même si personne ne semble les avoir récupérés » ; bonne pratique « ceux que tu n'as encore envoyés nulle part » (f11) ; « À retenir » et mini-exercice 2 alignés.
- **Sens de la commande** : phrase qui oppose merge (depuis la branche qui reçoit) et rebase (depuis ta branche, en nommant main), avec f12. Nouvelle `<Erreur>` « Les commits de main ont changé de hash », relevée en vrai : depuis main, `git rebase page-prix` → `Successfully rebased and updated refs/heads/main.`, 032bab6 devient fab3d58 ; correction `git rebase --abort` pendant l'opération, sinon `git reset --hard ORIG_HEAD` tout de suite (f31, vérifié dans le relevé : retour à 032bab6), et ne pas envoyer la version réécrite.
- **« interactive rebase in progress »** : une phrase dans l'exemple 3, avec f17 (le relevé de `git status` est dans `audits/releves/`).
- **Prononciation** : « ri-béïss » (leçon, Vocabulaire, glossaire proposé), d'après la transcription /riːˈbeɪs/ donnée par le relecteur (non relue par moi sur un dictionnaire : approximation, comme toutes les prononciations du glossaire).
- **Contradiction contenu / hash** : « gardent leur message et leurs modifications, sauf si tu as dû résoudre un conflit » ; « À retenir » : « même message, mêmes modifications (sauf conflit résolu), nouveaux hash ».
- **Mineurs** : demi-phrase sur les lignes `hint` ; cause de « unstaged changes » précisée (fichier suivi modifié sans git add ; message `Your index contains uncommitted changes` si ajouté sans commit ; fichier non suivi sans effet, les trois relevés) ; renvoi [^git-rebase-doc] sur l'ouverture de l'éditeur (f33) ; problème : Aïcha fusionne `main` dans sa branche chaque semaine ; fast-forward sans gras ; `--all` : « toutes les branches (et les tags) » ; mini-exercice 2 : « Est-ce une bonne idée de la rebaser ? ».
- L'ancienne `<Erreur>` « needs merge » est intégrée à l'exemple 3 (Aïcha oublie `git add`, sortie relevée), pour tenir sous 2 000 mots avec la nouvelle `<Erreur>`.

### Corrections refusées
- Aucune.

### Longueur
- 1 945 mots après corrections (mesure de `contenu.py`), compensée par des coupes : copie `kara-horaires-copie`, Erreur « needs merge » fondue dans l'exemple, phrases d'analogie et de liaison resserrées.

### Table des affirmations (v2)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Git propose une deuxième façon de faire, qui garde l'historique en ligne droite » | f1, f5 |
| « Il les applique de nouveau, une par une, à partir du bout de main » | f2, f3 |
| « La documentation officielle parle de transplanter… » | f12 |
| « Pour rebaser, tu te places sur ta branche, et tu nommes main » | f12 (« git rebase master while the topic branch is checked out ») |
| « Voici alors ce que Git fait, dans l'ordre » (étapes 1 à 4) | f13 (f3 pour l'ancêtre commun) |
| « chaque commit garde l'adresse… son parent » | f25 |
| « tout ce que Git stocke reçoit une empreinte… » / « Le contenu ne peut pas changer… » | f26, f30 |
| « le premier commit rejoué reçoit un nouveau parent… donc son hash aussi » | déduction (f25, f26, f30), écrite comme un raisonnement |
| « rebaser remplace les commits existants par de nouveaux… » | f8 |
| « La documentation note ces copies avec une apostrophe » | f12 (notation A', B', C') |
| « Une fusion crée un nouveau commit… » | f29 |
| « Cette fusion se fait en fast-forward » | f4 |
| « Les fichiers obtenus à la fin sont les mêmes… » | f5, f6 |
| « chaque équipe et chaque projet ont leurs habitudes » | f10 |
| « --graph dessine… » / « --all affiche toutes les branches (et les tags) » | f27, f28 |
| « des lignes qui se chevauchent. Git n'essaie alors pas de deviner » | f35 |
| « Il s'arrête alors sur le commit qui pose problème… » | f14 |
| « corrige le fichier, marque-le comme résolu avec git add, puis git rebase --continue » | f36 |
| « git rebase --abort : ta branche revient dans son état d'origine » | f14 (et f37) |
| « git rebase --skip, qui saute le commit en conflit » | f32 |
| « Aucune de ses modifications n'est alors gardée, et c'est très rarement le bon choix » | f40 |
| « La partie sous HEAD montre toujours le commit actuel » | f38 |
| « Pendant un rebase… la partie HEAD montre main… Ton commit est en bas » | f39, f38 ; « avec tes commits déjà rejoués » : f16 |
| « git status affiche interactive rebase in progress… ancien nom du mécanisme » | f17 + relevé |
| « git rebase --continue ouvre ton éditeur avec le message… » | f33 + vérification du 25 décembre 2026 |
| « Avec nano, Ctrl+O, Entrée, puis Ctrl+X » | leçons `nano` et `config-git` (déjà enseigné) |
| « La mention detached HEAD vient de l'étape 2 » | f13 + relevé |
| « rebase interactif… réordonner ou supprimer » | f18 |
| « Ne rebase jamais des commits déjà envoyés sur un dépôt public » | f7 |
| « un rebase… les remplace par des copies » | f8 |
| « Koffi devra réparer son historique à la main » | f19 |
| « deux fois les mêmes messages, avec la même date d'auteur » | f9 |
| « rebase seulement tes commits locaux… » | f11 |
| « Tu apprendras à envoyer des commits au chapitre 9 » | règle de la formation (fiche du module) |
| « Au début d'un rebase, Git note l'ancien bout de la branche dans ORIG_HEAD… plus fiable si… git reset » | f31 |
| Erreur « unstaged changes » : cause, autre message, fichier non suivi | relevés du 25 décembre 2026 |
| Sorties des exemples et des erreurs | relevés du 25 décembre 2026, Git 2.54.0, `audits/releves/` |

## Corrections de l'intégrateur — 2026-12-25

Deux ajouts de la correction 1 n'avaient pas été relus par l'expert :
- dossier déjà présent : `rm -r` remplacé par « choisis un autre nom » (cohérence avec les autres leçons du chapitre, pas de suppression proposée à une débutante) ;
- `git reset --hard ORIG_HEAD` : ajout de `git status` avant et de l'avertissement « efface définitivement les modifications non enregistrées dans un commit » (règle des défauts n° 6, leçon `reset` du chapitre 6).

## Corrections (relecture élève) — 2026-12-25

Rapport : `../relecture-eleve-chapitre-7.md` (points 7 et 8 pour cette leçon). Les corrections de l'intégrateur (partie « Corrections de l'intégrateur ») sont gardées telles quelles.

- **Mineur 7** (phrase relue trois fois) : « Pendant un rebase, tu as lancé la commande depuis ta branche. Mais en haut, sous `HEAD`, tu lis la version de `main`, avec tes commits déjà rejoués. Ta version est en bas. » Proposition d'Awa reprise, avec « tes commits déjà rejoués » (f16, f39) et le renvoi `gitmergeconflicts` gardés pour l'exactitude.
- **Mineur 8** (double « alors ») : « Git n'essaie pas de deviner. Il s'arrête alors sur le commit… ».
- Corrections refusées : aucune.

## Précision par l'intégrateur — 2026-12-26

- Signalé par le rédacteur du QCM : « c'est l'ancien nom du mécanisme de tous les rebases » était flou. Remplacé par « le mécanisme qui fait les rebases s'appelait autrefois « interactive ». Il sert aujourd'hui à tous les rebases, même sans `-i` ». Fait f41 ajouté, citation exacte de la section BEHAVIORAL DIFFERENCES de git-rebase (page lue le 2026-12-25). Même correction dans `cours/07-les-branches.mdx`.
