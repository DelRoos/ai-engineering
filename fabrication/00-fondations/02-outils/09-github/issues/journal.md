# Journal de fabrication — `0.2/issues`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées (WebSearch) : « docs.github.com linking a pull request to an issue keywords close fixes resolves », « docs.github.com about issues creating an issue », « GitHub docs filtering and searching issues is:issue is:open duplicate », « signaler un bug rapport de bogue étapes pour reproduire comportement attendu obtenu GitHub issue », « docs.github.com about issues learning-about-issues quickstart », « docs.github.com managing labels default labels bug duplicate good first issue », « docs.github.com assigning issues … mentioning people @ basic writing syntax », « docs.github.com autolinked references and URLs issue number #26 », « docs.github.com "read" role "open issues" public repository … ».
- Règle commune 18 : seules les pages anglaises `docs.github.com/en/…` sont lues et citées (licence CC BY 4.0, vérifiée dans `github/docs/LICENSE`, page déjà en cache, lue le 2026-12-25 par une autre leçon du chapitre ; je ne la cite pas comme source, je reporte seulement la licence dans `sources.yaml`).
- Pages lues avec `lire_page.py` le 2026-12-26 : GitHub « About issues », « Quickstart for GitHub Issues », « Creating an issue », « Searching issues and pull requests », « Managing labels », « Basic writing and formatting syntax », « Autolinked references and URLs », « Linking a pull request to an issue », « Closing an issue », « Marking issues or pull requests as a duplicate », « Communicating on GitHub », « Using keywords in issues and pull requests », « Filtering and searching issues and pull requests », « Assigning issues and pull requests to other GitHub users » ; Git « git-bugreport » (page générale et 2.45.0) ; Pro Git fr « Contribution à un projet ».
- Règle commune 17 : `git-scm.com/docs/git-bugreport/2.53.0` est une page de redirection (« Redirecting… ») ; j'ai essayé 2.52.0 à 2.46.0 (redirections aussi), puis 2.45.0, qui est une vraie page et indique « git-bugreport last updated in 2.45.0 ». Sa section DESCRIPTION est identique à celle de la page générale (comparée par `diff`). Je cite 2.45.0, valable pour Git 2.53. `git-commit/2.53.0` était déjà en cache (lu le 2026-12-26 à 05 h 27 par une autre leçon) : je l'ai ouvert et cité.
- Mots-clés de fermeture : liste complète et règles exactes citées mot pour mot depuis « Linking a pull request to an issue » (f39 à f47), pour l'exercice 0.2-ex39.

