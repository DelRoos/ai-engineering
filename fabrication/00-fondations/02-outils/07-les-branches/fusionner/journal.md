# Journal de fabrication — `0.2/fusionner`

Auteur : Claude Code (sous-agent `redacteur-lecon`), 25 décembre 2026.

## Recherche — 2026-12-25

### Décisions
- Questions : (1) que fait `git merge` et sur quelle branche se placer ; (2) fast-forward ; (3) fusion à trois sources et merge commit ; (4) `--no-ff` et message `-m` ; (5) lire `git log --oneline --graph` ; (6) supprimer la branche fusionnée ; (7) pièges (mauvaise branche, travail non enregistré, conflits).
- Recherches WebSearch : « Pro Git branches et fusions les bases fast-forward git-scm.com fr » ; « git-merge documentation --no-ff fast-forward true merge ». Les résultats ont seulement servi à trouver les pages.
- Pages lues avec `lire_page.py` (texte exact dans `fabrication/pages/`) :
  - Pro Git fr 3.2 « Branches et fusions : les bases » (lue le 2026-12-25) : fast-forward, fusion à trois sources, commit de fusion, `git branch -d`, existence des conflits.
  - Pro Git fr 3.3 « Gestion des branches » (lue le 2026-12-25) : `git branch --merged`, refus de `-d`, `-D`.
  - `git-scm.com/docs/git-merge` (lue le 2026-12-25) : description, `--ff`/`--no-ff`, `-m`, éditeur, PRE-MERGE CHECKS, FAST-FORWARD MERGE, TRUE MERGE, stratégie `ort`, `recursive` synonyme.
  - `git-scm.com/docs/git-branch` (lue le 2026-12-25) : condition de `-d`.
  - `git-scm.com/docs/git-log` (déjà en cache, lue le 2026-12-23) : `--graph`, `--oneline`, `--all`.
  - `git-scm.com/docs/git-show` (déjà en cache, lue le 2026-12-23) : ligne `Merge:`, `--no-patch`.
- Les `date_consultation` de `sources.yaml` reprennent `lue_le` de chaque cache.

### Écarté
- Atlassian (fr), IT-Connect, DataCamp : vus dans les résultats, redondants avec Pro Git et la documentation officielle (sources primaires lues).
- Pro Git « Fusion avancée » : hors périmètre (conflits, stratégies).

### Doutes
- Aucun sur les faits retenus. Pro Git (fr) affiche `Merge made by the 'recursive' strategy.` : c'est l'ancienne stratégie par défaut (f12) ; la leçon le dit.

## Plan — 2026-12-25

### Décisions
- Une seule notion : `git merge` et ses deux résultats. Le fil conducteur est le sens de la commande (on se place sur la branche qui reçoit), puis le choix automatique fast-forward / merge commit, puis `--no-ff`, la lecture du graphe et le ménage.
- Le mécanisme explique **pourquoi** le fast-forward suffit (une branche est un pointeur, f3/f4) et **pourquoi** Git a besoin de l'ancêtre commun (comparer chaque sommet à C2, f7).
- Analogie : cahier de caisse officiel et cahier de brouillon d'Aïcha ; limite : Git relie des instantanés, il ne recopie rien.
- Schéma en deux bandes (fast-forward en haut, merge commit en bas), lisible à 360 px (rendu vérifié avec `rsvg-convert` dans le dossier temporaire, pas avec `visuel.py`).
- Trois exemples du fil rouge, dans le même dépôt : page contact (fast-forward), prix-2027 (merge commit, histoires divergentes), page galerie (`--no-ff`).
- Deux erreurs : `Already up to date.` depuis la mauvaise branche (f23) ; `not fully merged` (f20, f22).

### Écarté
- Conflits (marqueurs, résolution, `--abort`) : leçon `conflits` ; une phrase de renvoi seulement.
- `--ff-only`, `--squash`, `--no-commit`, fusion de tags annotés, octopus : hors objectif pour une débutante.
- `git pull` : chapitre GitHub.
- `-D` : seulement mentionné dans l'erreur (le message de Git le propose), avec l'avertissement de perte ; la suppression en détail appartient à la leçon `branches`.

