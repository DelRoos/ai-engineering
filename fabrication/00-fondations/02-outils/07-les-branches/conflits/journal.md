# Journal de fabrication — `0.2/conflits`

Auteur : Claude Code (sous-agent `redacteur-lecon`), 25 décembre 2026.

## Recherche — 2026-12-25

### Décisions
- Questions : (1) pourquoi un conflit arrive et pourquoi Git ne choisit pas ; (2) messages de `git merge` et `git status` pendant le conflit, état du dépôt ; (3) lecture des marqueurs ; (4) résolution à la main, et ce que propose VS Code ; (5) terminer avec `git add` puis `git commit` ; (6) abandonner avec `git merge --abort` et ses limites ; (7) vérifier qu'aucun marqueur ne reste.
- Recherches lancées : « Pro Git Branches et fusions les bases conflits de fusion » ; « git merge documentation "how conflicts are presented" --abort » ; « GitHub docs résoudre un conflit de fusion en ligne de commande ».
- Pages lues avec `lire_page.py` le 25 décembre 2026 : `git-scm.com/docs/gitmergeconflicts` (page officielle consacrée aux conflits, la plus précise : procédure, marqueurs, ours/theirs, `git diff --check`) ; `git-scm.com/docs/git-merge` (arrêt, `--abort` et sa limite, état HEAD / MERGE_HEAD / index) ; Pro Git en français, « Branches et fusions : les bases », section « Conflits de fusions » (sorties, `unmerged`, `git add` marque résolu, message du commit de fusion) ; `code.visualstudio.com/docs/sourcecontrol/merge-conflicts` (boutons CodeLens, vue Source Control).
- Page déjà en cache, lue le 23 décembre 2026 : `git-scm.com/docs/git-status` (code court `UU`). Je ne l'ai pas relue avec `--rafraichir` pour ne pas changer la date de lecture du cache, partagée avec des leçons déjà relues ; `date_consultation` = 2026-12-23.