### Écarté
- Pages `docs.github.com/fr/…` (traduction automatique, règle 18) et versions Enterprise Server (`enterprise-server@3.x`) : la page github.com est la référence.
- « Using keywords in issues and pull requests » : lue, mais redondante avec « Linking a pull request to an issue », plus complète (conditions, syntaxe, deux-points, majuscules). Non retenue dans `sources.yaml`.
- « Filtering and searching issues and pull requests » et « Assigning issues… » : lues, redondantes (la recherche est couverte par « Searching issues… », l'assignation par « About issues » et « Creating an issue »). Non retenues, pour rester sous 15 sources.
- Pages de tutoriels et guides tiers sur le rapport de bug (Blockly, web.dev, Chrome, Ubuntu, MDN, Ultralytics) : la doc de GitHub et `git-bugreport` suffisent ; certaines pages de la recherche viennent de projets précis, hors fil rouge.
- `gh issue create` (GitHub CLI) : interdit par la règle 19 et hors niveau.
- Création d'issue par Copilot (pages de GitHub) : assistant de code IA interdit à l'étape 0.
- Sous-issues, dépendances, types d'issues, jalons (*milestones*), Projects : hors périmètre de 9.8.

### Doutes
- Le niveau d'accès exact d'une personne quelconque sur un dépôt public (lecture) n'est pas dit en toutes lettres dans les pages lues ; la leçon dit seulement qu'il faut le droit de lire le dépôt et que ses issues soient activées (f16).

## Extraction — 2026-12-26

### Décisions
- 56 faits, 14 sources ; `sources.py` : 0 bloquant, toutes les citations retrouvées.
- f7 (numéros partagés entre issues et PR) vient de Pro Git (2014, CC BY-NC-SA 3.0) : paraphrasé dans la leçon, jamais recopié.
- f25 et f26 (`git-bugreport`) : deuxième source primaire pour les trois rubriques du rapport, et pour la version relevée.
- f48 et f50 gardés pour la trace, non utilisés.

### Écarté
- Paramètres d'URL pour pré-remplir une issue, `GH-26`, liens vers des commits : hors niveau.

### Doutes
- aucun sur les faits retenus.

## Plan — 2026-12-26

### Décisions
- Ordre : le problème (le bug du total perdu dans un message), l'issue (définition, numéro, analogie du cahier des réclamations, issues ou Discussions), chercher d'abord, ouvrir, écrire le rapport (tableau des quatre rubriques et pourquoi), exemple 1, labels/assignation/mention en un paragraphe (périmètre : « en une phrase »), fermer avec la PR (mots-clés, règles, conditions), schéma, exemple 2, deux erreurs, deux mini-exercices.
- Fil rouge : un petit script `total.py` (Python, module 0.1), avec un vrai bug reproductible (`"2500" * 3` donne `250025002500`). Le second bug (`2,5` avec une virgule, `ValueError`) sert au mini-exercice 2 : c'est un cas local réaliste (virgule décimale en français) et il fait écrire un rapport complet.
- Le dépôt d'essai `kara-issues` est local (règle 3) ; l'issue et la PR se passent sur `koffi-kara-exemple/site-karite` (règle 22), décrites d'après la doc, sans action réelle (règle 19).
- Termes en gras : **issue** (A, au glossaire), **label** (A : le glossaire n'a que le sens du machine learning, module 1.3 ; je propose une ligne pour le sens GitHub, voir « Glossaire proposé »), **mot-clé de fermeture** (B, *closing keyword*, proposé ; la leçon dit que cela n'a rien à voir avec les mots-clés de Python, défaut 16).
- Noms de boutons et d'onglets en gras et en anglais (**Issues**, **New issue**, **Get started**, **Open a blank issue**, **Title**, **Submit new issue**, **Close issue**), comme le demande la règle 21 : ce ne sont pas des termes du glossaire, `tableau_faits.py` les liste comme « hors glossaire ».

### Écarté
- Montrer un `git push` et l'ouverture de la PR : périmètre de 9.3 et 9.5 (renvoi en une phrase).
- Modèles d'issues (*issue templates*) détaillés : une phrase sur **Get started** / **Open a blank issue** suffit pour qu'Awa ne soit pas perdue.
- Un troisième exemple sur le doublon : traité en deux phrases dans « Avant d'ouvrir » (f53, f54), faute de place.

### Doutes
- Ce que fait GitHub avec `Closes: #14, #15` : la doc demande la syntaxe complète pour chaque issue (f44) ; la leçon en déduit que seule l'issue 14 se ferme (mini-exercice 1). Je n'ai pas pu le constater (règle 19).
- « Corrige #13 » ne ferme pas l'issue : déduction de la liste de f41 (« supported keyword ») ; le lien créé vient de f37.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, vers 12 h 10 (heure de Lomé), dans le dossier temporaire `ch9-issues/` (hors du dépôt), avec **Git 2.54.0** (`git --version`) et **Python 3.15.0** sous macOS, dans un pseudo-terminal (`script -q /dev/null bash scripts/tout.sh < /dev/null`), `LANG=C.UTF-8`, `TZ=Africa/Lome`, `HOME` du relevé (pour que `cd ~` y mène), `GIT_CONFIG_GLOBAL` propre au relevé (couleurs coupées, `core.pager = cat`, `init.defaultBranch = main`), `PYTHON_COLORS=0` (Python 3.15 colore ses traces). Identité réglée en local dans le dépôt (sans `--global`) : Koffi Mensah <koffi@example.com>.
- La saisie au clavier (`3`, `2,5`) a été tapée par `expect` (`/usr/bin/expect`), qui ouvre lui aussi un pseudo-terminal : l'écho de la saisie (`Quantité (kg) : 3`) est donc celui qu'Awa verra.
- Un seul lancement (`tout.sh` : `setup`, `ex1`, `ex2`, `mini2`) donne tous les hash (`2c5cba3`, `9a55c98`). Le mini-exercice 2 a ensuite été relancé seul, avec `git switch main` d'abord, comme dans la consigne (`audits/releves/releve-mini2-sur-main.txt`) ; la section MINI2 de `releve-complet.txt` avait tourné sur `correction-total` (même trace, même ligne 3). Chaque ligne des blocs `text` a été retrouvée dans ces deux fichiers (petit script de comparaison), sauf `250025002500`, sortie du bloc Python exécuté par `contenu.py`.
- Chemins : `/private/tmp/…/home` remplacé par `/home/awa` dans les relevés gardés et dans la trace du mini-exercice 2 ; scripts gardés avec `<dossier-temporaire>`. Le fichier `total.py` a été écrit par un `cat` dans `setup.sh` ; la leçon fait passer Awa par nano (leçon `nano`). Sous macOS, la correction a été faite avec `sed -i ''` ; la leçon dit « dans VS Code ou dans nano ».
- Le rapport d'Aïcha indique « Ubuntu sous WSL, Windows 10 » (persona) et « Python 3.15.0 » (relevé sous macOS) : la leçon prévient que la version de Python d'Awa peut différer. Je ne connais pas la version de Python d'Ubuntu 26.04 : je ne l'écris pas.
- Interface datée une fois (règle 21) ; aucune ligne `remote:` montrée (pas de push dans la leçon).
- Ton poli (règle 26) : « tu décris le code, pas la personne » ; issues et README de la formation présentés comme facultatifs.
- Erreur 1 : verdict pour chaque cas (issue 13 : fermer à la main car la correction est dans `main` ; issue 14 : attendre que la correction arrive dans `main`).
- Transparence (règle 11 de `commun.md`) : j'ai lu dans `outils/contenu.py` comment il découpe les blocs de code (pour l'imbrication des blocs dans le rapport Markdown : bloc extérieur en backticks, blocs intérieurs en `~~~`, comme au chapitre 5) et comment il compte les mots ; avec ses fonctions, la notion fait 1 988 mots de prose. Conclusion : dans la cible, mais près du plafond ; une relecture qui ajoute du texte devra en retirer ailleurs.
- Alertes `fait-sans-renvoi` de `sources.py` (6) : dates de mes relevés, date de l'interface, et le titre d'exemple avec « FCFA » (prix du fil rouge, inventé). Pas de source externe possible ni utile.

