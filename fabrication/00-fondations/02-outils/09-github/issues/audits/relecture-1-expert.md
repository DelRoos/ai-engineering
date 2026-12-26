# Relecture expert (étape 8) — `0.2/issues` — 26 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Pages ouvertes (texte exact de `fabrication/pages/`) : ca0f532e2d9fa481 (Linking a pull request to an issue), 2bfd5939519ac347 (Creating an issue), 13e50ee045f0ce93 (Closing an issue), 83c7c9bafe86faa6 (Managing labels), fd71dcc6e813ca9f (Marking… as a duplicate), 23a2774008efa16c (Quickstart for GitHub Issues), 683291f15f450f5c (About issues), 4ab4f173d6e7b9a3 et 30e1d58da6842cab (Filtering… / Searching issues and pull requests), 91ca49c67ad8b1bb (Communicating on GitHub), 188ca7a63e34fd43 (Autolinked references), 0856ff562918d368 (Basic writing and formatting syntax), 23c51be298908623 et la redirection `git-bugreport/2.53.0`, 781b065ab4a14cde (Pro Git fr, Contribution à un projet), 5e01ccad30975329 et d99cbeebf4829943 (README et LICENSE de `github/docs`).
Recherches web du 26 décembre 2026 : version de `python3` dans Ubuntu 26.04 (packages.ubuntu.com, paquet `python3` de *resolute* : 3.14.3-0ubuntu2) ; comportement de `Closes #1, #2` sur GitHub (anciennes pages de la doc GitHub Enterprise « Closing issues using keywords » : le mot-clé doit précéder chaque numéro).

## Contrôles relancés par le relecteur

- `contenu.py --lecon 00-fondations/02-outils issues --executer --details` : 0 bloquant, 0 alerte (le bloc `total.py` est marqué « ne pas exécuter », à raison). Sans `--lecon` : 16 bloquants sur le front matter et les sections du cadre, normal pour une leçon isolée.
- `sources.py` : 0 bloquant, 6 alertes `fait-sans-renvoi` (dates de relevé, titre avec « FCFA ») : rien à corriger.
- Longueur recomptée avec les fonctions de `contenu.py` : **1 988 mots** (plafond 2 000). Toute correction ci-dessous qui ajoute du texte doit en retirer ailleurs : voir « Budget de mots » en fin de rapport.
- Script `total.py` rejoué avec Python 3.15.0 (macOS, `PYTHON_COLORS=0`) : `250025002500`, puis la trace de `2,5` avec la même ligne `~~~^^^…` ; empreintes des fichiers `5bef405` et `59928bc` identiques à la ligne `index` du `git diff`. `git push` dans un dépôt sans remote (Git 2.54.0) : `fatal: No configured push destination.`, code 128.
- Relevés de `audits/releves/` comparés aux blocs `text` : conformes ; chemins en `/home/awa`.
- Schéma rendu à 360 et 720 px avec `rsvg-convert` : lisible, six étapes conformes au texte (voir un mineur sur la flèche en pointillés).
- Liste des 9 mots-clés et règles d'écriture comparées mot pour mot à « Linking a pull request to an issue » : **exactes** (voir « Points vérifiés »).

## Bloquant

Aucun.

## Important (majeur)

- [majeur] lecon.mdx:140, 157, 236, 266, 270, 326 — **« lien » a deux sens** (défaut 16). Ligne 140 : « `#12` devient un lien » et « Citer une issue dans une pull request crée un lien entre les deux ». Ligne 157 : « Vers une autre branche, GitHub ignore le mot-clé : aucun lien, aucune fermeture. » Or, dans une PR vers `page-galerie`, `Fixes #14` devient quand même un renvoi cliquable (la conversion de `#14` vaut pour toute conversation, page Autolinked references : « Within conversations on GitHub, references to issues and pull requests are automatically converted to shortened links »). Le « no links are created » de la doc parle de la **liaison** PR–issue (celle qui ferme), pas du renvoi. Awa lit donc au cas 5 du mini-exercice 1 « aucun lien » et au cas 6 « `#18` seul crée un lien » : le cas avec mot-clé ferait moins que le cas sans mot-clé. L'exercice 0.2-ex39 s'appuiera sur ces phrases. Correction (à peu près neutre en mots) : réserver « renvoi » au `#12` cliquable et « lier / liée » à la liaison par mot-clé.
  - l.140 : « `#12` devient un renvoi cliquable vers l'issue 12. Citer une issue dans une pull request crée un renvoi entre les deux. »
  - l.157 : « Vers une autre branche, GitHub ignore le mot-clé : la PR n'est pas liée à l'issue, et la fusion ne la ferme pas. »
  - l.236, 266, 270 et 326 : « crée seulement un renvoi ».
  - Schéma : voir le mineur sur la flèche en pointillés (« relie »).

