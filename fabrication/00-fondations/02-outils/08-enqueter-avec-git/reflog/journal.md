# Journal de fabrication — `0.2/reflog`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées : « git reflog documentation HEAD@{n} expire », « Pro Git français maintenance et récupération reflog récupération de données », « Pro Git sélection des versions raccourcis RefLog HEAD@{5} », « "Les tripes de Git" "Maintenance et récupération" git-scm.com book fr » (pour l'URL exacte), « git gc documentation gc.reflogExpire 90 days gc.reflogExpireUnreachable 30 days ».
- Pages lues avec `lire_page.py` le 2026-12-26 : `git-scm.com/docs/git-reflog` (ce que note le reflog, `HEAD@{2}`, durées d'expiration), Pro Git fr « Sélection des versions » (section « Raccourcis RefLog » : `HEAD@{n}`, local, quelques mois, PowerShell), Pro Git fr « Maintenance et récupération de données » (récupération après `reset --hard` et `branch -D`, `git branch recover-branch ab1afef`, `.git/logs/`), `git-scm.com/docs/git-gc` (ménage automatique, `gc.reflogExpire*`, objets gardés grâce aux reflogs).
- Pages déjà dans le cache, ouvertes et citées avec leur date de lecture : `git-scm.com/docs/git-branch` (lue le 2026-12-25 : `git branch <nom> <start-point>`, reflog supprimé avec `-d`/`-D`, reflogs activés par défaut), `git-scm.com/docs/gitrevisions` (lue le 2026-12-25 : `<refname>@{<n>}`), Pro Git fr « Reset démystifié » (lue le 2026-12-23 : `--hard` détruit des données non enregistrées dans un commit ; un commit se retrouve par le reflog).

### Écarté
- `git-scm.com/docs/git-reflog/fr` : traduction de la page anglaise, je cite l'original.
- Pages de tutoriels (Atlassian fr, DataCamp, OpenReplay, LabEx, Coddy, Elephorm, stackharbor) : la documentation officielle et Pro Git suffisent ; certaines sont des fermes de contenu.
- Miroirs (kernel.org, manpages.debian.org, code.googlesource.com, opensource.apple.com) : mêmes textes, versions parfois anciennes.
- `git fsck --full` (Pro Git, dernier recours quand le reflog est vide) : hors niveau et hors périmètre.

### Doutes
- La page `git-gc` affiche « last updated in 2.98.0 », comme d'autres pages de git-scm.com relevées au chapitre 7 : numérotation étonnante, sans effet sur la leçon.
- Les durées (90 et 30 jours) sont celles des réglages par défaut de `git reflog expire`, qui passe par `git gc`. Je n'ai pas de source sur la fréquence réelle de `git gc` automatique : la leçon dit seulement « parfois ».

## Extraction — 2026-12-26

### Décisions
- 30 faits, chacun avec sa citation exacte ; `sources.py` : 0 bloquant.
- f9 (causes habituelles de perte) et f11 (« Souvent, la manière la plus rapide ») sont gardés pour la trace, mais non utilisés dans la leçon.
- f30 (comparaison de Pro Git avec l'historique du shell) : gardé, non utilisé ; j'ai préféré une analogie que tous les lecteurs connaissent (journal des appels du téléphone).

### Écarté
- `git reflog expire`, `delete`, `drop`, `git log -g`, `@{-1}`, `master@{yesterday}` : hors du périmètre (8.3 ne demande que `git reflog`, `HEAD@{n}`, la récupération et les limites).

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Ordre : le problème (Koffi efface le commit des horaires), dépôt d'essai, pourquoi le commit semble perdu (plus aucune branche ne mène à lui), le reflog (ce qu'il note, où il est rangé), l'analogie, lire `git reflog` (tableau des quatre parties, `HEAD@{n}`, numéros qui glissent), redonner un nom (`git branch <nom> <hash>`), schéma, 2 exemples (`reset --hard`, puis `branch -D`), les trois limites, 2 erreurs, 2 mini-exercices.
- Pour remettre `main` sur le commit retrouvé, je passe par `git merge recup-horaires` (fast-forward, leçon `fusionner`) plutôt que par un second `git reset --hard <hash>` : aucune commande qui efface, et la règle commune 12 n'a pas à être rappelée une deuxième fois.
- Analogie : le journal des appels du téléphone (le contact supprimé = le nom de branche ; le numéro resté dans la liste = le hash dans le reflog). Trois limites, qui annoncent les trois limites du reflog : local, s'efface avec le temps, ne contient pas ce qui n'a jamais eu lieu (travail non enregistré dans un commit).
- Règle commune 8 : « n'est plus accessible par un nom de branche » partout ; « rien ne permet de la récupérer » seulement pour les modifications non enregistrées dans un commit, car Pro Git le dit (f19).
- Règle commune 12 : `git status` avant chaque `reset --hard` et chaque `branch -D` des exemples et du mini-exercice 2 ; ce qui est effacé est dit avant (commit des horaires sorti de `main`, étiquette `page-galerie` et son reflog).
- Termes : un seul terme nouveau en gras, **reflog** (catégorie A). `HEAD`, `hash`, `branche`, `commit`, `stash`, `fast-forward`, `merge commit` sont déjà au glossaire et déjà enseignés.

### Écarté
- `git fsck` et les objets « dangling » : hors niveau.
- `git log -g` : même information que `git reflog`, une commande de plus sans besoin.
- `ORIG_HEAD` : vu au chapitre 7 (rebase), hors périmètre ici.
- Fixer les dates des commits (règle 14) : la sortie de `git reflog` n'affiche pas de date, inutile ici.

### Doutes
- `git log --oneline main..page-galerie` est cité comme « vu dans la leçon sur les branches » : je l'ai trouvé dans `cours/07-les-branches.mdx` (ligne 125, notion `branches`).

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, vers 6 h (heure de Lomé), dans le dossier temporaire `ch8-reflog/` (hors du dépôt), avec **Git 2.54.0** (`git --version`) sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`), `LANG=C LC_ALL=C TZ=Africa/Lome`, couleurs coupées (`color.ui = never`) et sans pager (`core.pager = cat`) dans un fichier de configuration propre au relevé (`GIT_CONFIG_GLOBAL`), `HOME` du relevé pour que `cd ~` y mène. `user.name` et `user.email` réglés en local dans le dépôt (sans `--global`) : Koffi Mensah <koffi@example.com> pour l'exemple 1 et les erreurs, Aïcha Diallo <aicha@example.com> pour l'exemple 2 et le mini-exercice 2. Aucun nom n'apparaît dans les sorties montrées.
- Un seul dépôt `kara-reflog`, construit de bout en bout par un seul lancement (`tout.sh` enchaîne `ex1`, `ex2`, `err1`, `err2`, `mini2`) : tous les hash de la leçon viennent de ce lancement. Transcription complète, chemins remplacés par `/home/awa/…`, dans `audits/releves/releve-complet.txt` ; scripts dans `audits/releves/scripts/` (chemin du dossier temporaire remplacé par `<dossier-temporaire>`). La ligne `Initialized empty Git repository in …` n'est pas montrée dans la leçon.
- Sous macOS, l'erreur 1 a été préparée avec `sed -i '' 's/2 500/2 700/' catalogue.md` ; la leçon ne montre pas cette commande (Koffi « a changé le prix »), seulement les sorties de `git reflog -2`, qui n'en dépendent pas.
- `ls` remplacé par `cat horaires.md` : sous macOS, `ls` sépare les colonnes par des tabulations, alors que la version d'Ubuntu met des espaces ; le message de `cat` pour un fichier absent (`No such file or directory`) est le même.
- Constats du relevé dits comme tels : Git écrit `checkout: moving from … to …` même après `git switch` ; `HEAD@{1}` passe tel quel dans `bash` (relevé fait avec `bash`, qui n'a rien changé aux accolades) ; `git reflog show page-galerie` échoue après `-D` (`fatal: ambiguous argument`), et `ls .git/logs/refs/heads` ne montre plus que `main` (relevé non montré, confirme f16) ; `Deleted branch page-galerie (was c577c81).` donne le hash.
- Exemple 2 : la première sortie est un extrait annoncé comme tel (lignes du commit remplacées par `…`).
- Erreur 2 : `git branch -d recup` réussit parce que `recup` pointe sur `e915b2c`, déjà dans `main` (relevé : `Deleted branch recup (was e915b2c).`). La phrase « Cette fois, Git créera un merge commit, car `main` a avancé » est une déduction de la leçon `fusionner` (`main` a reçu « Page contact » après `e915b2c`) ; je n'ai pas relevé cette fusion.
- Schéma `assets/reflog-schema.svg` : 7 éléments (légende, étiquette `main (HEAD)`, trois commits, commit en pointillés « aucune branche », reflog de HEAD avec la ligne `HEAD@{1}` encadrée, flèche vers le commit, commande `git branch`). Texte à 28 px dans un `viewBox` de 720 de large (14 px à 360 px), rendu vérifié avec `rsvg-convert -w 360`. Le sens n'est pas porté par la couleur seule : pointillés + mention « aucune branche », cadre + flèche. Hash et numéros identiques à ceux de l'exemple 1. Le texte alternatif n'écrit pas les accolades (MDX) : il dit « position 0 », « position 1 »…
- Transparence (règle 11 de `commun.md`) : j'ai ouvert `outils/contenu.py` pour savoir comment il compte les mots (il ne les affiche pas quand tout passe) et j'ai importé `nb_mots`, `sans_code` et `phrases` dans un petit calcul : 1 687 mots de prose. Conclusion : longueur dans la cible ; les « phrases » de plus de 20 mots trouvées par ce calcul sont deux phrases collées quand une phrase commence par du code (le code est retiré avant le découpage) ; chacune fait moins de 20 mots.
- Alertes `fait-sans-renvoi` de `sources.py` (11) : toutes portent sur la date de mes propres relevés (« sortie relevée le 26 décembre 2026 », « constaté le … ») ou sur un prix du fil rouge (« 2 500 FCFA », inventé et déclaré tel). Pas de source externe possible ni utile.
- Paragraphes « D'abord / Ensuite / Enfin » des limites : j'avais mis leurs débuts en gras ; `tableau_faits.py` les prenait pour des termes du glossaire. Je les ai écrits en texte normal (le gras ne servait qu'à la mise en page).

### Écarté
- Montrer `git show HEAD@{1}` en entier : sortie longue (auteur, date, diff) ; `git log --oneline -1 HEAD@{1}` suffit pour vérifier.
- `git reset --hard <hash>` pour ramener `main` : écarté au profit de la fusion fast-forward (voir Plan).

### Doutes
- Messages en français : si Ubuntu est réglé en français, Git peut traduire ses messages ; le cadre du chapitre le dira (règle commune 6).
- Version de Git d'Awa (Ubuntu 26.04 : Git 2.53, d'après la règle commune 6) : la ligne `hint: Disable this message with "git config set advice.forceDeleteBranch false"` peut manquer ou changer ; le texte du reflog (`commit:`, `reset: moving to`, `checkout: moving from`) n'a pas été relevé sur 2.53.
- La phrase « `git gc` peut alors le supprimer » est une déduction (f26 : `git gc` supprime des objets inatteignables ; f28 : il garde ceux que citent les reflogs) ; elle est écrite comme telle dans la leçon.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Plus aucune branche ne mène au commit des horaires. `git log` ne peut donc plus le trouver » | f10 |
| « Pourtant, le commit existe encore dans la base de Git » | déduction de f10 et f12 (Pro Git le récupère), pas de renvoi propre |
| « Chaque fois que `HEAD` change de place, Git y ajoute une ligne. C'est le cas à chaque commit et à chaque changement de branche » | f3 |
| « Un reset ou une fusion y laissent aussi leur ligne, comme tu le verras dans les sorties » | relevé du 26 décembre 2026 (`reset: moving to`, `merge recup-horaires: Fast-forward`) |
| « Chaque branche a aussi son propre journal : il note quand son bout a bougé, dans ton dépôt local » | f1 |
| « Pro Git en français dit « journal des références » » | citation de f3 (« le journal des références (reflog) ») |
| « Git le garde pour les derniers mois, en arrière-plan » | f2 |
| « Dans un dépôt normal, il est activé par défaut » | f17 |
| « Il est rangé dans le dossier caché `.git/logs/` » | f18 |
| « `git reflog`, sans rien d'autre, montre le journal de `HEAD` » | f4 |
| « `HEAD@{2}` veut dire « là où était `HEAD` il y a deux déplacements » » | f5 |
| « Le nombre entre accolades compte donc les positions précédentes » | f6 |
| « `git show HEAD@{1}` affiche ce commit » | f7 |
| « `git reflog` accepte aussi les options de `git log` » | f8 ; « `git reflog -3` » vérifié par relevé |
| « Attention, les numéros glissent… » | déduction de f5/f6, montrée par les relevés (exemple 1 puis mini-exercice 1, erreur 2) |
| « Git écrit `checkout` même si tu as tapé `git switch` » | relevé du 26 décembre 2026 |
| « Dans le terminal Ubuntu, tape `HEAD@{1}` tel quel » | relevé dans `bash` (constat, pas de source) |
| « Sous PowerShell de Windows, les accolades sont spéciales : … entre guillemets » | f29 |
| « `git branch recup-horaires e915b2c` crée une branche… Le commit est de nouveau accessible par un nom de branche » | f12, f13 (renvoi pro-git-recuperation) ; f14 |
| « Cette commande ne te fait pas changer de branche » | f15 |
| « Un `git merge recup-horaires` fait donc un fast-forward » | leçon `fusionner` + relevé (`Fast-forward`) |
| « Son propre reflog part avec elle » | f16 ; relevé (`git reflog show page-galerie` échoue) |
| « Le reflog de `HEAD` l'a donc noté, en `HEAD@{1}` » | f3, f4 + relevé |
| « Aïcha lancera `git log --oneline main..page-galerie`… » | leçon `branches` (déjà enseigné) |
| « Si `--hard` l'écrase, rien ne permet de la récupérer. C'est l'un des très rares cas où Git détruit vraiment des données » | f19, f20 |
| « Une copie du dépôt sur un autre PC a son propre reflog, vide au départ » | f21 |
| « Par défaut, Git retire les entrées de plus de 90 jours. Les entrées vers un commit sorti de sa branche partent plus tôt, après 30 jours » | f23, f24 (renvoi doc-git-reflog en fin de la seconde phrase) |
| « Ce ménage est fait par `git gc`, que Git lance parfois tout seul » | f25 (doc-git-reflog), f26, f27 (renvoi doc-git-gc en fin de la phrase suivante) |
| « `git gc` fait très attention à garder les commits que le reflog cite encore » | f28 |
| « Une fois l'entrée partie, un commit sans branche n'est plus protégé » | déduction, écrite comme telle dans la leçon |
| Erreur 1, « `--hard` a écrasé le fichier, et Git ne peut pas la retrouver » | f19 |
| Erreur 2, « `HEAD@{1}` désigne maintenant la position juste après le reset » | relevé du 26 décembre 2026 (`git reflog -3`) |
| Erreur 2, « `-d` la supprime sans rien perdre » | relevé (`Deleted branch recup (was e915b2c).`) ; leçon `branches` |
| Mini-exercice 1, « Le hash d'une ligne est la position de `HEAD` juste après l'action » | relevé (ligne `reset: moving to HEAD~1` sur `cc4c15d`) |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/releve-complet.txt` |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Règles communes : `../regles-communes.md` (dont la nouvelle règle 17).

### Relevé refait
- Un seul nouveau lancement le 26 décembre 2026 vers 6 h 30 (Git 2.54.0, pseudo-terminal, `LANG=C`, `TZ=Africa/Lome`), dans l'ordre exact de la leçon : dépôt d'essai, exemple 1, exemple 2, **mini-exercice 2 juste après l'exemple 2**, puis les deux erreurs (scénarios du relevé, non joués par Awa), la fusion de l'erreur 2 (`GIT_EDITOR=true`) et un `git clone`. Tous les hash de la leçon et du schéma viennent de ce lancement (remplacés par position : `e915b2c`→`91615ff`, `cc4c15d`→`4583ee9`, `45e2965`→`5ae7fa5`, `c577c81`→`7a1c10d`, `fb7f5f0`→`595c853`, `c6aa35e`→`862a2de`). Chaque ligne des blocs `text` a été retrouvée dans `audits/releves/releve-complet.txt` (petit script de comparaison). Scripts mis à jour dans `audits/releves/scripts/` (`cd ~/kara-reflog` en tête des exemples 1 et 2 et du mini-exercice 2, `git log --oneline -2 page-galerie`, nouveaux `ERR2d` et `clone.sh`).

### Changements (rapport de l'expert)
- [majeur] `cd ~/kara-reflog` en tête des blocs de l'exemple 1, de l'exemple 2 et de la solution du mini-exercice 2 ; « ou dans le dossier au nom que tu as choisi » (exemple 1, consigne du mini-exercice 2). Verdict ajouté : « `git status` doit afficher `nothing to commit, working tree clean`. Sinon, arrête-toi : fais d'abord un commit, ou un `git stash`… ».
- [majeur] Limite 1 : « n'a pas de ligne dans le reflog. Si `--hard` l'écrase, le reflog ne peut pas te la rendre. » (au lieu de « rien ne permet de la récupérer »). `git fsck` n'est pas enseigné. Erreur 1 : précision « ni même passée par `git add` », qui garde le cas où Pro Git dit « rien n'aurait pu être récupéré » (f19).
- [majeur] Erreur 2 : sortie de `git reflog -3` montrée (relevé `ERR2b`), phrase « La pommade est en `595c853`… », « Dans un cas réel, prends le hash de ta ligne `commit:` du commit perdu », et « Il ouvre ton éditeur pour le message de fusion : garde-le, enregistre et quitte » (relevé `ERR2d` : `hint: Waiting for your editor to close the file...`, `Merge made by the 'ort' strategy.`). « Git créera » → « Git crée » (relevé).
- [majeur] Mini-exercice 2 : nouvelle sortie relevée sur le parcours exact d'Awa ; la solution dit que la dernière commande montre ensuite `Horaires du marché` avec `(HEAD -> main)`.
- [mineur] `git gc` : la phrase méta (« déduction ») est supprimée ; nouveau fait f31 (`gc.pruneExpire` : « When git gc is run, it will call prune --expire 2.weeks.ago »), renvoi `[^doc-git-gc]` en fin de phrase ; « parfois » → « quand le dépôt a beaucoup grossi » (f27).
- [mineur] 30 jours : « Ces jours se comptent depuis la date de la ligne, pas depuis le reset. Pour un vieux commit, il reste peut-être peu de temps. » (f24 : « older than <time> »).
- [mineur] Clone : « Au départ, il ne contient qu'une ligne, `clone: from …` (constaté le 26 décembre 2026) » (relevé `CLONE`), au lieu de « vide au départ ». Le renvoi Pro Git reste sur le caractère local.
- [mineur] « en général activé par défaut » (f17, « usually »).
- [mineur] « Chaque fois que Git met `HEAD` à jour, il y ajoute une ligne. Il le fait même si `HEAD` reste sur le même commit. » ; tableau : « Position » = nombre de mises à jour, « Action » = `commit:`, `reset:`, nouvelle ligne « Détail » (`moving to HEAD~1`) ; explication de `(HEAD -> main)` sur plusieurs lignes.
- [mineur] `-d` refuse « car le commit de la galerie n'est pas dans `main`, la branche où elle se trouve » (nouveau fait f32, git-branch : « fully merged in its upstream branch, or in HEAD if no upstream was set »).
- [mineur] Exemple 2 : « Chez toi, prends le hash de ta ligne `commit: Galerie photos du marché`. »
- [mineur] Exemple 2 : `git log --oneline -2 page-galerie` désormais relevé tel quel.
- Point 4 de l'expert (glossaire) : définition « chaque mise à jour de `HEAD` et des branches » dans le Vocabulaire, « À retenir » et la ligne « Glossaire proposé ».

### Règle commune 17
- Pages versionnées lues le 26 décembre 2026 : `git-scm.com/docs/<commande>/2.53.0` redirige vers la dernière version modifiée avant 2.53 : `git-reflog/2.51.1`, `git-gc/2.52.0`, `git-branch/2.51.0`, `gitrevisions/2.42.0` (pages de redirection gardées dans le cache ; cibles lues avec `lire_page.py`). Comparaison du corps avec les pages générales : `git-reflog` identique ; `git-gc` seulement des retours à la ligne ; `git-branch` : la page générale ajoute `--forked` et `--delete-merged`, absents de 2.51 et non utilisés ; `gitrevisions` : différences sur `@{push}`, non utilisé. Aucun fait cité ne change. `sources.yaml` et les notes de bas de page citent maintenant les pages versionnées (avec « valable pour Git 2.53 »), toutes les citations retrouvées par `sources.py`.

### Contrôles
- `contenu.py --executer` : 0 bloquant, 0 alerte ; `sources.py` : 0 bloquant, 13 alertes `fait-sans-renvoi` (dates de mes relevés et constats, prix inventé du fil rouge) ; `tableau_faits.py` : 20 renvois, 1 terme hors glossaire (`reflog`, ligne proposée), 0 sortie sans date. Longueur mesurée avec les fonctions de `contenu.py` : 1 849 mots de prose.

### Corrections refusées
- Aucune.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-8.md`.

- Gênant 1 (exemple 2) : le bloc est coupé en deux. `git reflog -3` et `git reflog show page-galerie` d'abord, avec leur sortie ; puis la consigne « Chez toi, remplace `7a1c10d` par le hash de ta ligne `commit: Galerie photos du marché` », **avant** le bloc `git branch page-galerie 7a1c10d` / `git log --oneline -2 page-galerie` et sa sortie. Les sorties sont celles du relevé déjà gardé (`releve-complet.txt`, EX2b et EX2c), seulement découpées. Le message d'échec cité (`fatal: not a valid object name: '7a1c10d'`) est relevé le 26 décembre 2026 dans un dépôt neuf (Git 2.54.0, pseudo-terminal) : `audits/releves/releve-mauvais-hash.txt`. Même logique dans le mini-exercice 2 : la phrase sur le hash est passée avant le bloc de la solution. L'exemple 1 avait déjà sa consigne avant le bloc qui utilise le hash.
- Mineur 6 (erreur 1) : je garde la sortie relevée, car refaire le relevé dans un autre ordre aurait changé tous les hash du mini-exercice 2. J'ajoute sous la sortie : « La seconde ligne dépend de ce que Koffi a fait juste avant : il revenait d'une autre branche, `page-equipe`. Chez toi, elle sera différente. »
- Contrôles : `contenu.py --executer` 0 bloquant, 0 alerte ; `sources.py` 0 bloquant, 15 alertes `fait-sans-renvoi` (dates de relevé et prix inventé) ; `tableau_faits.py` : 20 renvois, 0 terme hors glossaire, 0 sortie sans date. 1 895 mots de prose.
- Aucune correction refusée.

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| reflog (le) | A | journal des références (Pro Git en français), *reference log* | Journal local où Git note chaque mise à jour de `HEAD` et des branches ; `git reflog` l'affiche et `HEAD@{n}` désigne la n-ième position précédente. Ses entrées expirent | « ref-log » | 0.2 |

## Harmonisation des notes par l'intégrateur — 2026-12-26

- La note `[^doc-gitrevisions]` reprend mot pour mot celle de la leçon `git-log-avance` (même page versionnée), pour qu'une seule définition existe dans le chapitre assemblé.