### Doutes
- La leçon `branches` n'est pas encore écrite : je m'appuie sur `git switch -c`, `git branch` (étoile = branche courante) et l'idée « une branche est un pointeur ». Si `branches` emploie un autre mot que « pointeur » ou « étiquette », harmoniser à l'intégration.

## Rédaction — 2026-12-25

### Relevés réels
- Machine : macOS (Darwin 24.6), `git version 2.54.0`, relevés du 25 décembre 2026, dans `<dossier-temporaire>/releves/fusionner/` (hors dépôt).
- Configuration isolée : `GIT_CONFIG_GLOBAL` pointé vers un fichier temporaire (`user.name = Aicha Lawson`, `user.email = aicha@example.com`, `init.defaultBranch = main`), `GIT_CONFIG_NOSYSTEM=1`. Ainsi, les commandes de la leçon (`git init -q` sans `-b`) sont exactement celles lancées. Aucun chemin `/Users/…` ni nom de machine n'apparaît dans les sorties montrées (rien à remplacer par `/home/awa/…`).
- Sorties copiées depuis `sortie.txt`, `sortie-ff-m.txt` et `sortie-mini2.txt` du dossier temporaire. Seule retouche : les espaces de fin de ligne après `|\` et `|/` dans les graphes ont été retirés (invisibles, ils gênent la relecture).
- La ligne `Date:` de `git show` porte le fuseau `+0100` de la machine de relevé ; à Lomé, Git afficherait `+0000`. Non modifiée (sortie réelle).
- Le message par défaut `Merge branch 'page-equipe'` a été relevé avec `GIT_EDITOR=true git merge page-equipe` puis `git log -1 --format=%s`.

### Décisions
- Les sorties sont annoncées « Sortie relevée le 25 décembre 2026 (Git 2.54.0) ». Les différences de version sont signalées : `ort`/`recursive` (f12), message de refus de `-d` plus ancien montré par Pro Git (f31), message `-m option ignored` propre à 2.54.0.
- La condition de `git branch -d` (« amont, ou HEAD si aucune branche amont », f20) est gardée : la leçon précise que les branches d'Awa n'ont pas encore de lien avec un dépôt en ligne, et que c'est dans ce cas que la branche courante compte.
- Termes en gras : merge (déjà au glossaire), fast-forward et merge commit (nouveaux). « Fusion à trois sources (*three-way merge*) » n'est pas en gras, pour rester à 3 termes.
- Outil ouvert : `outils/contenu.py` (fonctions `phrases` et `nb_mots`), pour lister **toutes** les phrases de plus de 20 mots (le rapport n'en montre que 5) et mesurer la longueur. Conclusion : 10 phrases trop longues coupées en deux, sans style télégraphique ; aucune adaptation au détecteur (les titres « Cas 1 / Cas 2 » sont passés en paragraphes séparés, ce qui est aussi plus lisible).

### Écarté
- Montrer l'éditeur ouvert pendant une fusion : dépend de `core.editor` ; la leçon renvoie au savoir-faire de la leçon `nano`.
- `git log --graph` sans `--oneline` : trop long pour un téléphone.

### Doutes
- Alertes `fait-sans-renvoi` de `sources.py` (8) : ce sont toutes des phrases qui annoncent une sortie relevée par moi le jour même (« sortie relevée le… », « Git 2.54.0 refuse… »). `docs/format-contenu.md` § 3.1 : une sortie exécutée n'a pas besoin de renvoi. Laissées telles quelles ; à confirmer par le relecteur.
- Version de Git d'Awa sous Ubuntu (WSL) : non vérifiée ici ; les messages peuvent différer légèrement (signalé dans la leçon pour `-m` ignoré et pour le refus de `-d`).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La commande `git merge` intègre dans la branche courante… Elle prend tout ce qui a changé depuis… » | f1 |
| « Tu te places donc d'abord sur la branche qui reçoit. Ensuite, tu lances `git merge`… » | f2 |
| « Avant de fusionner, vérifie avec `git status`… La documentation de Git le demande… » | f24 |
| « Elle déconseille aussi de fusionner avec des modifications importantes non enregistrées… revenir en arrière peut devenir difficile » | f25 |
| « Il n'y a rien à mélanger : Git avance simplement l'étiquette `main`… » | f3 |
| « Elle ne crée aucun nouveau commit. » | f4 |
| « …une branche est un simple pointeur vers un commit » | rappel de la leçon `branches` (même chapitre) ; cohérent avec f3 (« avancer le pointeur ») |
| « Git fait alors une fusion à trois sources… le sommet de chaque branche et leur plus proche ancêtre commun » | f7 |
| « L'ancêtre commun est le dernier commit… En comparant C2 à C3… » | déduction pédagogique à partir de f7 (sans renvoi) |
| « Le résultat est enregistré dans un nouveau commit… merge commit… plus d'un parent » | f8, f9 |
| « Ses deux parents, C3 et C4, relient les deux branches… » | f10 |
| « Par défaut, Git fait un fast-forward quand c'est possible, et un merge commit sinon. » | f5, f6 |
| « L'option `--no-ff`… force Git à créer un merge commit dans tous les cas… même quand un fast-forward serait possible » | f13 |
| « Le groupe de commits de la branche reste alors visible… » | constat de l'exemple 3 (sortie relevée) |
| « Ce message, tu le donnes avec `-m`… Il ne sert que si un merge commit est créé. » | f14 |
| « Sans `-m`, Git ouvre ton éditeur de texte avec un message déjà rempli… » | f15 |
| « Sous Git 2.54.0, ce message vaut `Merge branch 'page-equipe'`… » | relevé du 25 décembre 2026 |
| « L'option `--oneline` affiche un commit par ligne, avec un identifiant court. » | f17 |
| « L'option `--graph` dessine l'historique en texte, à gauche des commits. » | f16 |
| « Ajoute `--all` pour voir toutes les branches… » | f18 |
| « Dans ce dessin, chaque `*` est un commit… » | constat des sorties relevées |
| « Tu la supprimes avec `git branch -d`. » | f19, f30 |
| « Pour l'instant, tes branches n'ont aucun lien avec un dépôt en ligne. Dans ce cas, elle refuse… » | f20 (+ règle de la formation : GitHub vient au chapitre suivant) |
| « `git branch --merged` liste… Tu peux en général supprimer celles-là avec `-d` sans rien perdre… » | f21 |
| « Parfois, les deux branches ont modifié différemment la même partie d'un même fichier… conflit » | f26 |
| « `ort` est la stratégie de fusion par défaut ; d'anciens tutoriels affichent `recursive`, son ancien nom » | f11, f12 |
| « L'option `--no-patch` masque le détail des modifications dans `git show`. La ligne `Merge:` donne les deux parents… » | f29, f28 |
| « Sans `--no-ff`, un `-m` sur une fusion fast-forward ne sert à rien, car aucun merge commit n'est créé » | f14, f27 |
| « Git 2.54.0 le signale : `Fast-forward (no commit created; -m option ignored)` » | relevé du 25 décembre 2026 |
| « Comme tous les commits de `main` étaient déjà dans sa branche, Git s'est arrêté tout de suite… » | f23 |
| « Cette branche n'a aucun lien avec un dépôt en ligne. Dans ce cas, `-d` ne la supprime que si… » | f20 |
| « Pro Git montre par exemple `error: The branch 'testing' is not fully merged.`… » | f31 |
| « N'utilise `-D` que si tu acceptes de perdre ce travail pour de bon. » | f22 |
| Sorties des exemples, des erreurs et du mini-exercice 2 | relevés du 25 décembre 2026 (Git 2.54.0) |

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md` (0 bloquant, 4 majeurs, 12 mineurs). Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre (`../regles-communes.md`) appliquées.