- [majeur] lecon.mdx:88, 113-114, 312-313 — **Python 3.15.0 avec « Ubuntu sous WSL »**. Le relevé est fait sous macOS (journal), et les deux rapports d'exemple associent `Python 3.15.0` à « Ubuntu sous WSL, Windows 10 ». Ubuntu 26.04 fournit Python 3.14 : paquet `python3` 3.14.3-0ubuntu2 dans *resolute* (packages.ubuntu.com/resolute/python3, recherche web du 26 décembre 2026). Le rapport modèle, qui enseigne justement à copier les versions exactes, contient donc un couple système-version qu'aucune machine de la formation n'affiche (règle « n'invente pas de résultat chiffré »). Ligne 92, « la version de Python peut l'être aussi » est trop faible : chez Awa, elle **sera** différente. Correction (à choisir) :
  - (a) recommandée : lire `https://packages.ubuntu.com/resolute/python3` avec `lire_page.py`, ajouter le fait ; mettre `Python 3.14.3` dans les deux rapports (blocs de code, sans coût en mots) ; ligne 92 : « Chez toi, le hash sera différent, et Ubuntu 26.04 affiche `Python 3.14.3`[^ubuntu-python3]. » Garder `Python 3.15.0` dans le bloc du relevé, qui est daté.
  - (b) si la page ne peut pas être lue : laisser `Python 3.15.0` dans le relevé, écrire `Python 3.x.y` dans les rapports avec, ligne 92, « recopie la ligne que `python3 --version` affiche chez toi », et `TODO(vérifier)` au journal.

- [majeur] lecon.mdx:304-308 et 317 — **La solution du mini-exercice 2 résume la sortie** alors que la leçon exige « La sortie exacte, copiée, jamais résumée » (tableau, ligne 45) et « la sortie copiée » (erreur 2, ligne 248). Le rapport modèle ne garde que la dernière ligne et perd `File "…/total.py", line 3`, exactement l'information qui « dit souvent où chercher » (ligne 45). La phrase « Tu peux aussi coller la trace entière » présente la bonne pratique comme une option. Correction : dans « Résultat obtenu », coller la trace entière (les six lignes de la sortie relevée, de `Quantité (kg) : 2,5` à `ValueError…`) ; supprimer « Tu peux aussi coller la trace entière. » (−7 mots). On peut remplacer cette phrase par « La ligne 3 de la trace montre où chercher. »

- [majeur] lecon.mdx:217 (exemple 2) et fin de la partie « Fermer l'issue » — **Awa ne sait pas où s'arrêter, ni où s'exercer sans risque.**
  1. Awa rejoue l'exemple 2 dans `~/kara-issues` (`cd ~/kara-issues`, ligne 168). Puis : « Koffi pousse ensuite sa branche et ouvre une pull request ». Le dépôt d'essai n'a pas de remote. Si Awa tape `git push`, elle obtient `fatal: No configured push destination.` (constaté, Git 2.54.0, code 128), sans explication (défaut 13).
  2. La leçon ne propose aucun essai réel de la fermeture. Elle ne met pas non plus en garde contre une issue d'essai ouverte dans le dépôt de la formation. Or la ligne 15 renvoie justement à ce dépôt pour signaler une erreur. La leçon `fork-pr` (ligne 303) le fait déjà : « N'ouvre pas de PR d'essai vers le dépôt de la formation : elle arriverait chez ses mainteneurs. »
  
  Correction (environ +40 mots, à compenser) : après la ligne 217, « Toi, arrête-toi au commit : ton dépôt `kara-issues` n'a pas de remote. » Ajouter, à la fin de l'exemple 2 ou du mini-exercice 2 : « Pour un vrai essai, ouvre une issue dans ton dépôt `ton-pseudo/kara-github`, puis ferme-la avec une PR qui dit `Fixes #1`. N'ouvre pas d'issue d'essai dans le dépôt de la formation : elle arriverait chez ses mainteneurs. » (Vérifier le numéro : c'est `#1` seulement si le dépôt n'a encore ni issue ni PR. Sinon, écrire « le numéro de ton issue ».)

## Mineur

