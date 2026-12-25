# Relecture élève (étape 7) — module 0.0, chapitre 2 « Te repérer dans ton PC et ton terminal »

Relectrice : persona Awa. Fichier lu en entier (lignes 1 à 1080) : `00-fondations/00-preparer-son-pc/cours/02-te-reperer-dans-ton-pc-et-ton-terminal.mdx`, plus le texte des 5 schémas SVG et leur texte alternatif.

Vérifications faites en vrai : sur un Windows 10 (build 19041, Windows PowerShell 5.1.19041.6456, langue en-US, pas en français), j'ai lancé en lecture seule `cd Documents`, `cd ..`, `cd` seul, `cd ~\Documents`, `cd ~/Documents`, `cd..`, `cd` suivi d'une barre oblique inverse seule, `cd Mes documents` sans guillemets, `whoamy`, et vérifié les alias `ls dir cd pwd cls clear`. Tout correspond au cours : `cd` seul ne bouge pas, `cd..` marche, `cd ~/Documents` marche, `cd Mes documents` donne bien `A positional parameter cannot be found…`, `whoamy` donne bien le bloc annoncé. Je n'ai pas pu vérifier `whoami` (dans mon shell, `whoami` renvoie l'outil de Git Bash, pas `whoami.exe`), ni la complétion Tab, ni Ctrl+C/Ctrl+V (pas de console interactive), ni les écrans en français.

Bilan : 0 bloquant franc, 1 bloquant conditionnel (OneDrive), 9 gênants, 12 détails ou confort.

## Bloquant conditionnel

- [bloquant si OneDrive] leçon 4, lignes 636 et 730-746 (OneDrive ; mini-exercice `naviguer-2`) — Sur beaucoup de PC Windows 10, OneDrive a déplacé Documents. Alors `cd ~\Documents` échoue, ou mène à un dossier vide. Le cours me dit « lance `ls ~`, un dossier `OneDrive…` contient peut-être tes vrais documents ». Il ne dit pas quoi taper ensuite (`cd ~\OneDrive\Documents` ?). Il ne dit pas non plus que le mini-exercice, sa solution et l'exemple 1 changent dans ce cas. Je ne saurais pas finir `naviguer-2`, ni savoir si c'est « normal ». Ce qui m'aurait aidée : un petit paragraphe « Si `cd ~\Documents` échoue : `ls ~`, repère le dossier OneDrive, tape `cd ~\OneDrive\Documents` (le nom peut varier ; recopie-le avec Tab) », placé avant les exemples, pas en fin de leçon.

## Gênants

1. **Messages d'erreur en anglais seulement, alors que mon Windows est en français** — leçon 4, exemples 2 et 3 (lignes 671-695), titre de l'`Erreur` ligne 699, et exemple 1 (en-têtes `Path`, `Directory`, date). La leçon 3 donne une traduction française du bloc d'erreur, pas la leçon 4. Devant « Impossible de trouver le chemin d'accès … car il n'existe pas », je ne reconnaîtrai pas « Cannot find path … because it does not exist ». Même chose pour `Set-Location : Impossible de trouver un paramètre positionnel…`. Aide : donner la première ligne en français pour chaque erreur, comme en leçon 3, et le mot français de l'en-tête `Path` et des colonnes de `ls`.
2. **`TODO(vérifier)` visibles dans le texte de l'apprenante** — lignes 116, 634, 776, 823. Je lis « TODO(vérifier): l'Explorateur d'un Windows en français traduit-il ces noms ? » : je ne sais pas si c'est une consigne, une erreur ou un oubli. La ligne 776 est pire : la copie avec Ctrl+C dépend d'une option dont « le libellé français » et « le réglage par défaut » sont inconnus. Si Ctrl+C ne copie pas chez moi, je ne sais pas où chercher. Aide : régler ces points avant publication (sur Windows 10 en français : où est l'option, et dire que le clic droit sur une sélection copie aussi), ou retirer la phrase.
3. **`a-quoi-sert-2` : consigne et solution se contredisent** — lignes 383-399. L'énoncé me demande d'écrire sur papier ou dans le Bloc-notes, puis « quel outil t'a servi à écrire ? ». Ma réponse honnête : le Bloc-notes. La solution dit « Tu écris dans VS Code ». J'ai réussi le code mais pas la question, qui n'a pas de bonne réponse claire. Aide : demander « quel outil utiliseras-tu une fois installé », ou accepter « Bloc-notes pour l'instant, VS Code ensuite ». « D'où lui donneras-tu l'ordre ? » reste théorique : je ne peux rien lancer.
4. **Dossiers traduits, passage confus** — leçon 4, ligne 634 et leçon 1, ligne 116. « Sous Windows, c'est l'inverse » : l'inverse de quoi ? J'ai compris après relecture : le vrai nom est `Desktop`, l'Explorateur affiche `Bureau`. La leçon 1 dit « tape les vrais noms, `Users` et `Downloads` » sans me dire où voir le vrai nom, ni comment trouver **mon** nom d'utilisateur et mon dossier personnel réels (clic dans la barre d'adresse de l'Explorateur ? `whoami` ?). Aide : « Dans l'Explorateur en français tu vois Bureau et Téléchargements ; dans le terminal, ces dossiers s'appellent Desktop et Downloads. Vérifie avec `ls ~`. » L'exemple `awa.n` (ligne 116) ne dit pas si cela concerne Windows 10 : la source cite Windows 11.
5. **Plusieurs « PowerShell » dans le menu Démarrer** — leçon 3, ligne 432. Sur Windows 10, taper « PowerShell » propose en général « Windows PowerShell », « Windows PowerShell ISE » et « Windows PowerShell (x86) ». Le cours ne dit pas lequel ouvrir, et « Exécuter en tant qu'administrateur » est juste à côté. Aide : « choisis celui qui s'appelle exactement Windows PowerShell, sans ISE ni (x86) ».

