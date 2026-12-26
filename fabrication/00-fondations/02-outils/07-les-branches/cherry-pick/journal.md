# Journal de fabrication — `0.2/cherry-pick`

Auteur : sous-agent `redacteur-lecon` (Claude Code), le 25 décembre 2026.

## Recherche — 2026-12-25

### Décisions
- Recherches (WebSearch) : « git cherry-pick documentation » (git-scm.com), « Pro Git cherry-pick picorage livre français », « git-scm book fr v2 "Maintenance d'un projet" cherry-pick ».
- Pages lues avec `lire_page.py` le 25 décembre 2026 (sauf mention) :
  - `https://git-scm.com/docs/git-cherry-pick` (documentation officielle, page mise à jour pour Git 2.98.0 le 2026-12-21) : description, `-x`, conflits, `--continue`, `--abort`, `--skip`, plusieurs commits ;
  - `https://git-scm.com/docs/gitglossary` : définition de « cherry-picking » ;
  - `https://git-scm.com/docs/gitrevisions` : notation `r1..r2` (pour `git log --oneline main..catalogue`) ;
  - Pro Git en français, « Maintenance d'un projet » (section « Gestion par rebasage et sélection de commit ») : picorage, nouveau SHA-1, cas d'usage ;
  - Pro Git en français, annexe « Patchs » : cherry-pick contre fusion, rebase = cherry-pick automatisé ;
  - Atlassian, tutoriel « Git cherry-pick » en français : hotfix, doublons, ne remplace pas merge ou rebase, `git log` pour trouver le hash.
- Pro Git est sous CC BY-NC-SA 3.0 : seulement paraphrasé, aucun schéma repris.

### Écarté
- `https://git-scm.com/docs/git-log` (déjà en cache du 23 décembre) : `gitrevisions` suffit pour la plage `main..catalogue`, et `--oneline` est déjà enseigné (`historique`).
- Traduction française de la page de manuel (`git-cherry-pick/fr`) : la version anglaise est la référence à jour ; pas besoin d'un libellé d'interface.
- Documentation GitHub Desktop (cherry-pick dans une interface graphique) : hors périmètre (terminal).

### Doutes
- La licence du tutoriel Atlassian n'apparaît pas dans le texte lu : notée « inconnue ». La leçon ne fait que paraphraser trois faits courts.

## Plan — 2026-12-25

### Décisions
- Fil rouge : Koffi corrige le prix du savon sur sa branche `catalogue` inachevée ; la présidente veut la correction sur `main` tout de suite. C'est exactement le cas « correctif urgent » d'Atlassian et « n'en intégrer qu'un seul » de Pro Git.
- Trois exemples qui montent : (1) un commit ; (2) deux commits non consécutifs ; (3) un conflit, résolu avec `--continue`, et `--abort`. L'option `-x` est montrée à part, sur une branche `version-1` du site livré, pour respecter la documentation : `-x` est déconseillé depuis une branche privée et utile entre branches que d'autres suivent. Montrer `-x` sur la branche privée `contact` d'Aïcha aurait contredit la source.
- Analogie : recopier une recette dans un autre cahier (nouvelle page, autre numéro). Limite : la recette qui renvoie à une page non recopiée, reliée à l'erreur « modify/delete ».
- Deux erreurs relevées en vrai : dossier de travail pas propre ; commit qui dépend d'un commit non repris.
- La section « Cherry-pick ou fusion ? » montre un vrai doublon dans `git log` après une fusion ultérieure.

### Écarté
- Les plages `A..B` passées à `git cherry-pick` : la documentation les décrit, mais le piège « A est exclu » demande une explication de plus. Lister les hash suffit à l'objectif.
- `-n` / `--no-commit`, `-e`, `-m` (commit de fusion), `--ff`, `--empty`, stratégies `-X` : trop avancés pour l'étape 0.
- `git log --graph` pour montrer le doublon : peut-être pas encore enseigné ; `git log --oneline` suffit.

### Doutes
- Je suppose que la leçon `branches` enseigne `git switch` (et non `git checkout`). Si elle enseigne `checkout`, il faudra harmoniser à l'intégration.
- Je suppose que la leçon `fusionner` enseigne `git merge <branche>`.