### Relevés refaits (règles communes 1, 2, 4, 7)
- Tous les relevés montrés ont été refaits le 25 décembre 2026 avec Git 2.54.0, dans un pseudo-terminal : `script -q /dev/null bash -v <bloc>.sh < /dev/null` (macOS ; sans `< /dev/null`, `script` échoue avec `tcgetattr/ioctl`). `\r` et les `^D` parasites de `script` retirés ; espaces de fin de ligne des graphes retirés.
- Configuration isolée (`GIT_CONFIG_GLOBAL`, `GIT_CONFIG_NOSYSTEM=1`) : `user.name = Aïcha Diallo`, `user.email = aicha@example.com`, `color.ui = never`, `core.pager = cat` (équivalent de `--no-color` et `--no-pager` dans un fichier de configuration), `LANG=C`. `HOME` pointé vers un dossier temporaire : `cd ~` y mène, et son chemin a été remplacé par `/home/awa` dans les transcriptions.
- Messages de commit et contenus accentués. Le pseudo-terminal ajoute la décoration `(HEAD -> main)` dans `git log` : la leçon l'explique en une phrase.
- Transcriptions et commandes copiées dans `audits/releves/` (`0-depot.txt` … `9-exists.txt`, et `commandes/`). Les fichiers de la première version (scratchpad) ne sont plus montrés.