- [mineur] lecon.mdx:136 — « Elle ne la reçoit que si elle a le droit de lire le dépôt. » La citation de `sources.yaml` (f34) est coupée. La phrase complète de la page est : « A person will only be notified about a mention if the person has read access to the repository and, if the repository is owned by an organization, the person is a member of the organization. » La leçon n'est pas fausse (« ne… que si » donne une condition nécessaire), mais elle en omet une. Correction : compléter f34, puis « … le droit de lire le dépôt (et, pour le dépôt d'une organisation, en être membre) ». Ou bien garder la phrase et corriger seulement la citation.
- [mineur] lecon.mdx:134 — « Poser un label demande un niveau d'accès au dépôt appelé « triage » ». La doc dit « Anyone with triage access » : les niveaux au-dessus (écriture, administration) le permettent aussi. Correction : « demande au moins le niveau d'accès « triage » ».
- [mineur] lecon.mdx:122 — « un texte multiplié par un nombre se répète » : vrai pour un entier seulement ; `"2500" * 2.5` lève `TypeError`, et c'est justement le cas que le mini-exercice 2 fait imaginer. Correction : « par un nombre entier ».
- [mineur] lecon.mdx:157 et 228 — « Pour défaire le lien, retire le mot-clé de la description » et « l'un ou l'autre suffit ». Dans l'exemple 2, le mot-clé est **aussi** dans le message de commit : le retirer de la description n'empêche pas la fermeture. La doc (f47) dit que l'issue se ferme quand le commit arrive dans la branche par défaut, sans que la PR soit listée comme liée. Correction : à la ligne 157, ajouter « (un mot-clé resté dans un message de commit fermera quand même l'issue) ». À la ligne 228, « d'après la documentation, l'un ou l'autre suffit ». Le cas du *squash* (le message du commit fusionné peut changer) n'est dans aucune page lue : voir « Faits non vérifiés ».
- [mineur] lecon.mdx:254 et 267 — Mini-exercice 1 (défaut 18). (1) La leçon vient d'enseigner que le message de commit ferme aussi. Une lectrice attentive peut donc se demander ce que disent les commits des six PR. Correction : « Leurs messages de commit n'ont aucun mot-clé. » (+7 mots). (2) Cas 3 : le raisonnement s'arrête à la règle. Ajouter « `#15`, sans mot-clé devant lui, n'est qu'un renvoi, comme au cas 6 ». La déduction est bien appuyée : « Use full syntax for each issue » (page Linking), et les anciennes pages de la doc GitHub (« Closing issues using keywords ») disaient que le mot-clé doit précéder chaque numéro référencé.
- [mineur] lecon.mdx:75-81 — Le bloc met `python3 total.py` avant `python3 --version` et `git log --oneline -1`. Si Awa colle le bloc entier dans le terminal, `input()` lit la ligne suivante, `python3 --version`. Résultat : `ValueError: invalid literal for int() with base 10: 'python3 --version'`, une erreur qu'elle ne comprendra pas. Correction : mettre `python3 total.py` seul dans son bloc (le relevé se découpe pareil), ou écrire « Tape ces commandes une par une ».
- [mineur] lecon.mdx:153 — `Fixes cooperative-kara-exemple/site-karite#3` : la règle 22 ne définit pas de dépôt `site-karite` sous l'organisation. Un dépôt du même nom chez un autre propriétaire ressemble à un fork, et Awa peut confondre. Correction : un autre nom de dépôt sous l'organisation, par exemple `cooperative-kara-exemple/catalogue#3` (dépôt fictif, à dire au journal).
- [mineur] lecon.mdx:234 — « Aïcha fusionne une pull request » dans le dépôt de Koffi. Fusionner demande l'accès en écriture, et Aïcha travaille depuis un fork (règle 22, leçons `fork-pr` et `revue-pr`). Correction : « Koffi fusionne… ». La phrase sur la fermeture reste juste : Koffi est le propriétaire (page Closing an issue, « Repository owners… can close issues opened by others »).
- [mineur] lecon.mdx:238 — Issue 14 : le verdict « Ferme-la quand elle arrive dans `main` » est juste. Il oublie la voie automatique, la plus simple. Correction : « ou mets `Fixes #14` dans la description de la PR qui fusionnera `page-galerie` dans `main` ».
- [mineur] lecon.mdx:228 — « `Fixes #12` est dans la liste » : c'est le mot `Fixes` qui est dans la liste. Correction : « La pull request vise `main`, et `Fixes` est un des neuf mots-clés. »
- [mineur] lecon.mdx:39 — « L'outil de rapport de bug de Git » n'est pas nommé : Awa ne peut ni l'essayer ni le retrouver. Correction : nommer `git bugreport`, ou supprimer les deux phrases et le renvoi `doc-git-bugreport` (−21 mots, utile pour le budget). La règle des trois rubriques reste prouvée par le Quickstart de GitHub.
- [mineur] assets/issues-schema.svg — La flèche en pointillés va de l'étape 4 à l'étape 6, avec la légende « le mot-clé relie la PR à l'issue ». Or l'issue est à l'étape 2 : le schéma semble faire fermer l'issue sans passer par la fusion (défaut 14). Correction : légende « Pointillés : le mot-clé désigne l'issue que la fusion fermera », et la même phrase dans le texte alternatif (ligne 161).
- [mineur] lecon.mdx:48 — La règle de sécurité ne cite que mots de passe et clés. Avec le fil rouge (commandes de la coopérative), le risque réel est de coller dans une issue publique des **données de clients** : noms, numéros de téléphone ou de mobile money. Correction (facultative, +8 mots) : « aucun mot de passe, aucune clé, aucune donnée de client dans une issue ».
- [mineur] lecon.mdx:337 — La définition de « mot-clé de fermeture » dans `<Vocabulaire>` dit « pour fermer l'issue à la fusion ». Elle oublie le message de commit, que la ligne 140 et le Glossaire proposé du journal citent. Correction : « … dans la description d'une PR ou un message de commit, pour fermer l'issue quand le code arrive dans la branche par défaut ».
- [mineur] lecon.mdx:13 — « se lit par tout le monde » : tournure lourde. Correction : « est lisible par tout le monde ».

