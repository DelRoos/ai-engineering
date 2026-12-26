# Journal de fabrication — `0.2/branches`

## Recherche — 2026-12-25

### Décisions
- Recherches (WebSearch) : « Pro Git les branches en bref HEAD pointeur git-scm fr », « git switch documentation create branch -c git-scm », « git branch documentation delete -d "not fully merged" rename -m », « git checkout vs git switch introduced Git 2.23 release notes ».
- Pages lues avec `lire_page.py` (texte dans `fabrication/pages/`) :
  - Pro Git (fr) « Les branches en bref » et « Gestion des branches » : mécanisme (pointeur, HEAD, fichier de 40 caractères), `git branch`, `git switch`, `-d`/`-D`, `--move`. Livre CC BY-NC-SA 3.0 : cité et paraphrasé, ni texte ni figure recopiés.
  - Documentation officielle `git-branch`, `git-switch` (lues le 25/12) et `git-checkout` (déjà en cache, lue le 23/12) : options exactes, condition de `-d`, refus de basculer.
  - Blog GitHub « Highlights from Git 2.23 » (16 août 2019) : raison de l'arrivée de `git switch` (séparer les deux rôles de `git checkout`).
- Questions : 9, toutes couvertes (voir `sources.yaml`).

### Écarté
- Atlassian (fr), IT-Connect, cours PDF universitaire, DataCamp : secondaires, la doc officielle et Pro Git suffisent.
- Pro Git « Branches et fusions : les bases » : traite la fusion (leçon `fusionner`).
- Pro Git « Les tripes de Git - Références Git » : trop profond pour l'étape 0.
- Notes de version 2.23 sur code.googlesource.com : le blog GitHub et Pro Git suffisent.

### Doutes
- Le blog de 2019 présente `git switch` comme « expérimental ». La page actuelle de `git-switch` (mise à jour pour 2.55.0) ne porte pas cette mention dans le texte lu. La leçon ne dit ni qu'il est expérimental ni qu'il est stable.

## Plan — 2026-12-25

### Décisions
- Un seul sujet : la branche comme pointeur, et ce qu'on en fait localement (créer, basculer, voir, renommer, supprimer). Pas de fusion : renvoi à `fusionner` ; mise de côté : renvoi à `stash`.
- Le mécanisme (pointeur, HEAD, seul le pointeur courant avance) passe avant les commandes, puis trois exemples relevés en vrai dans un seul dépôt qui continue d'un exemple à l'autre.
- Exemple 2 : un commit de Koffi sur `main` après les commits d'Aïcha, pour montrer que seul le pointeur de la branche courante avance et faire voir un graphe à deux lignes (sans fusion).
- Analogie : les marque-pages du cahier de caisse (reprise de la leçon `tags`), avec ses limites (divergence, tag fixe).
- Termes : **branche** (B, comme dans `docs/glossaire.md`) et **HEAD** (A), déjà au glossaire. La fiche classe « branche (branch), merge » en A ; j'ai suivi le glossaire (B), qui fixe la catégorie dans toute la formation. `merge` relève de la leçon `fusionner` : non introduit ici.

### Écarté
- HEAD détachée (`git switch --detach`), `git switch -c nom <commit>`, `git branch -v`, `--merged`/`--no-merged`, `-c`/`-C` de `git branch` (copie), branches distantes : hors périmètre ou trop pour une leçon.
- Renommer `main` : Pro Git le déconseille sans précautions ; inutile ici.

### Doutes
- Aucun sur les faits. Le choix B/A pour « branche » diffère de la fiche (voir Décisions) : à trancher par l'intégrateur si besoin.

## Rédaction — 2026-12-25

