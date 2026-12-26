# Journal de fabrication — `0.2/messages-commit`

Auteur : Claude Code (sous-agent `redacteur-lecon`), 25 décembre 2026.

## Recherche — 2026-12-25

### Décisions
- Recherches lancées (WebSearch) : « Pro Git commit guidelines "50 characters" summary line blank line » ; « conventional commits specification 1.0.0 feat fix » ; « Pro Git français "Contribution à un projet" guide pour les validations message » ; « Conventional Commits widely adopted projects using conventional commits angular commit message guidelines ».
- Pages lues avec `lire_page.py` le 25 décembre 2026 : Pro Git fr « Contribution à un projet », Pro Git en « Contributing to a Project », Conventional Commits fr et en v1.0.0.
- Pages déjà en cache, lues le 23 décembre 2026 par une leçon du chapitre 6 et réutilisées telles quelles (`date_consultation` = `lue_le`) : `git-scm.com/docs/git-commit`, Pro Git fr « Annuler des actions ».
- Source de la longueur du titre : la documentation officielle `git-commit` (section DISCUSSION : « no more than 50 characters », « Though not required ») et Pro Git fr (« d'au plus 50 caractères », « En règle générale »). Le chiffre de 72 caractères pour le corps vient seulement du modèle de Tim Pope cité par Pro Git : la leçon l'attribue à ce modèle.
- Conventional Commits : page officielle en français (`conventionalcommits.org/fr/v1.0.0/`, licence CC BY 3.0 indiquée en pied de page), classée `norme` (spécification).

### Écarté
- Pro Git en « Contributing to a Project » : lu, mais non retenu dans `sources.yaml` (redondant avec la version française). Nuance notée : l'anglais dit « no more than about 50 characters », le français « d'au plus 50 caractères ». La leçon suit la documentation officielle (« no more than 50 characters », conseil non obligatoire).
- Conventional Commits en anglais : lu, redondant avec la version française.
- Billets de blog (cbea.ms, gists, DataCamp, dev.to) vus dans les résultats : pas des sources primaires, et le fait utile (50/72) est déjà dans Pro Git et la documentation.

### Doutes
- Aucune page lue ne prouve que Conventional Commits est « répandue » (pas de chiffre d'adoption sur le site officiel). La leçon ne l'affirme donc pas : elle la présente comme « une convention publiée », qui aide les outils automatiques (f21, f24), et dit que Git ne l'impose pas.

## Extraction — 2026-12-25

### Décisions
- 31 faits, 4 sources. Citations recopiées depuis `fabrication/pages/*.txt` ; `sources.py` les retrouve toutes (0 bloquant).
- f11 + f12 : les lignes en `#` sont retirées parce que le mode de nettoyage par défaut vaut `strip` quand le message est édité.
- f13 : « when no other message is specified from the command line via options such as -m » prouve que `--amend -m` ne part pas de l'ancien message. La conséquence « le corps disparaît » est une déduction écrite comme telle, sans fait propre.

### Écarté
- `--fixup`, `--reset-author`, `--cleanup` en détail, `BREAKING CHANGE`, le lien avec SemVer : hors du niveau de l'étape 0 et du périmètre.

### Doutes
- Aucun sur les citations.

## Plan — 2026-12-25

### Décisions
- Idée clé : le diff garde le quoi, le message doit garder le pourquoi. C'est le mécanisme, prouvé dans l'exemple 1 par `git show` sur un commit « correction ».
- Trois exemples, tous relevés en vrai : deux historiques comparés ; message écrit dans l'éditeur ; piège de la ligne vide oubliée corrigé par `--amend`.
- Deux erreurs : message vide (`Aborting commit due to empty commit message.`) ; `--amend` qui embarque un brouillon de la staging area, réparé avec `git rm --cached` (vu dans `gitignore`) puis `git commit --amend`.
- Analogie : l'étiquette d'un sac au magasin de Kara (ligne en gros = titre, fiche au dos = corps). Limite : l'étiquette se recolle, un commit partagé non.

### Écarté
- `git rebase -i` pour changer un message ancien : périmètre de la leçon `rebase`. Renvoi d'une phrase seulement.
- Montrer un push ou un amend après push : `push` n'arrive qu'au chapitre 9 ; la leçon renvoie au chapitre 9 et s'appuie sur Pro Git (f19) et la doc (f14).
- Mesurer la longueur du titre avec `wc -m` : il compte aussi le retour à la ligne, ce qui aurait demandé une explication en plus ; les longueurs (48, 34, 42, 40 caractères) ont été mesurées par moi avec Python et sont données comme résultats, sans commande.
- Citer les messages du dépôt de la formation (`feat(0.2): ajouter …`) comme exemple : ils sont à l'infinitif, alors que Pro Git conseille l'impératif ou le nom d'action ; l'exemple aurait brouillé la règle.

### Doutes
- Aucun sur le plan.

## Rédaction — 2026-12-25

### Décisions
- Relevés réels faits le 25 décembre 2026 dans `<dossier-temporaire>/releves/messages-commit/` (hors du dépôt), avec **Git 2.54.0 sous macOS**, `GIT_CONFIG_GLOBAL=/dev/null` (aucun réglage global de la machine), `user.name`/`user.email` en local (`Koffi Mensah <koffi@example.com>`, `Aïcha Diallo <aicha@example.com>`), `core.editor nano`, branche `main`, `TZ=Africa/Lome` (d'où `+0000`). Aucun chemin, nom de machine ni nom réel n'apparaît dans les sorties montrées.
- **Saisie dans l'éditeur simulée** : pour relever les sorties sans terminal interactif, `GIT_EDITOR` pointait vers un petit script qui copie le modèle (pour le montrer tel quel) puis écrit le message, comme si Aïcha l'avait tapé dans `nano`. Pour « enregistrer sans rien changer », `GIT_EDITOR=true` (fichier laissé intact) ; pour « refermer sans rien écrire », idem sur un nouveau commit (modèle seul, donc message vide). Les sorties de `git commit` et `git log` sont celles de Git.
- La ligne vide du corps dans `git log -1` contient quatre espaces dans la vraie sortie : gardée telle quelle.
- Prix (2 500, 2 750, 600, 650 FCFA) et faits de la coopérative : inventés pour le fil rouge, signalé dans la leçon (« Ces prix sont inventés pour l'exemple »).
- Langue des messages (étape 0 : français accepté ; étape 1 : README et commentaires en anglais) : règle de la formation (AGENTS.md § 7), sans renvoi. Le passage « fais alors de même pour tes messages » est un conseil déduit de cette règle : AGENTS.md § 7 ne cite pas les messages de commit.
- Ouverture d'outils : j'ai lu `outils/contenu.py` (fonctions `nb_mots` et calcul de `longueur-notion`) pour mesurer le nombre de mots exact de la notion, après un premier passage à 2 036 mots. Conclusion : coupé des phrases redondantes (aveu de Pro Git sur `-m`, détails de l'analogie), sans compresser le style ; 1 989 mots mesurés.
- Schéma `assets/messages-commit-schema.svg` : 3 parties numérotées 1-2-3 (titre, ligne vide, corps) et deux sorties (`git log --oneline` : 1 seul ; `git log` : 1 et 3), mêmes noms et numéros que le texte. viewBox 400 px de large, texte de 16 à 18 px (au moins 14 px réduit à 360 px). Couleurs moyennes, chaque partie porte aussi un numéro et un libellé (pas de sens par la couleur seule).

### Écarté
- Un troisième encadré `<Erreur>` sur « amend d'un commit déjà poussé » : le symptôme n'est observable qu'après un push (chapitre 9) ; le risque est dit dans le texte et dans le mini-exercice 2.

### Doutes
- Le modèle en `#` affiché par l'éditeur a été relevé avec Git 2.54 sous macOS. Je ne l'ai pas vérifié avec le Git d'Ubuntu sous WSL (version plus ancienne) : `TODO(vérifier)` dans la leçon, à la fin de l'exemple 2.
- La phrase « Corriger un commit déjà envoyé risque de créer des problèmes à tes collaborateurs » suit f19, qui associe la rectification de commits poussés et « la poussée en force de branche ». La leçon ne parle pas de force push (non enseigné) ; le relecteur expert peut juger si la nuance doit apparaître.
- Chevauchement possible : la leçon `rebase` (réécrire l'historique, `rebase -i`), et la leçon `workflows-branches` si elle parle de conventions de messages. Ici, seuls le renvoi « tu le verras dans la leçon sur rebase » et Conventional Commits (demandé dans mon périmètre).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Prendre l'habitude d'écrire de bons messages facilite beaucoup ton travail avec Git… » | f1 |
| « Rappelle-toi la leçon sur l'historique : `git show` affiche… » | leçon `historique` (déjà enseigné) et sortie relevée (exemple 1) |
| « La documentation de Git conseille une forme précise, sans l'imposer. » | f7 |
| « Le message commence par une seule ligne courte, de 50 caractères au plus… ligne vide… description » | f7 |
| « Pro Git donne la même règle générale. » | f2 |
| « Git traite tout le texte placé avant la première ligne vide comme le titre… Il réutilise ce titre partout. » | f8 |
| « `git log --oneline` n'affiche que lui à côté de l'identifiant. » | sortie relevée (exemples 1 à 3) |
| « Pro Git conseille de donner un ordre… « Ajoute des tests » ou « Ajout de tests »… » | f4 |
| « Le projet Git demande que l'explication donne la motivation… » | f3 |
| « Ce modèle conseille d'aller à la ligne vers 72 caractères… la ligne vide… importante, sauf s'il n'y a pas de corps. » | f5 |
| « Un petit changement évident peut se contenter d'un titre. » | f5 (« si nécessaire », « à moins d'omettre totalement le corps ») |
| « Il le choisit dans cet ordre : `GIT_EDITOR`, `core.editor`, `VISUAL`, `EDITOR`. » | f9 |
| « Au chapitre 6, tu as réglé `core.editor` sur `nano`… » | leçon `config-git` (déjà enseigné) |
| « Quand tu édites le message, Git les retire, ainsi que les lignes vides au début et à la fin. » | f11, f12 |
| « Tu enregistres avec `Ctrl+O` puis `Entrée`, et tu quittes avec `Ctrl+X`… » | leçon `nano` (déjà enseigné) |
| « avec plusieurs options `-m`, Git les réunit en paragraphes séparés. » | f10 |
| « L'option `-1` limite `git log` au dernier commit, comme `-n 1`. » | sortie relevée (exemple 2) et leçon `historique` |
| « `git log --oneline` ne montre que le titre, qui fait 48 caractères. » | sortie relevée ; longueur mesurée (Python) |
| « La convention Conventional Commits décrit des messages de commit propres… historique plus explicite… outils automatiques » | f21 |
| « Ce n'est pas une règle de Git : sa documentation conseille une forme, sans l'imposer. » | f7 |
| « Le titre prend la forme `type: description`… étendue… corps et pied facultatifs » | f22, f25 |
| « Deux types sont définis : `fix`… `feat`… » | f23 |
| « D'autres types sont permis… `@commitlint/config-conventional` recommande… » | f24 |
| « Garde les types en anglais : ce sont les mots de la convention, ceux que ses outils reconnaissent. » | déduction de f23, f24 et f28 (conseil) |
| « La convention laisse la casse libre, mais demande d'être cohérent. » | f27 |
| « La convention conseille alors de faire plusieurs commits, autant que possible. » | f26 |
| « Pro Git donne le même conseil… au moins un commit par problème… message utile » | f31 |
| « tous les contributeurs ne doivent pas forcément l'utiliser… simplement ignoré par les outils » | f29, f28 |
| « Dans cette formation, à l'étape 0, tu peux écrire tes messages de commit en français… » | règle de la formation (AGENTS.md § 7) |
| « Pro Git présente `git commit --amend` pour ce cas, ou pour un fichier oublié… » | f15 |
| « Sans `-m`, l'éditeur s'ouvre avec le message précédent… ton nouveau texte remplace l'ancien. » | f17 |
| « Avec `-m "nouveau titre"`, Git ne part pas de l'ancien message : tout le message est remplacé… » | f13 (+ déduction : le corps disparaît) |
| « `--amend` ne répare pas le commit : il le remplace par un commit neuf. L'ancien n'apparaît plus… » | f18 |
| « Le nouveau commit a donc un autre identifiant. » | déduction de f18, montrée par la sortie de l'exemple 3 |
| « la commande prend aussi le contenu de la staging area. Si rien n'y attend, seul le message change. » | f16 |
| « Corriger un commit déjà envoyé risque de créer des problèmes à tes collaborateurs. » | f19 |
| « La documentation de Git rappelle que c'est une réécriture de l'historique. » | f14 |
| « Au chapitre 9, tu apprendras à envoyer tes commits sur GitHub : c'est faire un push. » | fiche du module (chapitre 9, notion `github`) ; glossaire (push) |
| « Sans ligne vide, Git a pris les trois lignes pour un seul titre… » | f8 et sortie relevée (exemple 3) |
| « Git répond `Aborting commit due to empty commit message.`… aucun commit n'est créé. » | sortie relevée |
| « Git retire ces commentaires du message, et le modèle annonce qu'un message vide annule le commit. » | f11, f12 ; texte du modèle relevé |
| « Tes fichiers restent dans la staging area : rien n'est perdu. » | relevé : `git status -s` affichait `M  contact.md` après l'abandon |
| « `--amend` prend la staging area dans le commit corrigé. » | f16 |
| « `brouillon.md` est toujours sur ton disque, simplement non suivi (`??`). » | sortie relevée ; leçon `gitignore` (`git rm --cached`) |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| Conventional Commits (la convention) | A | Commits Conventionnels | Convention qui place un type (`feat`, `fix`, `docs`…) devant le titre d'un message de commit, pour l'équipe et les outils automatiques | « kon-vèn-cheu-neul ko-mits » | 0.2 |
| message de commit (le) | B | *commit message* | Texte joint à un commit : un titre court, une ligne vide, puis un corps qui explique le pourquoi | — | 0.2 |

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md` (0 bloquant, 7 majeurs, 9 mineurs). Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre appliquées : `../regles-communes.md`.

### Relevés refaits (règles communes 1, 2, 3, 4, 7)
- Toutes les sorties ont été relevées à nouveau le 25 décembre 2026, dans un pseudo-terminal : `script -q /dev/null bash -c "stty cols 80 rows 24; <commande>" < /dev/null`, avec `TERM=xterm-256color`, Git 2.54.0 sous macOS. Les couleurs sont coupées par `GIT_CONFIG_PARAMETERS="'color.ui'='never'"` et le pager par `GIT_PAGER=cat`, pour que la commande affichée reste celle qu'Awa tape (`git log --oneline`). Effet : la décoration `(HEAD -> main)` apparaît maintenant.
- Nettoyage des transcriptions (`audits/releves/outils/nettoyer.py`) : retrait de l'écho `^D` de `script`, des `\r`, et de la ligne `hint: Waiting for your editor to close the file...`, que Git efface lui-même dans un vrai terminal (séquence `\r ESC[K` visible dans `awa.raw`).
- Preuves copiées dans `audits/releves/` : transcriptions brutes (`*.raw`) et nettoyées (`*.txt`), modèles vus dans l'éditeur (`modele-*.txt`), scripts de relevé et messages tapés (`outils/`). La saisie dans `nano` reste simulée par `GIT_EDITOR` (script qui écrit le message, ou `true` pour « enregistrer sans changer » et « refermer sans écrire »).
- Dépôt d'essai neuf `~/kara-messages-commit`, créé par un court bloc avant l'exemple 2 (avec la consigne si le dossier existe déjà). Les exemples 2 et 3 s'y suivent : identifiants cohérents (`7ddc72c`, `87fa7f0`, `2103c47`, puis `0ff6ea9` remplacé par `26685d5`). L'exemple 1 et les deux encadrés d'erreur sont dans les dépôts de Koffi, présentés comme tels. Identités : Koffi Mensah et Aïcha Diallo en `@example.com` ; phrase sous le bloc : nom, adresse, date et identifiants seront ceux d'Awa.

### Majeurs
1. Renvoi vers `rebase` au futur : remplacé par « La leçon sur rebase a cité `git rebase -i`, qui permet aussi d'éditer l'historique. Il sort du cadre de l'étape 0. » Renvoi vers Conventional Commits (nouveau fait f32 : la FAQ recommande `git rebase -i` pour éditer l'historique avant de publier).
2. `fix:` sur un changement de prix : le prix devient « Passe le beurre brut à 2 750 FCFA/kg » (titre de l'exemple 2 et exemples du texte) ; exemples Conventional Commits : `feat: ajoute la page contact…`, `fix: répare le lien cassé de la page contact`, `docs: …`. Mini-exercice 1 : « Augmente le prix du savon au karité » et item 2 « Ajoute le prix du savon au catalogue ». Fait f33 (« Le type fix DOIT être utilisé lorsqu'un commit représente un correctif ») ajouté à `sources.yaml`.
3. Décoration `(HEAD -> main)` : sorties relevées en pseudo-terminal ; phrase ajoutée : « Devant le titre du dernier commit, ton terminal ajoute `(HEAD -> main)` : c'est ta branche, pas une partie du message. »
4. Histoire incohérente : l'exemple 1 ne montre plus l'historique d'Aïcha ; les exemples 2 et 3 se suivent dans le même dépôt neuf (voir plus haut). Phrase ajoutée à l'exemple 3 : les trois commits plus anciens gardent leur identifiant.
5. Conventional Commits non obligatoire : reformulé avec la condition de la FAQ (f34 : nettoyage des messages par les responsables, flux basé sur squash) ; « ignoré par les outils » gardé avec la nuance de la source (f28, f35).
6. Langue des messages : présentée comme un conseil, formulation de l'expert (« La formation ne fixe pas la langue des messages de commit… »). L'intégrateur soumet la règle au mainteneur.
7. Pourquoi ne pas corriger un commit partagé : ajouté « Comme avec rebase, le commit neuf remplace l'ancien chez toi seulement. L'ancien reste chez ceux qui l'ont déjà récupéré, et les deux versions se mélangeraient. » Phrase de l'expert, appuyée sur la leçon `rebase` (déjà enseignée) et sur f18 ; écrite sans renvoi, comme une explication. Force push non évoqué.
8. `TODO(vérifier)` levé : « Le modèle est le même avec le Git d'Ubuntu », sans renvoi, d'après la vérification de l'expert dans le code source de Git (v2.34.1, v2.43.0, v2.53.0). La langue (Ubuntu réglé en français) est laissée au cadre du chapitre (règle commune 6).

### Mineurs
- « demande d'être cohérent » → « conseille d'être cohérent ».
- Encadré `--amend` + brouillon : « Ici, le brouillon est un fichier nouveau (`A`) » et « N'oublie pas `--cached` : sans lui, `git rm` efface aussi le fichier de ton disque. »
- Mini-exercice 2 : scénario réordonné (push hier, nouveau commit ce matin) ; la solution dit que `--amend` ne touche que le dernier commit.
- « une étendue (*scope*) », « le pied (*footer*…) ».
- Un bloc de sortie par commande (exemples 1 et 2), avec une phrase de repère et la date du relevé.
- Schéma : « le titre (1) seul » et « titre (1) + corps (3) » ; la flèche de `git log --oneline` part du bloc 1 par le côté gauche ; le cadre du message est décalé pour lui laisser la place ; texte alternatif et `<desc>` mis à jour ; SVG valide.
- Phrases longues coupées ; puces d'« À retenir » à 20 mots au plus.
- Glossaire proposé : « Conventional Commits (la convention) ».

### Refusé ou non fait
- Encadré facultatif « second `-m` oublié » (`error: pathspec 'Corps'…`) : non ajouté, faute de place (1 983 mots sur 2 000 au plus). Rien de refusé sur le fond.

### Coupes pour tenir la longueur
- Exemple 1 réduit à l'historique de Koffi (l'historique d'Aïcha se voit à la fin des exemples 2 et 3) ; phrase de l'analogie « Tu le verras plus bas » retirée ; deux phrases de la section `--amend` resserrées.

### Mesures après correction
- 1 983 mots de prose (fonctions de `contenu.py`).
- `contenu.py --lecon 0.2 messages-commit --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 9 alertes `fait-sans-renvoi` (dates de relevé et prix inventés du fil rouge, signalés comme tels).
- `tableau_faits.py` : 29 renvois, 2 termes hors glossaire (lignes proposées ci-dessus), 0 sortie sans date.
- `plan.yaml` n'a pas été réécrit : il garde la trace du plan d'origine (titre « Corrige le prix… »).

### Table des affirmations : lignes nouvelles ou changées

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Devant le titre du dernier commit, ton terminal ajoute `(HEAD -> main)`… » | sortie relevée en pseudo-terminal ; leçon `branches` (HEAD) |
| « Le modèle est le même avec le Git d'Ubuntu. » | vérification de l'expert dans le code source de Git (relecture 1), sans renvoi |
| « La convention admet que des contributeurs ne la suivent pas. Il faut alors que les responsables… nettoient les messages… » | f34 |
| « Un commit hors convention est alors ignoré par les outils qui s'appuient sur elle. » | f28, f35 |
| « La casse est libre, mais la convention conseille d'être cohérent. » | f27 |
| « La formation ne fixe pas la langue des messages de commit… » | conseil (relecture expert) ; AGENTS.md § 7 pour commentaires et README |
| « Comme avec rebase, le commit neuf remplace l'ancien chez toi seulement… » | explication déduite de f18 et de la leçon `rebase`, sans renvoi |
| « La leçon sur rebase a cité `git rebase -i`, qui permet aussi d'éditer l'historique. » | f32 ; leçon `rebase` |
| « N'oublie pas `--cached` : sans lui, `git rm` efface aussi le fichier de ton disque. » | leçon `gitignore` (déjà enseignée) et relecture expert |
| « `--amend` ne peut rien : il ne touche que le dernier commit » | f13 (« Replace the tip of the current branch ») |

## Corrections (relecture élève) — 2026-12-25

Rapport : `../relecture-eleve-chapitre-7.md` (points 2, 6 et 11 pour cette leçon). Version d'avant : `brouillons/v2.mdx`.

- [gênant 2] Exemple 3 : bloc ajouté avant `nano` : `echo "Contact : Kara, Togo" > contact.md`, `git add contact.md`, `git commit`. Ce sont les commandes du relevé déjà fait dans `~/kara-messages-commit` (`audits/releves/outils/awa.sh` pour l'`echo`, `audits/releves/awa.txt` pour `git add` et `git commit`, qui donne `[main 0ff6ea9]`) : identifiants inchangés et cohérents avec la suite, pas de nouveau relevé.
- [mineur 6] Exemple 1 : « Lis seulement, ne tape rien : c'est le dépôt de Koffi, pas le tien. »
- [mineur 11] `feat(parser):` remplacé par `feat(catalogue):` (même forme que la spécification, nom du fil rouge) ; « bogue » → « bug, une erreur dans le programme » (glossaire : bug, A) ; « la casse » expliquée (« Majuscules ou minuscules : la casse est libre… », glossaire : casse, B) ; nom du paquet `@commitlint/config-conventional` retiré, phrase réduite à « D'autres types sont permis, comme `docs` (la documentation) ou `test` (les tests) » (f24). Les explications entre parenthèses de `docs` et `test` sont une lecture du nom du type, pas une citation.
- Règle commune 11 : « et garde-le dans toute la suite » ajouté à la consigne du dossier déjà présent (aucune suppression proposée).
- Compensation de longueur : le paragraphe sur le lecteur du message passe de trois phrases à deux.
- Règle commune 13 : aucun chemin réel dans les fichiers gardés (vérifié par recherche de `/Users/`, `/private/tmp` et `claude-501` dans le dossier de la leçon : rien trouvé ; les transcriptions portent déjà `<dossier-temporaire>`).