## Points signalés par le rédacteur : verdicts

- **`Closes: #14, #15` ne ferme que 14** : déduction bien appuyée (« Use full syntax for each issue », exemple `Resolves #10, resolves #123`). Elle est cohérente avec les anciennes pages de la doc GitHub et avec le comportement décrit par la communauté. La formulation « La documentation demande le mot-clé devant chaque numéro » est honnête. Ajouter seulement que `#15` reste un simple renvoi (mineur ci-dessus).
- **« Corrige #13 » crée un renvoi sans fermer** : bien appuyé, car la doc donne une liste fermée de « supported keyword », et f37 dit que citer une issue crée des références. À reformuler avec « renvoi » (premier majeur), pas « lien ».
- **« D'après la documentation » pour la fermeture à la fusion** : bonne formule, à garder. Une seule occurrence suffit, la règle 19 l'explique. La ligne 157 reste à l'indicatif, comme la doc (f38) : c'est juste.
- **Python 3.15.0** : à corriger (deuxième majeur). Ubuntu 26.04 a Python 3.14.3 (packages.ubuntu.com, relevé du 26 décembre 2026, par recherche web : à relire avec `lire_page.py` avant de le citer).
- **Glossaire proposé** : `label GitHub` (A, « lé-beul ») est utile et bien classé. Mieux vaut l'ajouter comme second sens de l'entrée `label` existante (ligne 575, module 1.3), pour qu'une recherche dans le glossaire trouve les deux. `mot-clé de fermeture` (B, *closing keyword*) est utile, bien classé et cohérent avec `mot-clé (le) B *keyword*`. Sa définition au journal est la bonne : reporter le message de commit dans `<Vocabulaire>` (mineur, ligne 337).
- **Longueur** : 1 988 mots confirmés. Voir « Budget de mots ».

## Points vérifiés et justes

- **Mots-clés** : `close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`, `resolved`. Ce sont exactement les neuf de la page Linking. Les règles sont justes, elles aussi :
  - même dépôt : `KEYWORD #ISSUE-NUMBER`, `Closes #10` ;
  - autre dépôt : `KEYWORD OWNER/REPOSITORY#ISSUE-NUMBER` ;
  - plusieurs issues : « Use full syntax for each issue » ;
  - deux-points et majuscules : `Closes: #10`, `CLOSES #10` ;
  - description de PR ou message de commit ; PR vers la branche par défaut, sinon « ignored, no links are created, and merging the PR has no effect » ;
  - commit fusionné dans la branche par défaut ;
  - pour défaire le lien : modifier la description.
