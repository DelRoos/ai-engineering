# Relecture expert 1 — 0.0/fichiers-dossiers (30 novembre 2026)

Relecteur : sous-agent `relecteur-expert`. Point de départ : `audits/tableau-faits.md`, puis les pages de `pages/` pour les lignes douteuses. Vérifications exécutées : Python 3.13 (`python notes.py.txt`, `python notes.py`), PowerShell 5.1 (`Test-Path`, `Resolve-Path ~`). Les recherches web du 30 novembre 2026 sont signalées.

Bilan : 0 bloquant, 7 majeurs, 14 mineurs.

## Bloquant

Aucun.

## Majeur

- [majeur] lecon.mdx:98 — « Python ne le reconnaîtra pas comme un fichier `.py`. » — Faux tel qu'écrit. Python n'examine pas l'extension d'un script : `python notes.py.txt` s'exécute. Ce qui échoue, c'est `python notes.py`, parce que ce nom n'existe pas. — Preuve (exécution, Python 3.13, Windows 10) : `python notes.py.txt` affiche `bonjour` ; `python notes.py` répond `can't open file '...\notes.py': [Errno 2] No such file or directory`. — Correction : décrire le vrai symptôme. « Quand tu taperas `python notes.py`, Python répondra qu'il ne trouve pas le fichier (`No such file or directory`) : ce nom n'existe pas, le vrai est `notes.py.txt`. » Ajouter ce symptôme à l'`<Erreur>` de la ligne 124 : c'est celui qu'Awa verra dans le terminal.

- [majeur] lecon.mdx:3, 25, 36 — Le scénario de départ (deux fichiers affichés « notes », dont `notes.py`) perd une condition. Windows ne cache l'extension que des types de fichiers qu'il **connaît**. Le réglage s'appelle d'ailleurs « Masquer les extensions des fichiers dont le type est connu ». Au chapitre 2, ni Python ni VS Code ne sont installés (chapitre 3). `.py` n'est donc probablement associé à aucune application. L'Explorateur afficherait alors `notes.py` en entier, avec une icône générique. Par ailleurs, « Windows peut aussi la cacher » (ligne 25) n'a pas de renvoi et minimise le comportement par défaut. — Preuve : la page ms-extensions dit seulement « Si vous ne voyez pas les extensions… » (pas de « par défaut ») ; recherche web du 30/11/2026 (ninjaone, lecrabeinfo, clubic) : « Par défaut, Windows masque les extensions de fichiers pour les types de fichiers connus ». Aucune page Microsoft lue ne le confirme. — Correction : (1) prendre pour le scénario deux types connus d'un Windows neuf, par exemple `notes.txt` et `notes.jpg`, ou bien garder `notes.py` en disant que l'autre fichier est `notes.py.txt` (le piège de l'exemple 2) ; (2) écrire « Windows cache par défaut l'extension des types de fichiers qu'il connaît », avec une source lue. Sinon : `TODO(vérifier)`. Vérifier aussi sur un Windows 10 neuf en français si `.py` est masqué sans Python.

- [majeur] lecon.mdx:13, 5, 144 — Le titre « L'extension : le vrai type du fichier » contredit la section de la ligne 38 (« Changer l'extension ne change pas le fichier »). L'extension est une **étiquette** qui annonce le type. Le vrai type, c'est le format du contenu. La solution de la ligne 144 renforce l'idée fausse : « c'est l'extension qui donne le type ». Si Awa renomme `photo.jpg` en `photo.pdf`, la leçon elle-même dit que ce n'est pas un PDF. — Preuve : f3 (ms-extensions) « cela ne convertit pas pour autant le fichier en un autre format » ; f10 (apple-extensions) « L'extension […] indique le type du fichier ». — Correction : titre « L'extension : l'étiquette du type » ; ligne 15 « qui indique le type » ; ligne 5 « reconnaître le type annoncé par un fichier » ; ligne 144 « Type annoncé : un document PDF (l'extension `pdf` l'indique) ».

- [majeur] lecon.mdx:15 — « une extension de trois ou quatre caractères » et « deux parties séparées par un point ». Deux lignes plus bas, `py` (deux caractères) contredit la règle. L'exemple 2 (`notes.py.txt`) a deux points. La citation Microsoft simplifie : la reprendre telle quelle donne un fait faux pour le fichier central de la formation. — Preuve : f1 ; glossaire (docs/glossaire.md, ligne 30) « après le dernier point » ; f15 (GNOME) « la partie derrière le dernier . ». — Correction : « puis une extension, souvent de trois ou quatre caractères (`py` n'en a que deux), placée après le dernier point ».

- [majeur] lecon.mdx:63 et mini-exercice 1 (ligne 136) — Les noms affichés et les vrais noms ne sont pas expliqués. (1) `C:\Utilisateurs\` est en format code, dans le chapitre où Awa pratique PowerShell : elle peut le taper. Or ce dossier n'existe pas. (2) Le `TODO(vérifier)` est visible par l'apprenante, en pleine liste (et c'est une phrase de 22 mots). (3) La leçon cite « tes Téléchargements, ton Bureau » (ligne 61), puis le mini-exercice 1 écrit `Downloads` sans rien dire. Sur un Windows en français, l'Explorateur affiche « Téléchargements », alors que le path réel est `Downloads`. C'est le même mécanisme que pour `Users`. Sur Mac, le Finder fait pareil. — Preuve : PowerShell, `Test-Path "C:\Utilisateurs"` → `False` ; `Test-Path "C:/Users"` → `True`. La page ms-knownfolderid en français est elle-même traduite à tort (`%USERPROFILE%\Téléchargements`, ligne 990 de `pages/96a3442faba3175b.txt`) : elle ne peut pas servir de source pour le vrai nom. Recherche web du 30/11/2026 : le nom affiché vient d'un `desktop.ini` (`LocalizedResourceName`) ; seules des sources non officielles le décrivent (forum generation-nt, mundobytes). Le billet Microsoft « The Old New Thing » du 4 novembre 2010 (devblogs.microsoft.com) est une piste à lire. — Correction : lever le TODO par une phrase générale et sourcée. « L'Explorateur et le Finder traduisent certains noms à l'écran : tu vois "Utilisateurs" et "Téléchargements", mais le path réel, celui qu'on tape dans le terminal, est `C:\Users\…\Downloads`. » Ne pas écrire `C:\Utilisateurs\` en format code, ou préciser aussitôt « ne le tape pas ». Dans le mini-exercice 1, ajouter une ligne : « `Downloads` est le dossier que l'Explorateur affiche "Téléchargements" ». Si aucune source officielle n'est trouvée, garder le TODO dans `journal.md`, pas dans la leçon.

- [majeur] lecon.mdx:34 — « Tu n'as donc rien à régler. » C'est une déduction présentée comme un fait. La source dit seulement que le renommage sélectionne la partie avant le dernier point. Elle ne dit pas que Fichiers affiche toujours les extensions. — Preuve : f15 (gnome-files-rename), seule citation. — Correction : trouver une page GNOME qui le dit, ou écrire « Le gestionnaire Fichiers montre le nom complet, extension comprise » avec `TODO(vérifier)` dans le journal ; sinon, retirer la conclusion.

- [majeur] lecon.mdx:21 et 25 (sécurité) — Il manque un cas d'échec qui relève de la sécurité. La leçon présente `exe` comme « un programme qu'on peut lancer » et explique que l'extension est cachée. Elle ne dit pas le danger : avec les extensions cachées, un `facture.pdf.exe` reçu par message s'affiche `facture.pdf`. C'est la raison de sécurité d'« affiche toujours les extensions ». Awa reçoit des fichiers par WhatsApp ou par e-mail. — Preuve : recherche web du 30/11/2026 : clubic, « Extensions cachées des fichiers et virus » (un fichier VBS vu comme un fichier texte « à cause du paramètre par défaut de Windows ») ; aucune page lue dans `sources.yaml`. Le point de contrôle de la fiche (« jamais depuis un lien reçu par message ») va dans ce sens. — Correction : ajouter deux ou trois phrases, ou un encadré Attention, avec une source officielle à lire (ANSSI, cybermalveillance.gouv.fr ou Microsoft). « Un fichier qui finit par `.exe` alors qu'on t'a annoncé une facture ou une photo : ne l'ouvre pas. »

## Mineur

- [mineur] lecon.mdx:98 et 130 (exemple 2, erreur 2) — Quand Fatou affiche les extensions et retire `.txt`, Windows ouvre une fenêtre de confirmation (« Si vous modifiez l'extension du fichier, il risque de devenir inutilisable… »). C'est un blocage non anticipé : une débutante peut cliquer « Non ». Le journal dit que la phrase a été retirée faute de source. — Preuve : recherche web du 30/11/2026 (askleo, windowsreport, forum futura-sciences) ; pas de page Microsoft trouvée. — Correction : chercher une source (ou une capture sur un Windows en français) et ajouter « Windows te demande de confirmer : réponds Oui ». Sinon : `TODO(vérifier)` dans le journal.

- [mineur] lecon.mdx:126 — Symptôme « un fichier qui s'affiche « notes » ou « notes.py » ». Avec `notes.py.txt` et les extensions cachées, l'Explorateur affiche `notes.py`, jamais `notes`. — Correction : « un fichier qui s'affiche `notes.py` a une icône de texte ».

- [mineur] lecon.mdx:20-21 — `jpg` et `exe` n'ont pas de renvoi, alors que f9 et f8 (ms-extensions) les prouvent. — Correction : ajouter le renvoi ms-extensions.

- [mineur] lecon.mdx:31-32 — Libellé de la case. Le texte suit la page Microsoft (« Extensions de nom de fichier »). Les guides en français relèvent « Extensions de noms de fichiers » sur l'interface réelle de Windows 10 et 11. — Preuve : recherche web du 30/11/2026 (lecrabeinfo, justgeek, clubic) ; non vérifié sur un Windows en français. — Correction : vérifier sur une capture, ou écrire la case « Extensions de noms de fichiers » (ou « … de nom de fichier »).

- [mineur] lecon.mdx:33 — « Finder, puis Réglages » ne vaut que pour macOS 13 Ventura et plus récent. Avant, le menu s'appelle « Préférences ». Le chapitre 1 prévoit des Mac anciens. — Preuve : la page apple-extensions a un sélecteur de version (macOS Monterey 12 et plus anciens) ; non lu dans les versions anciennes. — Correction : lire la version Monterey de la page, puis ajouter « (Préférences sur un macOS plus ancien) ».

- [mineur] lecon.mdx:55 — « Mac et Linux commencent par une barre oblique ». La partie Linux n'est prouvée que par une page Apple (f28). — Preuve : debian-arborescence, « B.2.1. La racine », suivie de la liste `/bin/`, `/home/`… — Correction : ajouter un renvoi debian-arborescence pour Linux, avec une citation dans `sources.yaml`.

- [mineur] lecon.mdx:75 — « Windows traite `NOTES`, `Notes` et `notes` comme le même nom » est plus fort que la source. f20 est une consigne aux développeurs (« considérez… comme étant identiques »), pas la description du comportement. — Correction : citer une page qui décrit le comportement, par exemple Microsoft Learn « Ajuster le respect de la casse » (WSL), qui sera utile au chapitre 3. À lire et extraire avant usage.

- [mineur] lecon.mdx:172 vs 75, 161 — « Sous Linux, une majuscule change le nom » (affirmatif) contredit le « peuvent » des lignes 75 et 161. De plus, la leçon regroupe sans cesse « Mac et Linux ». Or un Mac est en général insensible à la casse par défaut : Awa sur Mac peut généraliser à tort. — Correction : « Sous Linux, une majuscule peut changer le nom » ; ne rien dire du Mac sans source, ou chercher une page Apple (APFS).

- [mineur] lecon.mdx:67 et 171 — « Le terminal le remplace » : c'est l'interpréteur de commandes (le shell) qui remplace `~` (f31 : « les interpréteurs de commandes »). Par ailleurs, `~` marche aussi dans PowerShell, l'outil de pratique du chapitre 2. « Sur Mac et Linux, `~` désigne… » laisse croire le contraire. — Preuve : PowerShell 5.1, `(Resolve-Path ~).Path` renvoie `C:\Users\<nom>`. — Correction : « le terminal » peut rester (le shell n'est pas encore défini), mais ajouter, avec une source PowerShell, « PowerShell le comprend aussi », ou le garder pour la leçon `naviguer`.

- [mineur] lecon.mdx:54 et 69 — « deux-points » (`:`) à la ligne 54, puis « deux points, `..` » à la ligne 69. Pour une lectrice B1, c'est la même expression pour deux signes différents. — Correction : « deux points à la suite (`..`) ».

- [mineur] lecon.mdx:136-142 — Mini-exercice 1 ambigu. « Donne le disque » : `C` ou `C:\` ? « Le dossier personnel » : la solution donne le path complet `C:\Users\aminata`, alors que l'exemple 1 (ligne 86) donne `Users\moussa`. — Correction : aligner l'exemple 1 et la solution (« `C:\Users\moussa` : son dossier personnel »), et demander « le path du dossier personnel ».

- [mineur] assets/fichiers-dossiers-schema.svg et lecon.mdx:50 — L'arbre est celui de Windows (`C:\` puis `Users`). L'encadré « Linux : barre / » montre `/home/moussa/…`, qui ne suit pas l'arbre dessiné. Le texte alternatif dit « le même path écrit deux fois ». Combiné à la ligne 57 (« Windows penche à gauche… »), cela suggère que seul le séparateur change. Or la racine et le dossier personnel changent aussi. — Correction : titre de l'encadré « Linux : / et /home au lieu de C:\Users » ; texte alternatif et desc du SVG : « le path équivalent sous Linux, qui part de / et passe par /home ».

- [mineur] lecon.mdx:42 et 120 — « Enregistrer sous » ne couvre pas toujours le cas d'ouverture, photo vers PDF (Paint ou Photos n'enregistrent pas en PDF). La phrase n'a pas de renvoi. — Preuve : apple-extensions (déjà lue) : « Si vous souhaitez modifier le format d'un fichier, utilisez l'app qui a servi à créer ce fichier. […] Aperçu peut convertir de nombreux types de fichiers graphiques. » — Correction : s'appuyer sur cette citation (renvoi apple-extensions) et écrire « utilise l'application qui sait lire le fichier ; elle propose souvent « Enregistrer sous » ou « Exporter » ».

- [mineur] lecon.mdx:63 — (1) Le nom tiré de l'adresse e-mail est limité à Windows 11, alors qu'Awa est sous Windows 10. La phrase « Ne sois donc pas surprise » s'adresse pourtant à tout le monde. Formuler sans condition de version : « ton dossier peut porter un autre nom que ton prénom, par exemple `awa.n` ». (2) « surprise » accorde au féminin un tutoiement qui s'adresse à tout apprenant : préférer « Ne t'étonne pas ».

## Conformité et format

- Glossaire : le tableau des faits signale « fichier », « dossier », « extension », « path » et « dossier personnel » comme absents. Ils sont bien dans `docs/glossaire.md` (lignes 28 à 32), mais la modification n'est pas encore validée (git status : docs/glossaire.md modifié). À valider avec le chapitre. Catégories conformes au plan (path A ; les autres B).
- Format MDX : Notion, Exemple, Erreur, MiniExercice et Solution, `#### À retenir` sont conformes à la notion `pc-pret` du chapitre 1. `contenu.py` sur le fichier seul donne deux alertes : « 2 Erreur (3 attendues) » et « TODO(vérifier) ». Les bloquants de front matter et de sections viennent du lancement hors chapitre : ils sont normaux pour une notion isolée.
- Licences : aucune reprise longue. Le Crabe Info (tous droits réservés) ne sert que pour deux faits courts, reformulés.
- Longueur : environ 1 735 mots, dans la fourchette. Le mécanisme, l'analogie avec sa limite et les cas d'échec sont présents. Les manques signalés plus haut (types connus, noms traduits, double extension) sont ceux qu'Awa rencontrera sur son Windows 10 en français.