### Corrections appliquées
- [majeur] `recursive` : « son ancien nom » remplacé par la phrase proposée (stratégie par défaut avant `ort` ; nom redirigé vers `ort` depuis Git 2.50, f12).
- [majeur] Limite de l'analogie : « Il déplace un pointeur, ou il enregistre un nouvel instantané relié aux deux branches » (f8).
- [majeur] `git branch --merged` : seules les branches sans étoile se suppriment sans risque ; l'étoile marque la branche courante, toujours listée (f21 ; relevé `5-err2.txt` : `* main`).
- [majeur] Dépôt : bloc de départ `cd ~`, `mkdir kara-fusionner`, `git init -b main` (règle commune 3, f32) ; conduite à tenir si `mkdir` répond `File exists` (relevé `9-exists.txt` ; seul « File exists » est commun aux messages de macOS et de GNU, le reste n'est pas montré). `-b main` rend inutile l'hypothèse `init.defaultBranch`.
- [mineur] « le demande » → « le conseille », puis « Sinon, fais d'abord un commit », renvoi à la leçon `stash` ; « non enregistrées dans un commit » (règle commune 5).
- [mineur] Éditeur : « quand Git crée un merge commit ». Non repris : « les lignes en # sont ignorées » (pas de citation dans les pages lues pour `git merge`, et la leçon est à 1 943 mots).
- [mineur] Condition de `-d` : phrase ajoutée sur la vérification dans la branche en ligne suivie (chapitre GitHub, f20).
- [mineur] Lignes `hint:` : une demi-phrase (règle commune 6) dit qu'elles peuvent manquer ou changer et qu'Awa n'a pas à lancer la commande proposée. La phrase sur l'ancien message de Pro Git (f31) est retirée : le cadre du chapitre traitera les versions.
- [mineur] Erreur « Already up to date » : petit bloc de sortie relevé (`4-err1.txt`), avec `git log --oneline -3` sur `main` au lieu de `ls` (sortie de `ls` différente entre macOS et Ubuntu).
- [mineur] Sous les exemples 1 et 2 : le chemin, le nom, l'adresse, la date et les identifiants seront ceux d'Awa (règle commune 4).
- [mineur] Exemple 3 : « son commit est fondu dans la ligne droite ».
- [mineur] Mini-exercice 1 : « combien de commits Git crée pendant la fusion » ; solution alignée.
- [mineur] Ancêtre commun : cas concret d'une ligne présente dans C4, absente de C3 ; seul C2 tranche (déduction pédagogique, sans renvoi).
- [mineur] Schéma : même code visuel dans les deux cas (cadre pointillé « main avant », cadre plein « main après »), légende des couleurs en bas, `prix-2027` nommé aussi dans le texte du cas 2. Éléments réduits (plus de nom `page-contact` dans le cas 1) ; il reste environ 11 éléments lisibles (rendu vérifié à 360 px avec `rsvg-convert`). Le sens des flèches et les noms de branches restent les miens, à harmoniser à l'assemblage (consigne de l'intégrateur).
- [mineur] Glossaire et `<Vocabulaire>` : merge commit « au moins deux parents (deux quand on fusionne une seule branche) » (f9, f33) ; fast-forward défini avec « pointeur », et « pointeur » employé partout dans la leçon (« étiquette mobile » ne reste que comme image).
- [mineur] Relevés copiés dans `audits/releves/` (fait, voir plus haut).
- Règle commune 8 : `-D` n'est plus présenté comme une perte « pour de bon » : « les commits de la branche ne seraient alors plus accessibles par un nom de branche », avec l'avertissement de prudence.