## Rédaction — 2026-12-25

### Décisions
- Relevés faits le 25 décembre 2026 avec `git version 2.54.0`, sous macOS, dans le dossier temporaire (hors dépôt de la formation), dépôts `site-kara` et `doublon`. Identité locale : `Koffi Mensah <koffi@example.com>` et `Aïcha Traoré <aicha@example.com>` (`git config` sans `--global`), `init.defaultBranch` à `main`, `core.editor` à `true` pour que `--continue` et `git merge` n'attendent pas un éditeur (chez Awa, nano s'ouvre : la leçon dit quoi faire). Aucun chemin `/Users/…` ni nom de machine n'apparaît dans les sorties montrées.
- Les fichiers d'exemple ont été modifiés avec `printf` et `sed -i ''` (syntaxe macOS) : ces commandes ne sont pas montrées dans la leçon, seules les commandes Git le sont.
- Toutes les sorties de la leçon sont recopiées des relevés, sans retouche. Les sorties coupées sont annoncées comme « extrait » ou « début de la sortie ».
- Constats tirés des relevés, écrits comme constats dans la leçon : la ligne `Date:` affichée par le cherry-pick donne la date d'auteur du commit d'origine (vérifié avec `git log --format='%ad | %cd'` : date d'auteur gardée, date de commit nouvelle) ; une ligne `Author:` apparaît quand l'auteur d'origine n'est pas la personne qui fait le cherry-pick ; `git cherry-pick --abort` n'affiche rien ; après `--abort` d'une série de deux commits dont le second est en conflit, le premier commit repris disparaît aussi (vérifié, réponse du mini-exercice 2).
- Contradiction source / relevé : la documentation dit que la ligne `-x` n'est ajoutée qu'aux cherry-picks sans conflit. Avec Git 2.54, après un conflit résolu et `--continue`, la ligne « (cherry picked from commit …) » était bien dans le message. La leçon donne les deux et conseille de vérifier avec `git log -1`.
- Incident de relevé : un premier essai d'`--abort` a laissé des marqueurs de conflit dans `prix.md`, parce que j'avais coupé la sortie de `git cherry-pick` avec `| head -3` (Git interrompu en pleine écriture). Refait sans tube : `--abort` revient proprement à l'état d'avant. Seul le second relevé est utilisé.
- J'ai ouvert `outils/contenu.py` et `outils/production/sources.py` pour savoir comment le nombre de mots est mesuré (`nb_mots` sur la notion sans code ni renvois) et quels champs `sources.yaml` exige. Conclusion : j'ai mesuré la longueur avec la même fonction (1 870 mots après les dernières retouches) et corrigé 8 phrases de plus de 20 mots ; je n'ai rien adapté d'autre au détecteur.
- Schéma `assets/cherry-pick-schema.svg` : rendu vérifié à 360 px de large sur fond clair et sur fond sombre (`rsvg-convert`), texte lisible ; le commit repris et sa copie sont en orange et désignés aussi par le texte « correctif » et « cherry-pick : nouveau hash » (la couleur ne porte pas seule le sens).

### Écarté
- Expliquer pourquoi le hash change par le parent du commit : aucune page lue ne le dit ici ; la leçon reprend l'explication de Pro Git (dates d'application différentes).
- Annoncer la version de Git d'Ubuntu (WSL) : aucune page lue. La leçon dit seulement que le texte des lignes `hint:` peut changer avec une autre version.