6. **Terminal, shell, PowerShell : je ne sais plus qui est quoi** — leçon 3, lignes 422-424 et 432. « Le terminal, c'est la fenêtre ; le shell, le programme derrière. » Puis « PowerShell contient lui aussi un shell » et « ouvre ton terminal (PowerShell) ». PowerShell est-il le terminal ou le shell ? Aide : « Sous Windows, la fenêtre s'appelle Windows PowerShell : c'est à la fois la fenêtre et le shell. On dit simplement terminal. » De plus « applet de commande » (cmdlet) n'est jamais défini alors que le message d'erreur l'emploie.
7. **Machine virtuelle et RAM, pas rassurant** — leçon 2, lignes 310-312. « WSL 2 utilise une petite machine virtuelle légère. » Je n'ai pas lu « machine virtuelle » avant (le chapitre 1 parle de virtualisation). Avec 8 Go de RAM, je me demande si WSL mange ma mémoire. Aide : une définition en une ligne et « le chapitre 1 a vérifié que ton PC peut la faire tourner ».
8. **Le copier-coller n'est jamais pratiqué** — leçon 5, lignes 855-888. `terminal-bases-1` est un quiz ; `terminal-bases-2` pratique Tab, flèche Haut et `cls`, mais ni copier, ni coller, ni Ctrl+C pour arrêter. Le cours cite `ping -t` (ligne 808) sans dire ce qu'est `ping`, et ne donne aucune commande sûre à interrompre ; l'exercice 4 porte donc sur une commande que je ne connais pas. Aide : un mini-exercice pratique « sélectionne `cd ~` dans cette page, Ctrl+C, puis Ctrl+V dans PowerShell, relis, Entrée », et pour l'arrêt : une commande inoffensive qui dure, ou dire clairement qu'on ne la pratique pas maintenant.
9. **Leçon 2 : « quatre outils » ne correspond pas aux quatre postes** — lignes 253-266. L'intro parle de « Python, Git, VS Code et WSL » ; l'atelier en quatre postes contient VS Code, Python, terminal, Git (WSL absent, terminal pas à installer). Ensuite « Son interpréteur est disponible sur python.org » (ligne 294) peut me pousser à le télécharger tout de suite sous Windows, avec mon forfait de 2 Go, alors que Python tournera dans Ubuntu. Aide : « Ne télécharge rien maintenant ; au chapitre 3, tu l'installeras dans Ubuntu. »

## Détails et confort