### Affirmations nouvelles ou modifiées

| Phrase (début) | Fait ou règle |
| --- | --- |
| « L'option `-b main` de `git init` nomme la première branche `main`. » | f32 |
| « Si `mkdir` répond `File exists`… choisis un autre nom » | règle commune 3 ; relevé `9-exists.txt` |
| « La documentation de Git le conseille… revenir en arrière après un conflit peut devenir difficile » | f24, f25 |
| « D'anciens tutoriels, comme Pro Git, affichent `recursive`… Depuis Git 2.50, ce nom désigne `ort`. » | f12 |
| « Quand ta branche suivra une branche en ligne… Git vérifiera plutôt la fusion dans cette branche-là. » | f20 |
| « Celles qui n'ont pas l'étoile `*` peuvent en général être supprimées sans risque… » | f21 |
| « L'étoile marque ta branche courante, qui apparaît toujours dans cette liste. » | relevé `5-err2.txt` (`* main`) |
| « Entre parenthèses, Git indique les branches posées sur un commit ; `HEAD -> main`… » | constat des relevés ; HEAD vient de la leçon `branches` |
| « Le message propose `-D`, qui force la suppression. » | f22 |
| « Les commits de la branche ne seraient alors plus accessibles par un nom de branche. » | règle commune 8 |
| « il a au moins deux parents (deux quand on fusionne une seule branche) » (Vocabulaire) | f9, f33 |

### Refusé
- Aucune correction refusée. Une suggestion non reprise : les lignes `#` ignorées dans le message (voir plus haut).

### Longueur
- 1 943 mots après corrections (1 873 avant). Coupes pour compenser : deuxième paragraphe du problème raccourci, une phrase du paragraphe sur `--no-ff` retirée, phrase sur l'ancien message de Pro Git retirée.

## Corrections (relecture élève) — 2026-12-25

Rapport : `../relecture-eleve-chapitre-7.md`, point mineur 14.

- Sens des flèches du schéma aligné sur la leçon `branches` (et Pro Git) : chaque flèche va d'un commit vers son parent. Dans le SVG, `marker-end` remplacé par `marker-start` sur les 7 liens entre commits ; M a maintenant deux flèches, vers C3 et C4. Version d'avant : `brouillons/fusionner-schema-v2.svg`.
- Phrase de la leçon : « Comme dans la leçon précédente, chaque flèche va d'un commit vers son parent. » (remplace « Les flèches vont du commit le plus ancien vers le plus récent. »).
- Texte alternatif et `<desc>` du SVG mis à jour (sens des flèches, deux flèches de M ; légende du texte alternatif alignée sur celle du schéma : « bleu pour les commits de main »).
- Rendu revérifié à 360 px avec `rsvg-convert` : flèches lisibles, texte de 14,4 px.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| fast-forward (le) | A | avance rapide | Fusion où Git avance seulement le pointeur de la branche courante jusqu'au commit fusionné, sans créer de commit, car cette branche n'a pas bougé | « fast-for-oueurd » | 0.2 |
| merge commit (le) | A | commit de fusion | Commit créé par `git merge` quand les branches ont divergé (ou avec `--no-ff`) ; il a au moins deux parents (deux quand on fusionne une seule branche) | « meurdj ko-mit » | 0.2 |