### Décisions
- Relevés réels le 25 décembre 2026 avec **Git 2.54.0** (macOS), dans `/private/tmp/…/releves/branches/karite-kara` : `GIT_CONFIG_GLOBAL` pointé vers un fichier d'essai (`init.defaultBranch = main`, `core.editor = nano`), `GIT_CONFIG_NOSYSTEM=1`, `user.name` « Aicha Adjo » et `user.email` `aicha@example.com` en local. Aucun chemin `/Users/…`, nom de machine ou vrai nom n'apparaît dans les sorties montrées (elles n'affichent ni auteur ni chemin).
- Les sorties de la leçon sont recopiées par script depuis les fichiers de relevé, puis comparées (`diff`) : identiques, y compris l'espace en fin de ligne `|/  ` du graphe.
- `git log` est toujours écrit avec `--decorate` : sans terminal (relevé par script), Git n'affiche pas les noms de branches ; l'option explicite rend la sortie identique chez Awa et dans le relevé. C'est aussi la forme de Pro Git (`git log --oneline --decorate --graph --all`).
- Mini-exercices relevés aussi (sortie de `git branch -d page-tarifs`, de `git branch test-photos`) ; le refus « already exists » et la modification qui suit sur l'autre branche (`M README.md`) ont été relevés.
- Une seule `<Attention>` (avant `-D`). Deux `<Note>` : `git checkout`, et la forme du message de refus selon la version.
- Renvois : un seul renvoi par source et par paragraphe, en fin de phrase ou de paragraphe.

### Écarté
- `git switch -` en exemple : après la suppression de la branche précédente, Git répond `fatal: invalid reference: @{-1}` (relevé) ; la commande est seulement décrite.
- Montrer les couleurs du terminal : le relevé par script n'a pas de couleur ; le vert est dit dans le texte, sourcé par la doc `git-branch`.

### Doutes
- Les messages relevés viennent de Git 2.54. Ubuntu (WSL) peut fournir une version plus ancienne : le message de `git branch -d` y est peut-être écrit autrement (Pro Git montre l'ancienne forme, dite dans une `<Note>`), et la ligne `hint: Disable this message with "git config set …"` peut manquer. Les autres messages (`Switched to branch`, `fatal: invalid reference`, `Your local changes …`) n'ont pas été vérifiés sur une autre version.
- « Ta branche n'est pas encore reliée à un dépôt en ligne » remplace la condition exacte de la doc (« no upstream was set with --track or --set-upstream-to ») : une branche peut en théorie suivre une branche locale, cas rare et hors étape 0.
- Mots mesurés par `contenu.py` (même calcul) : 1 977, proche du maximum de 2 000. Une correction qui ajoute du texte devra en retirer ailleurs.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Créer une branche, c'est s'écarter de la ligne principale… » | f1 |
| « Tu connais déjà une branche : `main`… grâce au réglage `init.defaultBranch`… » | leçon `config-git` (déjà enseigné), sans renvoi |
| « Chaque nouveau commit garde un lien vers le commit juste avant lui… » | f44 |
| « C'est un pointeur léger et déplaçable vers un commit. » | f2 |
| « Git range chaque branche dans un petit fichier… 40 caractères du hash… » | f17 |
| « C'est pourquoi une branche ne coûte presque rien à créer ni à détruire. » | f17 |
| « La plupart des autres outils… copient tous les fichiers… secondes… minutes ; avec Git, c'est instantané » | f18 |
| « À chaque nouveau commit, la branche où tu travailles avance… » | f3 |
| « `main` n'a rien de spécial… `git init` crée une branche par défaut » | f4 |
| « HEAD pointe vers la branche locale où tu te trouves » | f6 |
| « `git branch`, lancée sans argument, liste les branches » | f30 |
| « Une étoile `*` marque la branche courante, celle où se trouve HEAD » | f21 |
| « cette ligne apparaît aussi en vert » | f30 |
| « `git branch page-commandes` crée un nouveau pointeur vers le commit courant » | f5 |
| « elle ne te fait pas basculer dessus. Tu restes sur `main` » | f31 (et f7) |
| « `git switch page-commandes`… Git déplace HEAD vers elle » | f8 |
| « Il met aussi à jour les fichiers du dossier et la staging area. Tes prochains commits… au bout » | f37 |
| « `git switch -c`… crée la branche, puis bascule… `--create` » | f20 |
| « `git switch -` te ramène sur la branche précédente… annuler un changement… » | f40 |
| « Par défaut, `git branch` refuse de modifier une branche qui existe déjà » | f36 |
| « Git répond `fatal: a branch named…` » | sortie relevée le 25/12/2026 |
| « noms courts… minuscules… tirets… » | règle de la formation (convention, dite comme telle) |
| « `git checkout -b` crée une branche et bascule dessus… comme `git switch -c` » | f19 (source du renvoi en fin de Note : pro-git-branches-bref), f42 |
| « `git checkout` a deux rôles. Il change de branche, et il restaure des fichiers » | f41 |
| « Git 2.23 a ajouté `git switch`… et `git restore`… pour séparer ces deux rôles » | f43, f46 |
| « Si `git --version` affiche une version plus ancienne que 2.23, `git switch` n'existe pas » | f20 (« Depuis Git version 2.23 »), déduction |
| « Quand tu fais un commit, Git met à jour le pointeur de la branche courante » | f22 |
| « Les autres branches restent sur leur commit » | f9 |
| « Par défaut, `git log` ne montre que l'historique de la branche où tu es » | f10 |
| « ajoute l'option `--all` » | f11 |
| « donne son nom : `git log page-commandes` » | f45 |
| « `git log --oneline --decorate --all --graph`… commits, position… se sépare » | f15 |
| « C'est l'option `--decorate` qui écrit le nom des branches » | f16 |
| « Git remet les fichiers du dossier dans l'état du commit pointé par `main` » | f12 |
| « Il n'est pas perdu… il revient quand tu y retournes » | déduction + relevé (`ls` après retour sur la branche) |
| « la modification te suit sur l'autre branche… n'appartient à aucune branche » | relevé (`M README.md` après `git switch`) + f38, déduction |
| « Git annule le changement de branche s'il te ferait perdre ces modifications » | f38 |
| « Git refuse de basculer quand il ne peut pas le faire proprement » | f14 (et f13) |
| « `git branch -m ancien-nom nouveau-nom` » | f32 |
| « L'ancien nom est facultatif dans la syntaxe » | f33 ; « renomme la branche courante » : relevé (exemple 3) |
| « Si le nouveau nom existe déjà, Git refuse, sauf avec `-M` » | f32 |
| « Ce renommage ne touche que ton PC pour l'instant » | f28 |
| « ne renomme pas une branche que d'autres utilisent encore » | f27 |
| « Git accepte seulement si tous les commits… intégrés… dans la branche courante, HEAD » | f34 |
| « Une branche dont le travail est déjà intégré peut en général être supprimée sans risque » | f26 |
| « Si la branche contient des commits intégrés nulle part, `git branch -d` échoue » | f23 |
| « Ce refus te protège : supprimer le pointeur ferait perdre l'accès… » | déduction (f25) |
| « l'option `-D` force la suppression, quel que soit l'état » | f35 |
| « Le travail de la branche est alors perdu » | f25 |
| « Le livre Pro Git montre… `error: The branch 'testing' is not fully merged.` » | f24 |
| Erreur 1 : « Sans `-c`, `git switch` ne crée pas de branche » | f39 (et f37) ; message : relevé |
| Erreur 2 : « Basculer écraserait la modification… Git annule le changement de branche » | f38 ; message et « Koffi reste sur `main` » : relevé (`git branch --show-current`) |
| Toutes les sorties des exemples, erreurs et mini-exercices | relevées le 25/12/2026, Git 2.54.0 |

## Glossaire proposé

Aucun terme nouveau : **branche** (B) et **HEAD** (A) sont déjà dans `docs/glossaire.md`. L'encadré `<Vocabulaire>` reprend leurs définitions ; celle de « branche » ajoute « techniquement, un pointeur léger vers un commit ».

## Contrôles — 2026-12-25

- `contenu.py … --lecon 0.2 branches --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 6 alertes `fait-sans-renvoi`, toutes sur les mentions « sortie relevée le 25 décembre 2026 » (date du relevé exigée par la consigne, pas un fait sourcé).
- Je n'ai pas ouvert le code des outils de contrôle pour adapter la leçon ; j'ai lu `contenu.py` (seuils de longueur) et `sources.py` (champs obligatoires, normalisation des citations) pour connaître le format attendu, sans changer le contenu pour contourner une règle.

## Corrections (relecture 1) — 2026-12-25

Rapport : `audits/relecture-1-expert.md`. Version d'avant : `brouillons/v1.mdx`. Règles communes du chapitre appliquées (`../regles-communes.md`).

### Relevés refaits
- Tous les relevés sont refaits le 25 décembre 2026 avec Git 2.54.0, dans un pseudo-terminal (`script -q /dev/null bash runner.sh <script>`), couleurs coupées (`color.ui = never`) et sans pager (`core.pager = cat`), réglés dans un fichier de configuration global d'essai (`GIT_CONFIG_GLOBAL`) avec l'identité Aïcha Diallo <aicha@example.com> et `init.defaultBranch = main`. `HOME` pointé vers un dossier d'essai pour que `cd ~` crée `~/kara-branches`. Les `\r` et le `^D` de `script` sont retirés.
- Chemin réel du dossier d'essai remplacé par `/home/awa` (sortie de `git init` ; message `used by worktree at …`, non montré dans la leçon).
- Accents dans les fichiers et les messages de commit (règle 7).
- Transcriptions complètes, scripts et configuration dans `audits/releves/` (prep, ex1, ex2, ex3, err, mini, rattrapage, existe). Les blocs `text` de la leçon sont recopiés par script depuis ces relevés, puis comparés par `diff` : identiques.
- `ls` en pseudo-terminal sous macOS sépare les colonnes par une tabulation (`README.md⇥catalogue.md`) ; GNU `ls` sous Ubuntu met des espaces. L'affichage est le même (une ligne) ; le relevé est gardé tel quel.

### Corrections faites
- [majeur] `--decorate` : la phrase dit maintenant que le terminal affiche déjà les noms et que `--decorate` les demande toujours, même vers un fichier ou un pipe (nouvelle source `git-log-doc`, fait f47).
- [majeur] Que perdrait `-D` : `git log --oneline main..nom` remplace `git log --oneline nom`, avec l'explication des deux points (f48) ; ajouté dans l'exemple 3 (relevé : un seul commit `b96d29e`) et dans la solution du mini-exercice 2 (relevé : `c06c962`).
- [majeur] État du dépôt du chapitre 6 : l'exemple 1 commence par un dépôt d'essai neuf `~/kara-branches` à deux commits (règle 3), avec la conduite à tenir si le dossier existe (`File exists` : autre nom). Le message exact de `mkdir` diffère entre macOS (`mkdir: kara-branches: File exists`) et GNU : seul « File exists » est cité. Mini-exercice 2 : « ton dépôt `kara-branches` ».
- [majeur] Supprimer la branche courante : une phrase (« Git refuse aussi de supprimer la branche où tu te trouves… *worktree*… bascule d'abord sur `main` »), relevé `err.txt`. Coût compensé par la suppression de la Note sur la forme du message (règle 6 : le cadre du chapitre traite les versions).
- [mineur] Condition de `-d` : « Ta branche ne suit encore aucune autre branche : tu verras au chapitre 9 comment elle suit sa copie en ligne. »
- [mineur] « s'il te ferait perdre » → « si tu risques de perdre » (texte et À retenir).
- [mineur] Perte : « Ses commits ne sont alors plus accessibles par un nom de branche », avec le rattrapage `git branch essai-couleurs b96d29e` (f49, relevé `rattrapage.txt`) ; règle 8. Même formulation dans le mini-exercice 2 et À retenir.
- [mineur] Note de version de `git branch -d` supprimée (règle 6).
- [mineur] « Un nom de branche ne sert qu'une fois » → « Deux branches ne peuvent pas porter le même nom. » L'option sur l'espace interdite n'est pas ajoutée (marge de mots).
- [mineur] `ls` relevé en pseudo-terminal (une ligne).
- [mineur] `git restore catalogue.md` : « (c'est définitif…) ».
- [mineur] « sur le PC de la coopérative » dans le problème de départ.
- [mineur] Titre exact « Revenir en arrière sans rien casser » (la Note sur `git checkout`, raccourcie, ne cite plus la leçon).
- [mineur] « outils de versions » → « gestionnaires de versions ».
- [mineur] Vocabulaire : HEAD retiré (déjà au chapitre 6) ; HEAD n'est plus en gras, rappelé en une phrase. Définition de « branche » : voir Glossaire proposé (v2).
- [mineur] Schéma : légende « Ancien à gauche, récent à droite » ; boîte `page-commandes` élargie à 255 px ; hashes mis à jour (c42904c, f846a1e, 38ab867, 6f430a5) et HEAD recentré.
- [majeur, licence] Blog GitHub retiré de `sources.yaml` (faits f43, f46 supprimés) et remplacé par les notes de version de Git 2.23 (`https://raw.githubusercontent.com/git/git/master/Documentation/RelNotes/2.23.0.adoc`, fait f50, GPL). L'URL `.txt` proposée répond 404 ; la version `.adoc` a été lue.

### Corrections refusées
- Aucune.

### Pour l'intégrateur (non traité ici)
- Fiche (`fiche.md:130`) : « branche » en A contre B au glossaire ; le relecteur tranche B.
- `fabrication/pages/a39ff069eb51af11.txt` (blog GitHub, tous droits réservés) : ne plus le publier ; la leçon ne s'en sert plus.
- `fabrication/pages/c14759effe5f70c9.*` : page GitHub (interface web autour du fichier des notes de version), lue par erreur en cherchant les notes de version ; inutilisée.
- Éditeur des notes « Git Project » contre « Git / Software Freedom Conservancy » au chapitre 6 : à harmoniser à l'assemblage.

### Doutes
- Messages non vérifiés sous Git 2.53 (Ubuntu 26.04) ; le cadre du chapitre doit le dire (règle 6).
- Le message `cannot delete branch … used by worktree at …` n'est pas montré mot pour mot dans la leçon (il contient un chemin) : la leçon dit seulement qu'il cite le dossier de travail (*worktree*).

### Nouvelles affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Dans ton terminal, Git écrit déjà le nom des branches… `--decorate` le demande toujours… » | f47 |
| « Les deux points veulent dire : les commits de la branche qui ne sont pas dans `main` » | f48 |
| « `git branch essai-couleurs b96d29e` recrée la branche sur ce commit » | f49 + relevé `rattrapage.txt` |
| « Git 2.23 a donc séparé ces deux rôles entre `git switch` et `git restore` » | f50 |
| « `git checkout -b` crée une branche et bascule dessus, comme `git switch -c` » | f42 |
| « Git refuse aussi de supprimer la branche où tu te trouves… *worktree* » | relevé `err.txt` |
| « Ta branche ne suit encore aucune autre branche… » | f34 (condition « no upstream »), formulation simplifiée |

### Mesures
- `contenu.py --lecon 0.2 branches --executer` : 0 bloquant, 0 alerte ; 1 976 mots (même calcul que l'outil).
- `sources.py` : 0 bloquant, 7 alertes `fait-sans-renvoi`, toutes sur « sortie relevée le 25 décembre 2026 ».
- `tableau_faits.py` : 35 renvois, 0 terme hors glossaire, 0 sortie sans date.

## Glossaire proposé (v2)

Mise à jour proposée de la ligne existante (la définition actuelle, « Version parallèle du code », contredit « une branche n'est pas une copie ») :

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| branche (la) | B | *branch* | Pointeur léger et déplaçable vers un commit, qui fait avancer une ligne de travail sans toucher aux autres branches | — | 0.2 |