### Écarté
- GitHub Docs en français (« Résolution d'un conflit de fusion en utilisant la ligne de commande », « Conflits de fusion ») : lues, mais la page porte la mention « Une partie de ce contenu peut être traduite automatiquement ou par intelligence artificielle ». La consigne écarte les pages générées par une IA ; les faits utiles sont tous couverts par git-scm et Pro Git. Gardées dans le cache, non citées.
- Pro Git « Fusion avancée » (diff3, `-Xignore-all-space`) et `git mergetool` : hors du niveau de la leçon.
- Conflits « modifié d'un côté, supprimé de l'autre » : hors périmètre d'une première leçon, et les seules pages qui les décrivent clairement sont les pages GitHub écartées.
- Datacamp, Kinsta, Atlassian : sources secondaires, inutiles face à la documentation officielle.

### Doutes
- Aucun sur les faits retenus.

## Extraction — 2026-12-25

### Décisions
- 30 faits sur 5 sources, chaque citation recopiée du texte en cache (`sources.py` : 0 bloquant).
- `f26` (code `UU`) : la citation est courte car le texte de la page est un tableau aplati (« U U unmerged, both modified »).
- `f30` ajouté après le plan : il prouve que VS Code appelle « current » le côté de `HEAD`, et « incoming » l'autre.

### Écarté
- `AUTO_MERGE`, `git ls-files -u`, `git show :1:fichier` : outils avancés, non utilisés dans la leçon (seul `f15` les mentionne ; il n'est pas cité).

### Doutes
- Aucun.

## Plan — 2026-12-25

### Décisions
- Une seule notion : le conflit de fusion, de son apparition à sa fin (résolu ou abandonné). L'ordre des exemples suit une histoire unique, relevée dans un seul dépôt : conflit, abandon (`--abort`), puis nouvelle fusion et résolution. Ainsi, les identifiants de commits restent cohérents d'un exemple à l'autre.
- Analogie : la fiche de prix recopiée par la secrétaire de la coopérative ; limite : Git ne comprend pas le sens, d'où les conflits « sémantiques » non détectés (`f4`).
- Deux erreurs fréquentes : commit avant `git add` (message réel), et marqueur oublié accepté par `git add` (comportement relevé, voir Rédaction).
- Schéma : le chemin d'une fusion en conflit, six étapes numérotées et une sortie en pointillés (`git merge --abort`).

### Écarté
- `git merge --continue` comme commande principale : la leçon montre `git commit` (Pro Git, sortie de `git status`) et dit en une phrase que `--continue` fait la même chose (`f8`).
- `git log --graph` dans l'exemple 3 : sans doute enseigné dans la leçon `fusionner`, mais je n'en suis pas sûr ; j'affiche `git log --oneline`, déjà enseigné (`historique`).
- Tout ce qui concerne le rebase (`git rebase --continue`, l'inversion ours/theirs) : renvoi en une phrase vers la leçon `rebase`.

### Doutes
- La leçon s'appuie sur `branches` et `fusionner` (même chapitre, avant elle), pas encore écrites : j'ai supposé qu'elles enseignent `git switch`, `git merge`, `HEAD` et le commit de fusion. Je rappelle `HEAD` en une phrase.

## Rédaction — 2026-12-25

### Décisions
- Fil rouge : Aïcha (sur `main`) fixe le prix du beurre à 2 750 FCFA le kilo ; Koffi (branche `ajout-pot`) réécrit la même ligne pour le pot de 1 kg et ajoute des horaires dans `contact.md`, qui fusionne sans conflit. Prix inventés, signalés comme tels dans la leçon.
- Les marqueurs de conflit contiennent `<` : je ne les écris que dans des blocs de code. Dans le texte, le marqueur de début est désigné en mots (« sept signes inférieur à, suivis de HEAD »), et seuls `=======` et `>>>>>>>` apparaissent en code en ligne.
- VS Code : le chapitre 5 (`05-vscode-et-markdown.mdx`, l. 481) ne montre **pas** les boutons de conflit ; il annonce que les conflits viennent aux chapitres 6 à 9. Je n'écris donc pas « vu au chapitre 5 », seulement « tu utilises VS Code depuis le chapitre 5 », et je présente les boutons d'après la page VS Code. Les libellés sont en anglais : la page n'existe qu'en anglais, et la formation montre VS Code en anglais (glossaire : « Staged Changes »).
- `git diff --staged --check` : `--staged` est vu dans la leçon `historique` ; l'option `--check` vient de `f9`.
- Mots mesurés par `contenu.py` (calcul de `verifier_notion`, reproduit) : 1 905 mots de prose dans la notion. 0 phrase de plus de 20 mots après correction de 9 phrases signalées au premier passage.

### Relevés réels
- Git 2.54.0 (macOS), le 25 décembre 2026 vers 15 h (heure de Lomé +1, WAT), dans `<dossier-temporaire>/releves/conflits/` (hors dépôt). Dépôt d'exemple créé par un script, avec `user.name` « Aicha Lawson » / « Koffi Mensah », adresses `@example.com`, `init.defaultBranch main`, `LC_ALL=C` (messages en anglais, comme sous Ubuntu par défaut) et `GIT_CONFIG_GLOBAL=/dev/null` (aucun réglage personnel). Aucun chemin ni nom de machine n'apparaît dans les sorties montrées.
- Sorties utilisées : `releve-1.txt` (conflit, `git status`, `cat`, `git merge --abort`, nouvelle fusion) et `releve-2.txt` (commit refusé, `git diff --check`, `git add`, `git status`, commit, `git log --oneline`) dans le même dépôt ; `releve-3.txt` (dépôt identique recréé) : `git add` accepte un fichier qui contient encore ses trois marqueurs, `git status` annonce « All conflicts fixed », `git diff --check` ne voit plus rien (code 0) et `git diff --staged --check` les signale. Vérifié aussi : sans `-m`, le message préparé commence par `Merge branch 'ajout-pot'` ; avec deux fichiers en conflit dont un seul ajouté, `git commit` est refusé et cite le fichier restant (mini-exercice 2).
- Version : Ubuntu 24.04 fournit une version plus ancienne de Git. Les trois lignes du message de `git merge` et les lignes principales de `git status` sont identiques dans l'exemple de Pro Git, qui date d'une version bien plus ancienne ; d'où l'absence de `TODO`. Différence vue : Pro Git montre `Conflicts:` non commenté dans le message préparé, Git 2.54 le met en commentaire (`# Conflicts:`) ; la leçon ne montre que la première ligne.

### Écarté
- Montrer la session `nano` de la résolution : remplacée par la phrase « elle remplace les cinq lignes du conflit par une seule ligne », puis `cat` du résultat.
- GitHub (bouton de fusion d'une pull request bloqué par un conflit) : chapitre GitHub.

### Doutes
- Les alertes `fait-sans-renvoi` de `sources.py` (9) portent sur les prix inventés du fil rouge (déclarés « prix inventé pour l'exemple ») et sur les phrases « sortie relevée le 25 décembre 2026 » : ce sont des relevés réels, qui n'ont pas de renvoi selon `docs/format-contenu.md` § 3.1. Je les laisse.
- La phrase « `git diff --check` seul ne voit plus rien après `git add`. Il compare ton fichier à la staging area » : le premier point est relevé ; l'explication vient de la leçon `historique` (`git diff` compare le working tree à la staging area), sans renvoi dans cette leçon.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Quand Git fusionne deux branches, il regarde ce que chaque côté a changé… sans te poser de question » | f1 |
| « Dans ce cas, Git n'essaie pas de deviner comment les combiner » | f2 |
| « Il ne peut pas réaliser proprement la fusion » | f17 |
| « Cette situation s'appelle un merge conflict » | f2 (terme) |
| « Pourquoi Git ne choisit-il pas… il compare des lignes de texte, sans comprendre leur sens » | déduction de f2, écrite sans renvoi |
| « Si un côté renomme une fonction… Pourtant, le code obtenu ne marche pas » | f4 |
| « Une fusion s'arrête quand un conflit ne peut pas être résolu automatiquement » | f11 |
| « Git ne crée alors pas le commit de fusion. Il met le processus en pause… » | f18 |
| « HEAD ne bouge pas : tu es toujours sur ta branche » | f14 |
| « Git note, dans un repère interne appelé MERGE_HEAD, la branche que tu fusionnes » | f14 |
| « Les fichiers fusionnés sans problème sont déjà placés dans la staging area » | f3 |
| « Chaque fichier en conflit reçoit les deux versions… » | f3 |
| « un fichier en conflit non résolu y est listé comme unmerged » | f19 |
| « Avec git status -s, ce même fichier porte les lettres UU… » | f26 |
| « Entre ce marqueur et le séparateur, tu lis la version de HEAD. C'est la branche sur laquelle tu étais… » | f20 |
| « Entre ======= et le marqueur de fin, tu lis la version de l'autre branche » | f5 |
| « Ours désigne le côté HEAD, en haut ; theirs… en bas » | f6 |
| « Dans VS Code, le haut s'appelle current et le bas incoming » | f30 (et f27) |
| Exemples 1 à 3, erreurs : sorties | relevés réels du 25 décembre 2026 (Git 2.54) |
| « La commande git merge --abort arrête la fusion et essaie de remettre le dépôt dans l'état d'avant » | f12 |
| « Elle sert aussi quand les conflits sont trop compliqués… repartir de zéro » | f16 |
| « Tu avais peut-être des modifications non enregistrées… peut ne pas réussir à les reconstruire » | f12 |
| « La documentation recommande donc de toujours faire un commit de ton travail avant de lancer git merge » | f13 |
| « Tu as trois choix : garder la version du haut, celle du bas, ou un mélange » | f21 |
| « Dans tous les cas, tu effaces complètement les trois lignes de marqueurs » | f22 |
| « Il range les fichiers en conflit dans la vue Source Control, sous Merge Changes » | f29 |
| « Au-dessus de chaque conflit, il affiche aussi quatre boutons… » | f27 |
| « Accepter les deux versions… peut laisser des doublons à corriger à la main » | f28 |
| « git diff --check affiche leftover conflict marker s'il en trouve un » | f9 (et relevé) |
| « Le placer dans la staging area dit à Git que le conflit est résolu » | f23 |
| « Lance git commit pour créer le commit de fusion » | f24 |
| « Pendant une fusion, git merge --continue fait exactement la même chose » | f8 |
| « Sans -m, git commit ouvre ton éditeur avec un message déjà prêt, Merge branch 'ajout-pot' » | relevé du 25 décembre 2026 |
| « Tu peux le compléter pour expliquer comment tu as résolu le conflit, et pourquoi » | f25 |
| « Git attend que tu le corriges, puis que tu le signales avec git add » | f7 |
| « git add ne relit pas ton fichier… Git a accepté git add… » | relevé du 25 décembre 2026 (`releve-3.txt`) |
| « Un conflit peut aussi apparaître pendant d'autres opérations, comme un rebase… » | f7 (« --continue… git rebase --continue ») ; renvoi pédagogique vers `rebase`, sans renvoi de source |
| « Rappel : HEAD désigne la branche sur laquelle tu travailles » | glossaire (HEAD) et leçon `branches` |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| merge conflict (le), conflit | A | conflit de fusion | Arrêt d'une fusion quand les deux branches ont modifié les mêmes lignes, ou des lignes qui se touchent : Git écrit les deux versions dans le fichier et attend que tu choisisses le contenu final | « meurdj kon-flikt » | 0.2 |
| marqueur de conflit (le) | B | *conflict marker* | Ligne spéciale (`<<<<<<<`, `=======`, `>>>>>>>`) que Git écrit dans un fichier en conflit pour encadrer les deux versions | — | 0.2 |

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md` (1 bloquant, 4 majeurs, 7 mineurs). Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre (`../regles-communes.md`) appliquées en même temps.

### Corrections faites
- **[bloquant] lignes qui se touchent** : relevé refait moi-même (`audits/releves/releve-voisines.txt`, Git 2.54.0, 25 décembre 2026). Beurre (ligne 3) sur `main` et savon (ligne 4) sur la branche → `CONFLICT (content)`, bloc de deux lignes de chaque côté ; avec une ligne inchangée entre elles → fusion sans conflit. Aucune page lue ne le dit : présenté dans la leçon comme un relevé daté (« Faisons l'essai (relevé du 25 décembre 2026) »), sans renvoi. Limite de l'analogie réécrite (« séparés par au moins une ligne inchangée ») ; « À retenir » et Vocabulaire : « les mêmes lignes, ou des lignes qui se touchent ».
- **[majeur] ordre des lignes du commit refusé** : relevé refait dans un pseudo-terminal (`script -q /dev/null`) : `U	catalogue.md` sort en premier. Sortie remplacée ; « la dernière ligne » → « la ligne qui commence par `U` » (erreur 1 et solution du mini-exercice 2).
- **[majeur] `git diff --check` et les espaces** : fait ajouté `f31` (git-diff, « whitespace errors », espaces en fin de ligne par défaut) ; relevé `releve-espaces.txt` : espace final → `trailing whitespace.` ; fins de ligne CRLF → les 4 lignes signalées ; le commit passe quand même. Paragraphe ajouté après les trois gestes.
- **[majeur] « non enregistrées »** : « pas encore enregistrées dans un commit » (section Abandonner) et « non enregistrée dans un commit » (mini-exercice 2) ; « corrigé et enregistré » / « Elle enregistre » → « sauvegardé » / « sauvegarde ».
- **[majeur] MERGE_HEAD** : fait ajouté `f32` (git-merge, « record $GIT_DIR/MERGE_HEAD (to cause the next git commit command to create a merge commit) ») ; phrase réécrite : « le dernier commit de la branche que tu fusionnes. Ce repère dit au prochain `git commit` de créer un commit de fusion ».
- **[mineur] grep** : `grep -n -e "=======" -e ">>>>>>>" catalogue.md`, avec une demi-phrase sur `-e` (relevé dans `releve-principal.txt`).
- **[mineur] schéma** : la sortie part des étapes 2 à 5 et mène à une boîte en bas, sur une seule ligne `git merge --abort`, avec « (sûr si tout était dans un commit) » ; texte alternatif mis à jour ; rendu vérifié à 360 px.
- **[mineur] symptôme du marqueur oublié** : situé dans `cat catalogue.md`, plus dans la page du site.
- **[mineur] accents** : message de commit « à 2 750 FCFA », relevé refait.
- **[mineur] « la fusion continue »** → « la fusion n'est pas encore terminée ».
- **[mineur] deux parents** : `git log --oneline --graph` (enseigné dans `fusionner`) et une phrase : le commit de fusion a deux parents.
- **[mineur] ancêtre commun** : fait ajouté `f33` (Pro Git, fusion à trois sources) ; première phrase de « Pourquoi Git s'arrête ».

### Règles communes appliquées
- Règle 1 : **tous** les relevés montrés refaits dans un pseudo-terminal (`script -q /dev/null bash -c "git --no-pager -c color.ui=never …"`, `\r` et `^D` retirés). Changements visibles : décorations `(ajout-pot)` et `(HEAD -> main)` dans `git log`, ordre `U` puis `error:`.
- Règle 2 : transcriptions et scripts dans `audits/releves/` (avec `LISEZMOI.md`).
- Règle 3 : dépôt neuf `~/kara-conflits`, créé par un bloc au début (section « Ton dépôt d'essai »), avec la marche à suivre si le dossier existe. Le bloc a été exécuté tel quel (`run-bloc.sh`, dossier personnel simulé ; seule adaptation : `sed -i ''` du sed de macOS) ; tous les relevés partent de ce dépôt, sauf `voisines` et `message` (dépôts à part).
- Règle 4 : identités Aïcha Diallo / Koffi Mensah, `@example.com` ; phrase sous le bloc : nom, adresse et identifiants seront ceux d'Awa. Le bloc tourne avec une seule identité (Aïcha Diallo), puisque Awa joue les deux rôles ; aucune sortie montrée n'affiche de nom.
- Règles 5 à 7 : vocabulaire, accents, rappel de version réduit à « (Git 2.54) » sous l'exemple 1.
- Règle 8 : sans objet (la leçon ne parle pas de travail perdu sauf pour dire que `--abort` ne perd rien quand tout était dans un commit).
- Règle 9 : 1 797 mots de prose (était 1 905) ; les ajouts sont compensés par des coupes (intro, analogie, commentaires des exemples, solutions).

### Corrections refusées
- Aucune.

### Contrôles après corrections
- `contenu.py --lecon 0.2 conflits --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 10 alertes `fait-sans-renvoi` (prix inventés du fil rouge, phrases de relevé datées, dont le nouvel essai des lignes qui se touchent).
- `tableau_faits.py` : 26 renvois, 2 termes hors glossaire (lignes proposées ci-dessus), 0 sortie sans date.


## Correction de l'intégrateur — 2026-12-25

Dossier déjà présent : la suppression (`rm -r`) est remplacée par « choisis un autre nom », comme dans les autres leçons du chapitre (pas de suppression proposée à une débutante).

## Corrections (relecture élève) — 2026-12-25

Rapport : `../relecture-eleve-chapitre-7.md` (point mineur 5 pour cette leçon). Version d'avant : `brouillons/v2.mdx` (elle contient déjà le remplacement, fait par l'intégrateur, de `rm -r ~/kara-conflits` par « choisis un autre nom », règle commune 11 ; gardé).

### Corrections faites
- **[mineur 5] Exemple 3 incomplet** : le premier bloc de l'exemple contient maintenant `git merge ajout-pot` et `nano catalogue.md`, à la deuxième personne. Les gestes de `nano` sont donnés (couper les cinq lignes avec `Ctrl+K`, sauvegarder avec `Ctrl+O` puis Entrée, quitter avec `Ctrl+X`, vus dans la leçon `nano`), et la ligne finale attendue est écrite avant le bloc de vérification. La sortie de `git merge` n'est pas recopiée : elle est identique à celle de l'exemple 1 (`audits/releves/releve-principal.txt`, second `git merge ajout-pot`). Le résultat de l'édition dans `nano` est le fichier montré par `cat` dans la sortie relevée.

### Corrections refusées
- Aucune.