### Doutes
- Les lignes `hint:` (dont `git config set advice.mergeConflict false`) peuvent différer sur une version de Git plus ancienne, comme celle d'Ubuntu ; la leçon le signale sans préciser.
- La phrase « la ligne -x était présente après un conflit résolu » repose sur un seul relevé avec Git 2.54 ; à confirmer par le relecteur expert si besoin.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Fusionner la branche catalogue prendrait toutes ses modifications… » | f8 |
| « Dans Git, git cherry-pick extrait le changement d'un commit existant. Il l'enregistre… au bout de la branche… » | f1 |
| « Pro Git le juge très utile dans un cas précis… n'en intégrer qu'un seul » | f6 |
| « Un correctif urgent… peut être repris directement sur la branche principale » | f24 |
| « Elle désigne les commits que l'on atteint depuis catalogue, sauf ceux… depuis main » | f22 |
| « Git prend le changement apporté par ce commit… Puis il essaie de l'appliquer… » | f5 |
| « Il crée un nouveau commit pour chaque commit repris » | f2 |
| « Le changement est le même, mais le hash est nouveau. Pro Git l'explique par la date… » | f4 |
| « Le commit d'origine, lui, ne bouge pas… » | relevé (exemple 1, `git log --oneline catalogue`) |
| « Avant de lancer la commande, ton dossier de travail doit être propre… » | f3 |
| « Git applique le changement de chacun et crée un nouveau commit par commit nommé » | f2 |
| « Par défaut, il ne prend pas les commits situés entre eux… » | f10 |
| « Écris les hash du plus ancien au plus récent… » | déduction (conseil), sans renvoi |
| « L'option -x ajoute une ligne à la fin du message, qui nomme le commit d'origine » | f12 |
| « La documentation la déconseille quand tu reprends un commit de ta branche privée… » | f13 |
| « Elle peut servir entre deux branches que d'autres personnes voient… ancienne version » | f14 |
| « La documentation précise que cette ligne n'est ajoutée qu'en l'absence de conflit » | f12 |
| « Pourtant, avec Git 2.54, elle était présente après un conflit résolu » | relevé du 25 décembre 2026 |
| « La branche et HEAD… restent sur le dernier commit réussi » | f15 |
| « Les fichiers sans problème sont déjà mis à jour » | f17 |
| « Les fichiers en conflit contiennent la description du conflit, entre les marqueurs… » | f16 |
| « Soit tu résous le conflit, tu fais git add…, puis git cherry-pick --continue » | f18 (et lignes `hint:` du relevé pour `git add`) |
| « Soit tu abandonnes avec git cherry-pick --abort : Git revient à l'état d'avant » | f19 |
| « Dans l'exemple de la documentation, il garde aussi les modifications locales… » | f20 |
| « Une troisième option, --skip, saute le commit en cours et passe aux suivants » | f21 |
| « Git ouvre alors ton éditeur avec le message du commit, et affiche hint: Waiting… » | relevé dans un vrai terminal (`script`, `GIT_EDITOR='head -3'`) : Git affiche `hint: Waiting for your editor to close the file...` puis ouvre l'éditeur sur le message « Nouveau prix du beurre : 2 700 FCFA » suivi de `# Conflicts:` ; sans terminal, Git n'ouvre pas d'éditeur. Raccourcis nano : leçon `nano` |
| « Lors de notre essai, cette commande n'a rien affiché… working tree clean » | relevé |
| « Il ne doit pas remplacer une fusion ou un rebase » | f26 |
| « Il peut aussi créer des doublons, et on lui préfère souvent une fusion classique » | f25 |
| « Le même changement apparaît deux fois, sous deux hash… sans conflit » | relevé (dépôt `doublon`) |
| « Pour toute la branche, quand elle est prête, fusionne-la » | f8 |
| « Pro Git le décrit d'ailleurs comme un cherry-pick automatisé » | f9 |
| Erreur 1 : « Le dossier de travail doit être propre avant un cherry-pick » | f3 ; message relevé |
| Erreur 2 : cause « modify/delete » | déduction à partir du message relevé ; correction vérifiée par relevé |
| Mini-exercice 2, réponse 2 : « même le premier commit… disparaît » | f19 + relevé |
| Mini-exercice 2, réponse 3 | f15 + relevé |

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md` (0 bloquant, 5 majeurs, mineurs). Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre appliquées : `../regles-communes.md`.

### Nouveaux relevés
- Tous les relevés ont été refaits le 25 décembre 2026 avec Git 2.54.0, dans un pseudo-terminal (`script -q /dev/null`), couleurs coupées et pager `cat` (dans un `.gitconfig` du faux dossier personnel du relevé), `\r` retirés. Transcriptions gardées dans `audits/releves/` (chemin du relevé remplacé par `/home/awa`).
- Dépôt neuf `~/kara-cherry-pick` créé par le bloc de départ de la leçon (règle commune 3). Identités Koffi Mensah et Aïcha Diallo, `@example.com`, données par variables d'environnement `GIT_AUTHOR_*`/`GIT_COMMITTER_*` invisibles dans les transcriptions (règle 4).
- Les commandes montrées utilisent `sed -i` (syntaxe GNU d'Ubuntu). Sous macOS, le relevé a remplacé `sed -i` par `sed -i ''` grâce à une fonction du script de relevé ; les deux ne produisent aucune sortie.
- Premier essai écarté : la fusion de `main` dans `version-1` faisait un conflit, parce que les lignes changées de `prix.md` se touchaient. J'ai ajouté une ligne « Huile » entre savon et beurre, et remplacé le commit « pot de beurre » par un nouveau fichier `horaires.md`. Après ce changement, la fusion du doublon passe sans conflit (relevé `06-doublon.txt`).
- Premier essai écarté aussi : mon script lisait les commandes sur l'entrée standard, donc Git n'ouvrait pas l'éditeur au `--continue`. Corrigé (lecture sur un autre descripteur) ; le message montré par l'éditeur est dans `05-ex3c.txt` et `18-x-conflit.txt`.

### Corrections appliquées
- Majeur « hash » : le hash change car le contenu du commit change (parent, dates) ; nouveaux faits f27 et f28 (gitglossary). Distinction date d'auteur (gardée, ligne `Date:`) et date du nouveau commit (plus récente), vérifiée par `17-dates.txt`.
- Majeur « Author: » : mini-exercice 1 joué par Koffi, qui reprend le commit d'Aïcha (relevé `16-galerie-b.txt`, ligne ` Author: Aïcha Diallo`). Condition écrite comme constat : la ligne n'apparaît que si l'auteur n'est pas la personne qui fait le cherry-pick (exemple 2 : Aïcha reprend ses propres commits, pas de ligne `Author:`) ; sur le PC d'Awa, tous les commits sont à son nom.
- Majeur « main..catalogue » : paragraphe après l'exemple 1 — la notation compare des commits, pas des changements ; reprendre deux fois donne un cherry-pick vide, à sauter avec `--skip` (relevé `02-vide.txt`).
- Majeur « (HEAD -> main) » : relevés refaits dans un pseudo-terminal ; décorations présentes ; `ls` n'a qu'un fichier dans l'exemple 1.
- Majeur « dossier propre / --abort » : phrase « --abort garde les modifications locales » supprimée. Règle prudente gardée, avec verdict pour les fichiers non suivis (`13-non-suivi.txt` : le cherry-pick passe). L'erreur montre les deux messages relevés (`11-sale-nonindexe.txt`, `12-sale-indexe.txt`).
- Mineurs : `-x` après conflit reformulé (« au --continue, vérifie que la ligne y est et garde-la », `18-x-conflit.txt`) ; pourquoi `-x` est inutile depuis une branche privée, lien avec l'exemple 1, et pourquoi Koffi reprend la copie de `main` ; lignes `hint:` « certaines peuvent manquer » (demi-phrase, règle 6) ; « définitivement » pour `git restore` ; avis d'Atlassian attribué ; renvoi ajouté sur « l'état d'avant toute la série » ; « main n'a donc pas bougé » pour un seul commit ; « en remontant de commit en commit » ; lignes `#` ignorées (texte de Git lui-même dans le message, relevé) ; doublon relevé dans le même dépôt ; « avant de taper les commandes de la question 1 » ; phrases trop longues coupées ; phrase sur le nom, la date, le fuseau et les hash qui seront ceux d'Awa ; étiquettes du schéma près du dernier commit de chaque branche, hash du schéma mis à jour ; une seule définition de cherry-pick (Vocabulaire = glossaire proposé) ; licence Atlassian « Copyright Atlassian, licence non indiquée ; faits paraphrasés seulement ».
- Identité : Aïcha Traoré (v1) devient Aïcha Diallo (règle commune 4).
- Retiré pour la longueur : l'étymologie « cueillir les cerises » (sans source) et des répétitions de l'analogie.