- **Mini-exercice 1** : 12, aucune, 14, 16, aucune, aucune. Une seule réponse défendable, une fois les deux précisions du mineur ajoutées.
- **Interface** (règle 21), conforme aux pages Creating an issue et Closing an issue, et datée une fois (ligne 31) : **Issues**, **New issue**, **Get started**, **Open a blank issue**, **Title**, **Submit new issue**, **Close issue**. Suggestions de doublons (titre, 100 caractères, trois au plus, non bloquantes), droit de lecture et issues activées, `Duplicate of` et accès en écriture : conformes.
- **Recherche** : `is:issue`, recherche dans le titre, la description et les commentaires, `is:open` et `is:closed`, majuscules sans effet. Conforme à la page Searching.
- **Labels par défaut** (`bug`, `duplicate`, `good first issue`, `question`) et assignation : conformes.
- **Numéros partagés entre issues et PR** : paraphrase de Pro Git, sans copie.
- **Licences** :
  - pages `docs.github.com/en/…` : CC BY 4.0, vérifié dans le README de `github/docs` (« Creative Commons Attribution 4.0 - for documentation and content in the assets, content, and data folders ») et dans son LICENSE. Licence compatible avec CC BY-SA 4.0, attribution faite par les renvois ;
  - Pro Git : CC BY-NC-SA 3.0, paraphrasé seulement ;
  - doc de Git : GPL-2.0, citée brièvement ;
  - aucune suite longue recopiée ;
  - schéma original.
- **Règle 18** : aucune page `docs.github.com/fr/…` citée. **Règle 19** : aucune action sur GitHub (dépôt d'essai local, relevés avec `expect`). **Règle 22** : `koffi-kara-exemple/site-karite`, identités Koffi Mensah et `example.com`. **Règles 3, 4, 11 et 13** : dépôt `kara-issues`, autre nom s'il existe déjà, `/home/awa`, phrase « Chez toi, le nom, l'adresse… ». **Règle 15** : hash courts de 7 caractères dans la prose.
- **Ton et entraide** (règle 26, AGENTS.md § 6) : rapport et description de PR polis et factuels ; « tu décris le code, pas la personne » ; issues et Discussions présentées comme facultatives (ligne 15) ; aucune aide humaine obligatoire. La ligne 143 du README de la formation dit bien « Pour une erreur ou une idée, ouvre une issue ».
- **Rapport et calculs** : rubriques du rapport conformes au Quickstart (« steps to reproduce the bug, the expected result, and the actual result ») ; `git bugreport` demande les mêmes (page 2.45.0, valable jusqu'à 2.53 : la page 2.53.0 redirige, « last updated in 2.45.0 ») ; 3 × 2 500 = 7 500 et 2,5 × 2 500 = 6 250.
- **Glossaire** : genre et catégorie de `issue (la)` (A) respectés ; `PR` figure dans « Se dit aussi » de `pull request`.

## Budget de mots (pistes, à recompter avec `contenu.py`)

Ajouts estimés : environ +70 à +80 mots (majeurs 1, 2 et 4, mineurs). Pistes pour retirer autant, sans perte pour Awa :
- supprimer les deux phrases sur `git bugreport` (ligne 39) et leur renvoi : −21 ;
- supprimer « Tu peux aussi coller la trace entière. » (ligne 317, majeur 3) : −7 ;
- supprimer le paragraphe sur les doublons marqués par un responsable (ligne 25, travail du mainteneur, hors périmètre de 9.8 qui demande seulement de « chercher si elle existe déjà ») et le renvoi `gh-duplicate` : −31 ;
- supprimer « Le bug n'était pas difficile. Il s'est perdu, c'est tout. » (ligne 5) : −11 ;
- supprimer « Git répond `Switched to a new branch 'correction-total'`. » (ligne 172, déjà vu au chapitre 7) : −7.

## Faits non vérifiés

- Comportement réel de GitHub avec `Closes: #14, #15`, `Corrige #13` et la fusion d'une PR vers une autre branche : non constaté (règle 19). Seule source : la doc actuelle, et d'anciennes pages de la doc GitHub Enterprise trouvées par recherche web.
- Renvoi cliquable créé par `Fixes #14` dans une PR vers une branche autre que celle par défaut : déduit de la page Autolinked references (« Within conversations on GitHub… »), non constaté.
- Fermeture par un mot-clé de message de commit quand la PR est fusionnée en *squash* : aucune page lue n'en parle.
- Mot-clé placé ailleurs qu'en fin de description (au milieu d'une phrase) : la doc ne le précise pas. À ne pas tester dans 0.2-ex39 sans source.
- Version de `python3` dans Ubuntu 26.04 (3.14.3-0ubuntu2) : obtenue par recherche web sur packages.ubuntu.com le 26 décembre 2026, page non lue avec `lire_page.py`.
- Droit de lecture de tout compte sur un dépôt public (ligne 29) : vrai en pratique, mais dans aucune page lue (doute déjà noté au journal).
- Interface réelle de GitHub en décembre 2026 : décrite d'après la doc seulement. Sorties avec Git 2.53 et Python 3.14 sous Ubuntu : non relevées (la trace de Python 3.14 devrait être identique, non constaté).