### Écarté
- `printf '3\n' | python3 total.py` : sans pseudo-terminal, la saisie n'est pas affichée ; `expect` reproduit l'affichage d'Awa.
- Montrer `git log --grep "#12"` (leçon `git-log-avance`) : utile, mais la notion est déjà près de 2 000 mots.

### Doutes
- Traces Python : la ligne de `~` et de `^` dépend de la version de Python ; dit dans la solution du mini-exercice 2.
- Le comportement de GitHub à la fusion (fermeture de l'issue 12) n'a pas pu être relevé (règle 19) : la leçon dit « D'après la documentation ».

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Elle sert à suivre un bug, une idée, un retour ou une tâche » | f1, f2 |
| « Chaque issue appartient à un seul dépôt et a en général un responsable clair » | f3 |
| « les issues et les pull requests partagent la même suite de numéros… pas une issue n° 3 et une pull request n° 3 » | f7 |
| « Chaque issue a aussi sa propre adresse, que tu peux partager ou citer ailleurs » | f8 |
| « Elle porte un titre, une description, des commentaires, et un état : ouverte ou fermée » | f20, f50, f52 (pas de renvoi propre : description de la fiche, reprise ensuite) |
| « Pour une question ouverte, qui ne touche pas des fichiers précis du dépôt, GitHub conseille plutôt Discussions » | f5 (f4) |
| « Le README de la formation t'invite d'ailleurs à ouvrir une issue… C'est toujours facultatif » | règle de la formation (README.md, AGENTS.md § 6) |
| « Commence donc par chercher dans l'onglet Issues du dépôt, avec sa barre de recherche » | f14 |
| « Sans `is:issue`, GitHub cherche aussi dans les pull requests… titre, description, commentaires… `is:open`… `is:closed`… Les majuscules ne comptent pas » | f9, f10, f11, f12, f13 (renvoi gh-searching en fin de paragraphe) |
| « Remplis le titre, puis tape 100 caractères… jusqu'à trois issues… ne t'empêchent pas de continuer » | f15 |
| « Si ton bug a déjà son issue, ajoute plutôt un commentaire » | f15 (« click through to the existing issue instead of creating a new one ») ; conseil |
| « Un responsable du projet écrit alors `Duplicate of #12`… accès en écriture » | f53, f54 |
| « Il suffit d'avoir le droit de lire le dépôt, et que ses issues soient activées » | f16 |
| « Si l'onglet Issues manque, ses responsables les ont sans doute désactivées » | f17 (déduction, avec « sans doute ») |
| « Sous le nom du dépôt, clique sur Issues, puis sur New issue… Get started… Open a blank issue… Title… Submit new issue » | f18, f19, f20, f21 |
| « Tu pourras encore modifier ces champs après la création » | f55 |
| « Le titre dit le problème d'un coup d'œil » | f22 |
| « La description d'un rapport de bug contient trois rubriques… » | f23 |
| « L'outil de rapport de bug de Git demande exactement les mêmes. Il relève aussi la version de Git tout seul » | f25, f26 |
| Tableau « Rubrique / Pourquoi » | explication pédagogique (pas de fait vérifiable) |
| « Tu écris tout cela en Markdown » | f24 |
| « aucun mot de passe, aucune clé dans une issue » | règle de la formation (AGENTS.md § 6, règle commune 24) |
| Sorties des exemples 1 et 2 et du mini-exercice 2 | relevés du 26 décembre 2026 (Git 2.54.0, Python 3.15.0), `audits/releves/` |
| « `"2500"`… pour Python, c'est un texte… se répète » | bloc Python exécuté par `contenu.py --executer` |
| « GitHub en crée par défaut dans chaque nouveau dépôt » | f28 |
| « `bug`… `duplicate`… `good first issue`… » | f29, f30 |
| « Poser un label demande un niveau d'accès au dépôt appelé « triage » » | f31 |
| « Assigner une issue à quelqu'un dit clairement qui s'en occupe » | f32 |
| « Labels et assignation sont donc surtout le travail des responsables du projet » | f27 |
| « `@` suivi d'un nom d'utilisateur… notification… que si elle a le droit de lire le dépôt » | f33, f34 |
| « Mentionne seulement les personnes concernées, et reste poli » | règle commune 26 (conseil) |
| « `#12` devient un lien vers l'issue 12 » | f35 |
| « Citer une issue dans une pull request crée un lien… il faut un mot-clé de fermeture » | f37 |
| « GitHub les lit dans la description d'une pull request ou dans un message de commit » | f40 |
| « La documentation de GitHub en liste neuf » + tableau | f41 |
| « Un autre mot, même en français, n'en fait pas partie » | déduction de f41 (liste des « supported keyword ») |
| Les quatre règles d'écriture | f42, f43, f45, f44 |
| « La pull request doit viser la branche par défaut… aucun lien, aucune fermeture » | f39 |
| « Quand la pull request est fusionnée dans `main`, l'issue liée se ferme » | f38 |
| « Dans un message de commit, le mot-clé agit quand ce commit arrive dans la branche par défaut » | f47 |
| « Pour défaire le lien, retire le mot-clé de la description » | f46 |
| « dans le README ou un autre fichier du dépôt, `#12` ne devient même pas un lien » | f36 |
| « ici `main` » (branche par défaut) | règle de la formation (`init.defaultBranch main`, leçon `config-git`) |
| « Le second `-m` ajoute un paragraphe au message, sous le titre » | f49 + relevé (`git log -1`) |
| « D'après la documentation, la fusion dans `main` fermera donc l'issue 12 » | f38, f39, f41 |
| « l'un ou l'autre suffit » (description ou commit) | f40, f47 |
| Erreur 1, « « Corrige » n'est pas dans la liste… crée donc seulement un lien. Et un mot-clé n'agit que pour une pull request vers la branche par défaut » | f41 (déduction), f37, f39 |
| Erreur 1, « Chacun peut fermer une issue qu'il a ouverte, et les responsables du dépôt celles des autres » | f51, f56 |
| Erreur 1, « clique sur Close issue » | f52 |
| Erreur 2, « Modifie la description de ton issue » | f55 |
| Mini-exercice 1, réponses | f41, f44 (déduction pour le 3), f45, f39, f35/f37 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md` (0 bloquant, 4 importants, 15 mineurs). Précisions de l'intégrateur : page Ubuntu à lire, second sens de « label », règle 21 corrigée (libellés d'interface entre « » sans gras), 2 000 mots au plus.

### Importants
- [majeur 1] « lien » à deux sens : « renvoi » (cliquable) pour `#12`, « lier / liaison » pour le mot-clé. Partie « Fermer » : « `#12` devient un renvoi cliquable… crée un renvoi entre les deux » ; « Vers une autre branche, GitHub ignore le mot-clé : pas de liaison, pas de fermeture » ; « ne devient même pas un renvoi » ; erreur 1, mini-exercice 1 (cas 2 et 6), « À retenir » : « renvoi ». Schéma : nouvelle légende (voir mineurs).
- [majeur 2] Python : page `https://packages.ubuntu.com/resolute/python3` lue avec `lire_page.py` (déjà en cache, lue le 2026-12-01 : `date_consultation: 2026-12-01`). Faits f57 (« Paquet : python3 (3.14.3-0ubuntu2) ») et f58 (« resolute (26.04LTS) »), source `ubuntu-python3`. Les deux rapports d'exemple disent maintenant « Ubuntu 26.04 sous WSL, Windows 10 » et « Python 3.14.3 » ; le bloc du relevé garde `Python 3.15.0`, daté ; phrase : « Relevé fait avec Python 3.15.0 ; Ubuntu 26.04 fournit Python 3.14.3, qui affiche le même total. » (`"2500" * 3` ne dépend pas de la version de Python 3 : déduction, non relevée sur 3.14).
- [majeur 3] Solution du mini-exercice 2 : la trace entière (six lignes du relevé, chemin `/home/awa/…`) est collée dans « Résultat obtenu » ; « Tu peux aussi coller la trace entière » remplacé par « La ligne 3 de la trace montre où chercher. »
- [majeur 4] Après l'exemple 2 : « Toi, arrête-toi au commit : ton dépôt `kara-issues` n'a pas de remote, donc pas de `git push`. » et l'essai réel dans `ton-pseudo/kara-github` (leçon « push et pull », même dépôt que `fork-pr`), avec « `Fixes #` suivi du numéro de ton issue » (pas `#1`, le dépôt peut déjà avoir des issues ou des PR), et l'avertissement sur le dépôt de la formation.

### Mineurs
- f34 complétée (citation entière) ; leçon : « … que si elle peut lire le dépôt, et en est membre s'il appartient à une organisation ».
- « demande au moins le niveau d'accès « triage » ».
- « multiplié par un nombre entier ».
- « Pour défaire la liaison, retire le mot-clé de la description… Un mot-clé resté dans un message de commit fermera quand même l'issue » (f47) ; exemple 2 : « selon la même page, l'un ou l'autre suffit ». Le cas du *squash* n'est dans aucune page lue : non abordé.
- Mini-exercice 1 : « Leurs messages de commit n'ont aucun mot-clé. » ; cas 3 : « Sans mot-clé devant lui, `#15` n'est qu'un renvoi, comme au cas 6. »
- Exemple 1 : `python3 total.py` seul dans son bloc (`input()` aurait lu la ligne suivante d'un bloc collé) ; le relevé reste le même.
- `Fixes cooperative-kara-exemple/catalogue#3` : dépôt fictif `catalogue` sous l'organisation de la règle 22, pour ne pas ressembler à un fork.
- Erreur 1 : « Koffi fusionne » (Aïcha travaille depuis un fork) ; issue 14 : « ou écris `Fixes #14` dans la PR qui fusionnera `page-galerie` dans `main` ».
- « `Fixes` est un des neuf mots-clés ».
- `git bugreport` : les deux phrases et le renvoi `doc-git-bugreport` sont retirés (option de l'expert, utile pour la longueur) ; faits f25 et f26 et la source retirés de `sources.yaml`. Les trois rubriques restent prouvées par le Quickstart (f23).
- Schéma : légende « Pointillés : le mot-clé désigne l'issue que la fusion fermera » (sur deux lignes, `viewBox` porté à 900 de haut), même phrase dans le texte alternatif et dans la `desc` du SVG ; rendu vérifié à 360 px.
- Sécurité : « jamais de mot de passe, de clé ou de donnée de client dans une issue ».
- `<Vocabulaire>` : la définition du mot-clé de fermeture cite la description de PR et le message de commit.
- « est lisible par tout le monde ».

### Précision de l'intégrateur (règle 21 corrigée)
- Libellés d'interface en anglais, entre « » et sans gras : « Issues », « New issue », « Get started », « Open a blank issue », « Title », « Submit new issue », « Close issue ». Le gras ne reste que sur **issue**, **label** et **mot-clé de fermeture**. Le SVG n'a pas de libellé de bouton.

### Longueur (pistes de l'expert et autres coupes)
- Coupes : phrase « Le bug n'était pas difficile… » ; paragraphe sur `Duplicate of` (travail du mainteneur ; source `gh-duplicate`, faits f53 et f54 retirés) ; phrases sur `git bugreport` ; « Git répond `Switched to a new branch…` » ; « Une issue n'est pas un forum » ; phrases resserrées (recherche, rapport, numéros partagés : l'exemple « pas d'issue n° 3 et de PR n° 3 » est retiré, le fait reste, f7).
- Mesure avec les fonctions de `contenu.py` : 1 982 mots de prose.

### Table des affirmations (lignes changées)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Issues et pull requests partagent la même suite de numéros » | f7 |
| « Ubuntu 26.04 fournit Python 3.14.3 » | f57, f58 |
| « … qui affiche le même total » | déduction (la répétition d'un texte ne dépend pas de la version de Python 3) |
| « Elle ne la reçoit que si elle peut lire le dépôt, et en est membre s'il appartient à une organisation » | f34 (citation complétée) |
| « demande au moins le niveau d'accès « triage » » | f31 |
| « Vers une autre branche, GitHub ignore le mot-clé : pas de liaison, pas de fermeture » | f39 |
| « Un mot-clé resté dans un message de commit fermera quand même l'issue » | f47 |
| « selon la même page, l'un ou l'autre suffit » | f40, f47 |
| « ton dépôt `kara-issues` n'a pas de remote, donc pas de `git push` » | déduction de l'exemple (dépôt créé par `git init`) ; constat de l'expert (`fatal: No configured push destination.`) |
| « N'ouvre pas d'issue d'essai dans le dépôt de la formation » | règle de la formation (même consigne que `fork-pr`) |
| Erreur 1, « ou écris `Fixes #14` dans la PR qui fusionnera `page-galerie` dans `main` » | f38, f39 |
| Mini-exercice 1, cas 3, « `#15` n'est qu'un renvoi » | f35, f44 (déduction) |

### Contrôles
- `contenu.py --lecon 0.2 issues --executer` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 6 alertes `fait-sans-renvoi` (dates de relevé, interface datée, titre avec « FCFA »).
- `tableau_faits.py` : 30 renvois, 1 terme hors glossaire (`mot-clé de fermeture`, ligne proposée), 0 sortie sans date.

### Corrections refusées
- Aucune.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-9.md`, point mineur 18 (lignes 2372 et 2403 du chapitre assemblé).

### Changements
- [mineur 18] Où s'assigner une issue : nouvelle phrase dans « Labels, assignation et mentions » : « Dans le menu de droite de l'issue, clique sur « Assignees », puis tape le nom d'utilisateur et clique dessus. » Source : page GitHub « Assigning issues and pull requests to other GitHub users », déjà lue avec `lire_page.py` le 26 décembre 2026 pendant la recherche (écartée alors comme redondante), maintenant ajoutée à `sources.yaml` (`gh-assigning`, faits f59 « In the right side menu, click Assignees… » et f60 « Anyone with write access… », f60 gardé pour la trace). Libellé entre « » sans gras (règle 21) ; interface déjà datée dans la leçon.
- Longueur : « Trois outils aident à suivre une issue. » retiré pour compenser. Mesure avec les fonctions de `contenu.py` : 1 993 mots de prose.

### Table des affirmations (ligne ajoutée)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Dans le menu de droite de l'issue, clique sur « Assignees », puis tape le nom d'utilisateur et clique dessus » | f59 |

### Contrôles
- `contenu.py --lecon 0.2 issues --executer` : 0 bloquant, 0 alerte ; `sources.py` : 0 bloquant, 6 alertes `fait-sans-renvoi` (inchangées) ; `tableau_faits.py` : 31 renvois, 0 terme hors glossaire, 0 sortie sans date.

### Corrections refusées
- Aucune.

## Glossaire proposé

Mis à jour après la relecture 1 : « label » devient un second sens de l'entrée existante (décision de l'intégrateur), au lieu d'une ligne « label GitHub » à part.

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| label (le) | A | étiquette | 1. Machine learning : bonne réponse associée à un exemple, que le modèle doit apprendre. 2. GitHub : étiquette de couleur posée sur une issue, une pull request ou une discussion pour la classer (`bug`, `question`, `good first issue`…) | « lé-beul » | 1.3 (sens 1), 0.2 (sens 2) |
| mot-clé de fermeture (le) | B | *closing keyword* | Mot que GitHub lit devant un numéro d'issue (`close`, `fix`, `resolve` et leurs formes, comme `Fixes #12`) dans la description d'une pull request ou un message de commit, pour fermer l'issue quand le code arrive dans la branche par défaut ; rien à voir avec les mots-clés de Python | — | 0.2 |