### Refusées
- Aucune.

### Nouvelles lignes de la table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Git identifie chaque objet par le SHA-1 de son contenu » | f27 |
| « Or le contenu d'un commit inclut ses parents, son auteur, la personne qui l'a enregistré et une date » | f28 |
| « Sur main, le commit repris n'a plus le même parent » | relevé (`01-ex1.txt` : parent 64d6b25 au lieu de 5ac1c52) |
| « Lors de notre essai, Git gardait la date d'auteur d'origine… » | relevé `17-dates.txt` |
| « S'il ne montre que des fichiers non suivis (??), tu peux continuer » | relevé `13-non-suivi.txt` |
| « La notation main..catalogue compare des commits, pas des changements… » | f22 + relevé `02-vide.txt` |
| « Le hash cité désigne un commit qu'elle ne voit pas » | déduction expliquant f13 |
| « Pourtant, avec Git 2.54, elle était déjà dans le message après un conflit » | relevé `18-x-conflit.txt` |
| « Les lignes qui commencent par #… sont ignorées : Git l'écrit lui-même » | relevé `05-ex3c.txt` |
| « Pour Atlassian, le cherry-pick ne doit pas remplacer une fusion ou un rebase » | f26 |
| Erreur 1 : deux messages et leurs causes | f3 + relevés `11-…`, `12-…` |
| Mini-exercice 1 : ligne Author: et sa condition | relevés `16-galerie-b.txt`, `03-ex2b.txt` |
| Mini-exercice 2, réponse 2 | f19 + relevé `15-abort-serie.txt` |