- Leçon 1, ligne 55 : « un dossier n'est d'ailleurs qu'un fichier spécial » est abstrait et inutile ; « les règles de nom sont les mêmes » arrive avant que j'aie vu les règles.
- Leçon 1, lignes 71 et 164 : « types de fichiers connus » non défini. Sous Windows, retirer `.txt` dans l'Explorateur déclenche un avertissement (« le fichier risque de devenir inutilisable »). Le cours dit de ne pas changer l'extension, puis me demande de le faire, sans parler de cet avertissement. Prévoir : « Windows demande confirmation : réponds Oui, ici c'est voulu. »
- Leçon 1, ligne 82 : l'entrée Linux de « Afficher les extensions » ne donne aucune action.
- Leçon 1, lignes 103 et 132 : `/tmp/` jamais expliqué ; le « dossier caché » du chapitre 4 n'est pas nommé (`.git`), ni dit s'il est visible sous Windows.
- Leçon 1 (lignes 120 et 246) dit que `~` est pour Mac et Linux ; la leçon 4 montre qu'il marche aussi dans PowerShell. Pas une contradiction, mais une phrase d'annonce aiderait.
- Leçon 2, ligne 276 : « décale les lignes tout seul » (indentation, mot jamais vu). Ligne 280 : « assistants » d'IA non définis. Ligne 286 : « une leçon du chapitre 5 » ; le chapitre 5 du module s'appelle « Sauvegarder et vérifier » (fiche), ce n'est pas clair. Ligne 292 : « mode interactif » cité sans suite.
- Leçon 3, ligne 436 : « ne la confonds pas avec l'invite de la section suivante » : phrase tordue (« Invite de commandes » et « invite » = prompt), relue trois fois.
- Leçon 3, ligne 459 : « la touche d'effacement » : laquelle ? « Retour arrière » n'est nommée qu'en leçon 5. Ligne 469 : `pwd` cité avant la leçon 4. Ligne 460 : « une liste de dossiers qui rangent les programmes » (le PATH) non nommé.
- Leçon 5, lignes 774-776 : PSReadLine, « fenêtre de console », Quick Edit, Enable Ctrl key shortcuts : beaucoup de jargon pour peu d'action utile. Je retiens seulement « sélectionne puis Ctrl+C ». À raccourcir.
- Tableau (lignes 814-823) : deux cases Mac disent « voir sous le tableau » et dessous c'est un `TODO(vérifier)`. Pas mon cas, mais un lecteur Mac n'a pas la réponse.
- Répétition : les erreurs `notes.py.txt`, « terme non reconnu », « Cannot find path » et `Ctrl+C` sont écrites deux fois (dans leur leçon, puis presque mot pour mot dans « Erreurs fréquentes »). Les marques de notes `[^…]` (une par phrase) hachent la lecture dans le dépôt brut. Le Vocabulaire n'a ni terminal, ni WSL, ni Git, ni VS Code, ni Python.
- Mini-exercices : `naviguer-1` est la copie exacte du schéma de la leçon (je réponds en regardant l'image) ; `a-quoi-sert-1` est un appariement très facile. Utile mais mince pour s'entraîner.

## Mini-exercices

Faits dans ma tête avant d'ouvrir la solution, puis comparés. Les commandes de `naviguer-2` ont été vérifiées en vrai (voir en-tête) ; Tab (`terminal-bases-2`) non.

- fichiers-dossiers-1 : réussi (C:\ ; C:\Users\aminata ; factures ; facture-mars ; pdf).
- fichiers-dossiers-2 : réussi (/home/kossi/projets/budget.csv ; ~/projets/budget.csv ; non, les majuscules comptent).
- a-quoi-sert-1 : réussi 5/5.
- a-quoi-sert-2 : code réussi (ville = "Bafoussam"). Question « quel outil t'a servi » : ratée selon la solution (voir gênant 3).
- terminal-1 : réussi 3/3.
- terminal-2 : réussi (whoami, whoamy, partie utile du message, fermer).
- naviguer-1 : réussi (…\Downloads).
- naviguer-2 : réussi (`cd ~\Documents`, `pwd`, `ls`, `cd ~`) sur un PC sans OneDrive ; en cas de OneDrive, bloquée (voir bloquant conditionnel).
- terminal-bases-1 : réussi 5/5.
- terminal-bases-2 : réussi en théorie ; non exécuté.

Indices utilisés : aucun (ce chapitre n'a pas d'exercice avec `indices.md`). Aucun dossier `solution/` ouvert.

## Risques

- Forfait : aucun téléchargement dans ce chapitre. Mais voir gênant 9 sur python.org.
- Perte de fichiers : seule mention de danger (ligne 588, supprimer dans le mauvais dossier), sans commande de suppression enseignée. Aucun risque dans ce chapitre.
- Sécurité : conseils clairs (pas d'administrateur, Ctrl+V puis relire, extensions affichées). Le clic droit pour coller est déconseillé à juste titre.
- Si PowerShell s'ouvre quand même en administrateur par erreur (invite `PS C:\Windows\system32>`), le cours ne dit pas comment le reconnaître. Un mot dans la section « L'invite » suffirait.

## Ce que j'ai retenu, avec mes mots

1. Un fichier a un nom et une extension après le dernier point ; Windows peut la cacher, donc j'affiche les extensions, et changer l'extension ne change pas le contenu.
2. Le path est l'adresse complète du fichier, de `C:\` (Windows) ou `/` (Mac, Linux) jusqu'au nom, et `~` désigne mon dossier personnel.
3. VS Code sert à écrire, Python à exécuter, le terminal à donner les ordres, Git à garder les versions ; WSL fera tourner Ubuntu dans Windows au chapitre 3, et rien de cela n'est encore installé.
4. Dans PowerShell, j'attends l'invite, je tape une commande exacte puis Entrée ; `pwd` dit où je suis, `ls` ce qu'il y a, `cd` me déplace (`cd ..` pour remonter, `cd ~` pour rentrer chez moi) ; un message d'erreur se lit, il ne casse rien.
5. Ctrl+C sert d'abord à arrêter, donc je sélectionne avant de copier ; je colle avec Ctrl+V et je relis ; la flèche Haut rappelle une commande, Tab complète un nom, `cls` nettoie l'écran.

---

## Suite donnée (Claude, 30 novembre 2026)

Appliqué :

- OneDrive (bloquant conditionnel) : `naviguer` dit quoi faire si `cd ~\Documents` échoue ou montre un dossier vide (`ls ~`, entrer dans le dossier `OneDrive…`, remplacer `~\Documents` dans les exercices).
- `naviguer` : message en français annoncé comme traduit, à lire pareil ; vrais noms en anglais sous Windows, et l'invite montre le vrai nom du dossier personnel.
- `a-quoi-sert` : solution du mini-exercice 2 alignée sur l'énoncé (papier ou Bloc-notes aujourd'hui, VS Code au chapitre 3) ; « quatre téléchargements » ; machine virtuelle définie ; ne pas télécharger Python maintenant.
- `terminal` : choisir « Windows PowerShell » et non ISE ou (x86) (page Microsoft) ; la fenêtre et le shell s'appellent tous deux PowerShell.
- `terminal-bases` : `Ctrl+C` pratiqué sans risque (taper `whoami` sans `Entrée`, puis `Ctrl+C`).
- Cadre : vocabulaire complété (terminal, Python, Git, VS Code, WSL) ; glossaire : entrée Git.

Non appliqué, pour le mainteneur :

1. Quatre `TODO(vérifier)` visibles : noms traduits par l'Explorateur d'un Windows en français (« Utilisateurs », « Téléchargements », leçons 1 et 4) ; libellé français et réglage par défaut de l'option *Enable Ctrl key shortcuts* de la console (leçon 5) ; flèche Haut et `Ctrl+C` dans le Terminal du Mac (leçon 5). Un relevé sur un Windows 10 en français les lèverait presque tous.
2. Que faire si `Ctrl+C` ne copie pas la sélection dans PowerShell : dépend du point 1.
3. Avertissement de Windows quand on change une extension (« Si vous modifiez l'extension… ») : aucune page lue ; à relever sur un Windows en français.
4. Place de WSL dans 8 Go de RAM : relève de la leçon `wsl` (chapitre 3).
5. Les encadrés `Erreur` du cadre reprennent ceux des leçons, comme au chapitre 1 : garder (révision) ou alléger ?
6. Messages et en-têtes de PowerShell relevés sur un Windows en anglais : les sorties en français restent à relever.