## Faits non vérifiés

- `.py` est-il masqué par l'Explorateur d'un Windows 10 neuf en français, sans Python ni VS Code ? (non testé : PC de relecture en anglais, avec Python installé).
- Libellé exact de la case sous Windows 10 et 11 en français (« Extensions de noms de fichiers » ou « … de nom de fichier »).
- Libellé exact de la fenêtre de confirmation de Windows quand on change une extension.
- Affichage « Utilisateurs » et « Téléchargements » par l'Explorateur en français : confirmé seulement par des forums, pas par une page Microsoft lue.
- Le nom tiré des cinq premiers caractères de l'e-mail vaut-il aussi pour Windows 10 avec un compte Microsoft ? (la source ne parle que de Windows 11).
- Comportement de la casse sur Mac (APFS) : non vérifié.

Sources des recherches web (30 novembre 2026) :
- https://www.ninjaone.com/fr/blog/afficher-les-extensions-de-nom-de-fichier
- https://lecrabeinfo.net/tutoriels/afficher-extensions-noms-de-fichiers-dans-windows/
- https://www.clubic.com/actualite-621-extensions-cachees-des-fichiers-et-virus.html
- https://www.generation-nt.com/reponses/le-dossiers-utilisateurs-apparait-maintenant-avec-le-libelle-users-entraide-225452.html
- https://mundobytes.com/fr/Desktop-ini-sous-Windows--qu%27est-ce-que-c%27est-/
- https://devblogs.microsoft.com/oldnewthing/20101104-00/?p=12353
- https://askleo.com/what_does_if_you_change_a_file_name_extension_the_file_may_become_unusable_mean/