## Corrections (relecture élève) — 2026-12-25

Rapport : `../relecture-eleve-chapitre-7.md` (Awa, chapitre assemblé). Version d'avant : `brouillons/v2.mdx`.

- Gênant 1 (hash de l'auteur dans les commandes) : la consigne « les hash seront ceux de ta machine » arrive avant le premier bloc. Les commandes à taper utilisent des repères (`<hash-du-correctif>`, `<hash-kilogramme> <hash-horaires>`, `<hash-de-la-copie-sur-main>`, `<hash-du-nouveau-prix>`, `<hash-commence> <hash-savon-catalogue>`), avec un rappel avant chaque bloc. `git log` et `git cherry-pick` sont dans des blocs séparés. Les sorties relevées gardent les vrais hash : je les ai seulement coupées aux mêmes endroits que les blocs (relevés `01-ex1.txt`, `03-ex2a.txt`, `03-ex2b.txt`, `05-ex3a.txt`, `05-ex3b.txt`).
- Mineur 4 (cherry-pick vide) : sortie complète du relevé `02-vide.txt`, avec les lignes `You are currently cherry-picking…` et `(all conflicts fixed…)`, plus « Git propose aussi --continue, mais ici, tape --skip ».
- Mineur 9 : « Git ajoute lui-même # Conflicts:. Les lignes qui commencent par # sont ignorées, comme Git l'indique dans ce message » (relevé `05-ex3c.txt`).
- Mineur 10 : « git log -1 montre seulement le dernier commit ».
- Mineur 13 : « Atlassian est une entreprise qui publie des tutoriels sur Git ».
- Longueur : 1 970 mots. Pour compenser, j'ai raccourci le paragraphe sur --abort, la phrase « pour choisir » et la solution du mini-exercice 1.
- Règle commune 13 : chemin du dossier temporaire du relecteur retiré de `audits/relecture-1-expert.md`.
- Refusées : aucune.
- Titre : une espace insécable avant « : » dans l'attribut `titre` (déjà dans v2) remplacée par une espace simple, comme dans la fiche (alerte `titre-different` de contenu.py).

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| cherry-pick (le) | A | picorage, sélection de commit | Commande Git (`git cherry-pick <hash>`) qui reprend le changement d'un commit précis et l'enregistre comme un nouveau commit, avec un nouveau hash, sur la branche courante | « tché-ri pik » | 0.2 |
