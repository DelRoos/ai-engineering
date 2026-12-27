# Glossaire de la formation

Ce glossaire fixe **comment chaque terme technique est écrit dans toute la formation** : en anglais ou en français, avec quel genre, et comment le prononcer. Il garantit qu'un même mot ne change pas d'un module à l'autre.

Règles d'usage : `docs/guide-pedagogique.md` § 3.1. En bref :

- **A — Terme anglais** : le mot du métier, gardé en anglais dans une phrase française (« fais un commit »).
- **B — Mot transparent** : le mot français, avec l'anglais entre parenthèses à la première apparition (« une fonction (*function*) »).

## Contribuer au glossaire

- Avant d'écrire un cours, vérifie ici chaque terme technique. S'il manque, **ajoute-le dans ce fichier en même temps que le cours**, dans la bonne section, par ordre alphabétique.
- Choisis la catégorie A si les développeurs francophones disent le mot en anglais au travail, dans les offres d'emploi ou en entretien. En cas de doute, choisis A : c'est l'objectif de la formation.
- La prononciation est une **approximation pour un francophone**, à donner seulement pour les mots souvent mal prononcés.
- Le module indique où le terme est défini pour la première fois.

Colonnes : **Terme** (avec son genre en français) · **Cat.** · **Se dit aussi** · **Définition courte** · **Prononciation** · **Module**.

## Le PC et son système

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| 64 bits (un système, un processeur) | B | *64-bit*, x64 | Façon dont le processeur et le système traitent les données ; nécessaire pour la formation | — | 0.0 |
| build de Windows (le), numéro de build | A | — | Numéro précis de la version de Windows (par exemple 19045) : plus il est grand, plus Windows est récent. À ne pas confondre avec le *build* du code (ci-dessous) | « bild » | 0.0 |
| cœur (le) | B | *core* | Unité de calcul du processeur ; un processeur en a plusieurs | — | 0.0 |
| disque (le), stockage | B | *disk*, *storage* | Partie du PC qui garde les fichiers et les programmes installés, même PC éteint | — | 0.0 |
| commande (la) | B | *command* | Ordre court tapé dans le terminal : le nom d'un programme, parfois suivi d'autres mots (`whoami`, `cd Documents`) | — | 0.0 |
| distribution (la) | B | *distribution*, *distro* | Variante de Linux (Ubuntu, Debian…) | « dis-tro » | 0.0 |
| dossier (le), répertoire | B | *folder*, *directory* | Contenant qui range des fichiers et d'autres dossiers | « di-rèk-to-ri » | 0.0 |
| dossier personnel (le) | B | *home directory*, *home*, dossier de départ (Mac) | Dossier propre à chaque utilisateur (`C:\Users\nom`, `/home/nom`), noté `~` sur Mac et Linux | « hôm » | 0.0 |
| dossier de travail (le) | B | *working directory*, dossier actif, répertoire courant | Dossier où se trouve le shell ; `pwd` l'affiche, `cd` le change | « weur-king di-rèk-to-ri » | 0.0 |
| alias (l', m.) | B | *alias* | Autre nom d'une commande : dans PowerShell, `ls` est un alias de `Get-ChildItem` | — | 0.0 |
| extension (l', f.) | B | *file extension* | Fin du nom d'un fichier, après le dernier point (`.py`, `.pdf`), qui indique son type | — | 0.0 |
| invite (l', f.) | B | *prompt* (du shell) | Texte au début de la ligne du terminal qui signale que le shell attend une commande (`PS C:\Users\awa>`, `awa@pc:~$`). Le *prompt* d'un LLM est autre chose (étape 3) | — | 0.0 |
| fichier (le) | B | *file* | Contenu enregistré sous un nom : texte, photo, programme | « faïl » | 0.0 |
| path (le) | A | chemin | Adresse complète d'un fichier : les dossiers depuis le sommet du disque, puis son nom (`C:\Users\awa\notes.py`, `/home/awa/notes.py`) | « pass » (th anglais) | 0.0 |
| path absolu, path relatif (le) | A | chemin absolu, chemin relatif (*absolute path*, *relative path*) | Absolu : part du sommet du disque (`/`, `C:\`) ou du dossier personnel (`~`), marche de partout. Relatif : part du dossier de travail | — | 0.0 |
| ESU (l') | A | *Extended Security Updates*, mises à jour de sécurité étendues | Programme de Microsoft qui prolonge les correctifs de sécurité de Windows 10 22H2 après la fin de son support | « eu-èss-you » | 0.0 |
| presse-papiers (le) | B | *clipboard* | Mémoire où l'ordinateur garde ce que tu copies, jusqu'à ce que tu le colles | « klip-bord » | 0.0 |
| pilote (le) | B | *driver* | Petit programme qui fait marcher une pièce du PC (wifi, son, écran) | — | 0.0 |
| processeur (le) | B | *processor*, *CPU* | Composant qui exécute les calculs du PC | « si-pi-you » | 0.0 |
| RAM (la) | A | mémoire vive | Mémoire qui garde les programmes ouverts ; elle se vide quand on éteint le PC | « ram » | 0.0 |
| système d'exploitation (le) | B | *operating system*, *OS* | Programme qui pilote le PC et lance les autres (Windows, macOS, Linux) | « o-èss » | 0.0 |
| shell (le) | A | interpréteur de commandes | Programme qui lit les commandes tapées dans le terminal et les exécute (PowerShell, bash, zsh). À ne pas confondre avec l'interpréteur Python | « chèl » | 0.0 |
| terminal (le) | B | *terminal*, console, ligne de commande (*command line*) | Fenêtre où l'on tape des commandes au lieu de cliquer. Sous Windows, l'application « Invite de commandes » en est un, mais la formation utilise PowerShell puis Ubuntu | — | 0.0 |
| virtualisation (la) | B | *virtualization* | Fonction du processeur qui permet de faire tourner un autre système dans le sien ; WSL en a besoin | — | 0.0 |
| WSL (le) | A | sous-système Windows pour Linux | Outil de Windows qui fait tourner Linux à l'intérieur de Windows | « dou-ble-vé-èss-èl » | 0.0 |
| BIOS (le), UEFI | A | *firmware* | Programme qui démarre le PC avant Windows et garde ses réglages | « bi-oss », « u-é-f-i » | 0.0 |
| clé de produit (la) | B | *product key* | Code de 25 caractères qui active une copie de Windows | — | 0.0 |
| compte administrateur (le) | B | *administrator account* | Compte qui a le droit d'installer des programmes et de changer les réglages du PC | — | 0.0 |
| espace non alloué (l') | B | *unallocated space* | Place d'un disque qui n'appartient à aucune partition | — | 0.0 |
| licence numérique (la) | B | *digital license* | Droit d'utiliser Windows enregistré pour un PC, sans code à taper | — | 0.0 |
| menu de démarrage (le) | B | *boot menu* | Liste des supports (disque, clé USB) d'où le PC peut démarrer, ouverte par une touche à l'allumage | — | 0.0 |
| mise à jour (la) | B | *update* | Correction de la version installée d'un logiciel ou d'un système, sans changer de version | — | 0.0 |
| mise à niveau (la) | B | *upgrade* | Passage d'un logiciel ou d'un système à une nouvelle version | « eup-grède » | 0.0 |
| partition (la) | B | *partition* | Zone séparée d'un disque | — | 0.0 |
| apt | A | APT (*Advanced Packaging Tool*) | Outil d'Ubuntu qui installe et met à jour les logiciels en ligne de commande (`sudo apt update`, `sudo apt upgrade`) | « a-pé-té » | 0.0 |
| bash | A | — | Le shell d'Ubuntu et de la plupart des Linux ; son invite ressemble à `awa@pc:~$` | « bache » | 0.0 |
| dépendance (la) | B | *dependency* | Paquet ou bibliothèque dont un autre a besoin pour marcher ; apt ou pip l'installent avec lui. Au sens large, tout ce dont une fonction a besoin pour donner son résultat : date, réglage, autre fonction (0.3) | — | 0.0 |
| index des paquets (l', m.) | B | *package index* | Liste des paquets disponibles et de leurs versions, gardée sur ton disque par apt ; `apt update` la rafraîchit | — | 0.0 |
| paquet (le) | B | *package* (Linux) | Fichier qui contient un logiciel prêt à installer avec apt. Pour le code Python installé avec pip, voir « package » | — | 0.0 |
| PPA (le) | A | *Personal Package Archive* | Source de logiciels pour Ubuntu tenue par un particulier, non vérifiée par Canonical | « pé-pé-a » | 0.0 |
| PATH (le) | A | — | Liste des dossiers où le shell cherche les commandes ; « Add to PATH » rend la commande `code` utilisable | « pass » | 0.0 |
| sudo | A | — | Mot placé devant une commande pour la lancer avec les droits du superutilisateur ; demande ton mot de passe | « sou-dou » | 0.0 |
| superutilisateur (le) | B | *superuser*, *root* | Compte de Linux qui peut tout faire sur le système, y compris tout casser | « rout » | 0.0 |

## Outils du développeur

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| `.gitignore` (le) | A | — | Fichier texte placé dans un dépôt pour lister les fichiers et dossiers (comme `.venv/`) que Git doit ignorer | « guit-ig-nor » | 0.1 |
| `*args` | A | *arbitrary positional arguments* | Paramètre précédé d'une étoile dans `def` qui rassemble tous les arguments positionnels supplémentaires dans un `tuple` (`()` s'il n'y en a aucun) | « star-argz » | 0.1 |
| `**kwargs` | A | *keyword arguments* | Paramètre précédé de deux étoiles en fin de `def` qui rassemble tous les arguments nommés supplémentaires dans un dictionnaire (`{}` s'il n'y en a aucun) | « dabeul-star-ké-ouargz » | 0.1 |
| `__all__` | A | *dunder all* | Liste de chaînes de caractères définissant les noms publics (ou sous-modules) exportés lors d'un `from ... import *` | « deun-deur ôl » | 0.1 |
| `__cause__` | A | *dunder cause* | Attribut d'une exception contenant la cause directe définie explicitement avec `raise ... from err` | « deun-deur kôz » | 0.1 |
| `__context__` | A | *dunder context* | Attribut d'une exception contenant l'erreur précédente qui était en cours de traitement (`except`, `finally`, `with`) lorsqu'une nouvelle exception a été levée | « deun-deur kon-tèkst » | 0.1 |
| `__eq__` | A | *dunder eq* | Méthode spéciale appelée par l'opérateur `==` pour comparer deux objets par valeur (renvoie un booléen ou `NotImplemented`) | « deun-deur i-kiou » | 0.1 |
| `__init__` | A | *dunder init* | Méthode spéciale appelée automatiquement à l'instanciation pour initialiser les attributs de l'objet | « deun-deur i-nit » | 0.1 |
| `__init__.py` | A | — | Fichier spécial placé dans un dossier pour en faire un package régulier Python, exécuté automatiquement lors du premier import du package | « deun-deur i-nit point paï » | 0.1 |
| `__iter__` | A | *dunder iter* | Méthode spéciale appelée par `iter()` et `for` pour obtenir l'itérateur d'un objet | « deun-deur i-teur » | 0.1 |
| `__len__` | A | *dunder len* | Méthode spéciale appelée par `len()` (et par `bool()` si `__bool__` manque) qui renvoie la longueur d'un objet (entier `>= 0`) | « deun-deur lène » | 0.1 |
| `__main__` | A | *dunder main* | Valeur prise par `__name__` dans l'environnement d'exécution principal, et nom du fichier `__main__.py` exécuté lors du lancement d'un package avec `python3 -m` | « deun-deur mèïn » | 0.1 |
| `__name__` | A | *dunder name* | Variable globale créée automatiquement dans chaque module Python contenant le nom du module lors d'un import, ou `"__main__"` lors d'une exécution directe | « deun-deur nèïm » | 0.1 |
| `__next__` | A | *dunder next* | Méthode spéciale appelée par `next()` pour obtenir l'élément suivant d'un itérateur, ou lever `StopIteration` s'il est épuisé | « deun-deur nèkst » | 0.1 |
| `__repr__` | A | *dunder repr* | Méthode spéciale appelée par `repr()` pour renvoyer la représentation officielle et sans ambiguïté d'un objet, utile au débogage | « deun-deur rèp-reur » | 0.1 |
| `__str__` | A | *dunder str* | Méthode spéciale appelée par `str()`, `format()` et `print()` pour renvoyer une représentation textuelle lisible d'un objet | « deun-deur ès-té-èr » | 0.1 |
| ABC (l', f.) | A | *Abstract Base Class* | Abréviation usuelle de classe de base abstraite en Python (`abc.ABC`) | « a-bé-cé » | 0.1 |
| action de nettoyage (l', f.) | B | *clean-up action* | Opération placée dans `finally` (ou gérée par `with`) pour libérer une ressource ou remettre un état au propre à la fin d'un traitement | — | 0.1 |
| accumulateur (l', m.) | B | *accumulator* | Variable initialisée avant une boucle et mise à jour à chaque tour pour construire un résultat progressif (somme, produit, texte) | — | 0.1 |
| action (l', f.) | A | — | Dans GitHub Actions, bloc réutilisable qu'un step appelle avec `uses` (`actions/checkout@v7`) | « ak-cheun » | 0.2 |
| adresse noreply (l', f.) | A | *noreply email address* | Adresse fournie par GitHub (`ID+USERNAME@users.noreply.github.com`) à mettre dans `git config user.email` pour que tes commits ne montrent pas ta vraie adresse | « no-ri-plaï » | 0.2 |
| affectation (l', f.) | B | *assignment* | Opération qui associe un nom de variable à une valeur en mémoire avec le signe `=` | — | 0.1 |
| affectation augmentée (l', f.) | B | *augmented assignment* | Raccourci qui combine une opération et une affectation sur la même variable (`+=`, `-=`, `*=`) | — | 0.1 |
| alias générique (l', m.) | B | *generic alias* | Annotation de type paramétrée entre crochets pour préciser le contenu d'une collection (`list[int]`, `dict[str, int]`, `set[str]`) | — | 0.1 |
| all | A | — | Fonction intégrée qui renvoie `True` si tous les éléments d'un itérable sont vrais (ou si l'itérable est vide) | « ôl » | 0.1 |
| analyse statique (l', f.) | B | *static analysis* | Analyse du code source réalisée sans l'exécuter pour détecter des erreurs ou des écarts de style | — | 0.1 |
| ancre (l', f.) | B | *anchor* | Symbole d'une regex (`^`, `$`) qui fixe une position (début ou fin de chaîne) sans consommer de caractère | — | 0.1 |
| antislash (l', m.) | B | *backslash* | Caractère `\` qui introduit une séquence d'échappement dans une chaîne (`\n`, `\t`, `\\`) | — | 0.1 |
| any | A | — | Fonction intégrée qui renvoie `True` si au moins un élément d'un itérable est vrai, et `False` si l'itérable est vide | « é-ni » | 0.1 |
| aplatissement (l', m.) | B | *flattening* | Transformation d'une liste de listes en une seule liste plate à un niveau | — | 0.1 |
| appel (l', m.) | B | *call* | Le fait de faire travailler une fonction en écrivant son nom suivi de parenthèses : `print("Bonjour")` | « kol » | 0.1 |
| arborescence (l', f.) | B | *directory tree* | Hiérarchie de dossiers imbriqués les uns dans les autres sur un disque | — | 0.1 |
| `argparse` | A | — | Module de la bibliothèque standard Python qui analyse les arguments de la ligne de commande, génère `--help` et signale les erreurs de syntaxe ou de type | « arg-parss » | 0.1 |
| argument (l', m.) | B | *argument* | Valeur donnée à une fonction entre ses parenthèses : dans `print("Prix :", 100)`, deux arguments | « ar-guiou-mènt » | 0.1 |
| argument nommé (l', m.) | B | *keyword argument* | Argument donné avec son nom, un signe `=` et sa valeur : `sep=" \| "` | « ki-weurd ar-guiou-mènt » | 0.1 |
| argument positionnel (l', m.) | B | *positional argument* | Argument passé à une fonction sans son nom, associé au paramètre selon sa position dans l'appel | — | 0.1 |
| arrange-act-assert (l', m.) | A | AAA ; préparer, agir, vérifier | Façon d'écrire un test en trois temps : préparer les données, faire l'action, comparer le résultat | « a-rèïndj akt a-seurt » | 0.3 |
| `ASCII` | A | *American Standard Code for Information Interchange* | Jeu de caractères de base sur un octet (lettres non accentuées, chiffres, ponctuation simple) | « as-ki » | 0.2 |
| `assert` | A | — | Instruction Python qui vérifie une condition interne et lève `AssertionError` si elle est fausse (ignorée avec l'option `-O`) | « a-seurt » | 0.1 |
| assertion (l', f.) | B | *assertion* | Condition qu'un programme tient pour vraie à un point précis de son exécution pour détecter un bug interne | — | 0.1 |
| `AssertionError` (la) | A | échec d'assertion | Exception levée par Python lorsqu'une instruction `assert` échoue en mode normal | « a-seur-cheune-è-reur » | 0.1 |
| associativité (l', f.) | B | *associativity* | Règle qui fixe l'ordre d'évaluation de deux opérateurs de même priorité (de gauche à droite, sauf `**` de droite à gauche) | — | 0.1 |
| attribut (l', m.) | B | *attribute* | Donnée attachée à un objet en Python, lue avec un point (`sale.price`) | — | 0.1 |
| AttributeError (l', f.) | A | erreur d'attribut | Exception levée par Python quand on tente d'accéder à un attribut inexistant ou de modifier un attribut en lecture seule (comme sur un `namedtuple`) | « a-tri-biout-è-reur » | 0.1 |
| autocomplétion (l', f.) | B | *autocompletion*, complétion automatique | Fonction de l'éditeur de code qui propose automatiquement la suite d'un nom ou les méthodes d'un type pendant la frappe | — | 0.1 |
| `aware` | A | conscient de son fuseau | Se dit d'un objet `datetime` ou `time` qui porte une information de fuseau horaire (`utcoffset()` ne renvoie pas `None`), par opposition à un objet naïf | « a-ouère » | 0.1 |
| barre d'état (la) | B | *status bar* | Bande tout en bas de VS Code qui affiche l'état en cours, par exemple `WSL: Ubuntu` | — | 0.0 |
| `BaseException` (la) | A | — | Classe de base de toutes les exceptions en Python, dont dérivent `Exception` ainsi que des cas spéciaux comme `KeyboardInterrupt` et `SystemExit` | « béïss-èk-sèp-cheune » | 0.1 |
| bibliothèque (la) | B | *library* | Code écrit par d'autres, qu'on importe pour s'en servir | « laï-brè-ri » | 0.1 |
| bibliothèque standard (la) | B | *standard library* | Ensemble des modules fournis directement avec Python (`math`, `statistics`, `collections`), utilisables sans installation ni connexion | — | 0.1 |
| binaire (le) | B | *binary* | Système de numération en base 2 (uniquement `0` et `1`) utilisé en mémoire par les ordinateurs | — | 0.1 |
| bisect (le) | A | bissection (traduction française de la documentation de Git) ; `git bisect` | Session de recherche du premier commit qui a changé un comportement, en coupant l'historique en deux à chaque test (`git bisect start`, `good`, `bad`, `run`, `reset`) | « baï-sèkt » | 0.2 |
| blame (le) | A | fichier annoté (Pro Git en français) | Commande Git (`git blame <fichier>`) qui affiche, pour chaque ligne d'un fichier, le dernier commit qui l'a modifiée, son auteur et sa date ; un `^` devant le hash marque une ligne du premier commit du dépôt, jamais modifiée depuis | « bléïm » | 0.2 |
| bloc de code (le) | B | *code block*, *suite* | Ensemble d'instructions regroupées sous un en-tête terminé par `:` et délimitées par l'indentation | — | 0.1 |
| bool | A | — | Type des valeurs de vérité `True` et `False` en Python, sous-classe de `int` | « boul » | 0.1 |
| booléen | B | *boolean* | Valeur logique qui vaut vrai (`True`) ou faux (`False`) | — | 0.1 |
| boucle (la) | B | *loop* | Structure (`while`, `for`) qui répète l'exécution d'un bloc d'instructions tant qu'une condition est vraie ou sur un itérable | — | 0.1 |
| boucle externe (la) | B | *outer loop* | Dans deux boucles imbriquées, la boucle qui englobe l'autre | — | 0.1 |
| boucle imbriquée (la) | B | *nested loop* | Boucle placée à l'intérieur du bloc d'une autre boucle ; elle s'exécute en entier à chaque tour de la boucle qui la contient | — | 0.1 |
| boucle infinie (la) | B | *infinite loop* | Boucle `while` dont la condition reste toujours vraie et qui ne s'arrête jamais d'elle-même | — | 0.1 |
| boucle interne (la) | B | *inner loop* | Dans deux boucles imbriquées, la boucle placée à l'intérieur de l'autre | — | 0.1 |
| branche (la) | B | *branch* | Pointeur léger et déplaçable vers un commit, qui fait avancer une ligne de travail sans toucher aux autres branches | — | 0.2 |
| branche amont (la) | B | *upstream branch*, *upstream* ; branche suivie | Branche distante (comme `origin/main`) reliée à une branche locale ; cible par défaut de `git pull` et `git push` sans argument, réglée par `git clone` ou `git push -u`. À ne pas confondre avec le remote nommé `upstream` | « eup-strim » | 0.2 |
| branche de suivi à distance (la) | B | *remote-tracking branch* | Étiquette locale (`origin/main`) qui montre où était une branche du dépôt distant au dernier échange réseau ; Git la déplace lui-même (`git fetch`, `git pull`, `git push`), on n'y fait pas de commit | — | 0.2 |
| branche protégée (la) | B | *protected branch* | Branche sur laquelle GitHub refuse un push ou une fusion tant que les conditions choisies (pull request, contrôle vert…) ne sont pas remplies | « pro-tèk-tid brannch » | 0.2 |
| break (le) | A | — | Mot-clé Python qui interrompt immédiatement la boucle `for` ou `while` englobante la plus proche | « brèk » | 0.1 |
| bug (le) | A | bogue | Erreur dans un programme | « beug » | 0.1 |
| build (le) | A | — | Étape qui prépare le code pour qu'il puisse être lancé ou livré. Pour le numéro de version de Windows, voir « build de Windows » | « bild » | 0.2 |
| `bytes` | A | — | Type Python immuable représentant une suite brute d'octets (`0` à `255`), obtenu avec `str.encode()` ou en mode binaire | « baïts » | 0.1 |
| callback (le) | A | fonction de rappel | Fonction passée en argument à une autre fonction pour que celle-ci l'appelle au moment voulu | « kôl-bak » | 0.1 |
| `capsys` | A | — | Fixture fournie par pytest qui donne au test le texte affiché sur `stdout` et `stderr`, à lire avec `capsys.readouterr()` | « kap-sis » | 0.3 |
| `CapWords` | A | *PascalCase*, *CamelCase* | Convention de nommage PEP 8 qui met une majuscule au début de chaque mot sans tiret bas, utilisée pour les noms de classes et d'exceptions (`InsufficientBalanceError`) | « kap-weurdz » | 0.1 |
| caractère d'échappement (le) | B | *escape character* | Caractère (souvent l'antislash `\` en bash) qui retire au caractère suivant son sens spécial pour le faire lire littéralement | — | 0.2 |
| casse (la) | B | *case* | Distinction entre lettres majuscules et minuscules dans un nom ou un texte | — | 0.1 |
| chaîne de caractères (la) | B | *string* | Texte manipulé en Python (type `str`), entouré de guillemets simples ou doubles | — | 0.1 |
| chaînage d'exceptions (le) | B | *exception chaining* | Mécanisme par lequel Python relie une nouvelle exception à l'erreur précédente via `__context__` (implicite) ou `__cause__` (`raise ... from err`), ou masque l'affichage du contexte (`raise ... from None`) | — | 0.1 |
| champ (le) | B | *field* | Dans une dataclass, variable de classe dotée d'un type hint qui devient un attribut géré par `@dataclass` ; dans un fichier texte (`cut`, `awk`), morceau d'une ligne découpée selon un séparateur (`$1`, `$2`…) | — | 0.1 |
| cherry-pick (le) | A | picorage, sélection de commit | Commande Git (`git cherry-pick <hash>`) qui reprend le changement d'un commit précis et l'enregistre comme un nouveau commit, avec un nouveau hash, sur la branche courante | « tché-ri pik » | 0.2 |
| CI (la) | A | intégration continue, *continuous integration* | Habitude d'envoyer souvent son code dans un dépôt partagé et de le vérifier automatiquement à chaque envoi | « si-aï » | 0.2 |
| classe (la) | B | *class* | Modèle qui définit un nouveau type d'objet en Python en regroupant ses données et ses méthodes | — | 0.1 |
| classe abstraite (la) | B | *abstract class*, *abstract base class*, `ABC` | Modèle incomplet héritant de `abc.ABC` qui définit un contrat de méthodes obligatoires et ne peut pas être instancié tant qu'il reste au moins une méthode abstraite non redéfinie | — | 0.1 |
| classe parente (la) | B | *parent class*, *base class* | Classe dont une autre classe hérite des attributs et des méthodes | — | 0.1 |
| clause (la) | B | *clause* | Partie d'une instruction composée formée d'un en-tête (mot-clé + deux-points) et d'un bloc indenté | — | 0.1 |
| clé SSH (la) | B | *SSH key*, paire de clés | Paire de fichiers créée par `ssh-keygen` : une clé privée qui reste sur ton PC et une clé publique (`.pub`) que tu ajoutes à GitHub pour te connecter sans mot de passe | « klé ès-ès-ach » | 0.2 |
| cloner | B | *clone* | Copier un dépôt Git distant sur ton ordinateur avec tout son historique (`git clone`) | « klô-né » | 0.0 |
| `cls` | A | *class parameter* | Paramètre passé par convention en premier argument d'une méthode de classe (`@classmethod`) pour recevoir la classe appelante | « cé-èl-èss » | 0.1 |
| code de sortie (le) | B | *exit code*, *exit status* | Entier qu'un programme renvoie au shell en se terminant : `0` pour un succès, une autre valeur pour un échec ; il se fixe avec `sys.exit()` en Python, avec `exit` dans un script shell, et `$?` l'affiche | — | 0.1 |
| code review (la) | A | revue de code | Relecture du code par une autre personne (ou par soi-même) avant de l'intégrer | « code ri-viou » | 0.2 |
| codes de récupération (les, m.) | B | *recovery codes* | Codes de secours à usage unique (16 sur GitHub), donnés à l'activation de la double authentification, qui remplacent le second facteur si tu le perds | — | 0.2 |
| collecte (de tests) (la) | B | *collection*, *test collection* | Première étape de pytest : il importe les fichiers de tests et dresse la liste des tests à lancer. À ne pas confondre avec la collecte de données | — | 0.3 |
| commentaire (le) | B | *comment* | Note précédée de `#` dans le code, ignorée par Python, pour expliquer le pourquoi aux humains | — | 0.1 |
| commit (le) | A | — | Enregistrement d'un ensemble de modifications dans Git, avec un message, signé du nom et de l'adresse de son auteur | — | 0.0 |
| committer (le) | A | validateur (Pro Git en français) | Personne qui a enregistré un commit dans Git ; elle peut différer de l'auteur, qui a fait le travail (`git commit --author`) | « ko-mi-teur » | 0.2 |
| comparaison enchaînée (la) | B | *chained comparison* | Écriture de plusieurs comparaisons sur une même ligne, comme `100 <= price <= 500` | — | 0.1 |
| composabilité (la) | B | *composability* | Capacité à assembler de petites fonctions existantes pour construire un traitement plus grand | — | 0.1 |
| composition (la) | B | *composition* | Conception où une classe contient des objets d'autres classes dans ses attributs (relation « a un ») pour leur déléguer des tâches | — | 0.1 |
| concaténation (la) | B | *concatenation* | Collage de deux chaînes de caractères bout à bout avec l'opérateur `+` | — | 0.1 |
| constante (la) | B | *constant* | Variable définie au niveau du module en majuscules avec tirets bas (`MAX_DISCOUNT`) dont la valeur ne doit pas changer pendant l'exécution | — | 0.1 |
| constructeur (le) | B | *constructor* | Méthode spéciale `__init__` qui initialise une nouvelle instance lors de sa création | — | 0.1 |
| constructeur alternatif (le) | B | *alternate constructor* | Méthode de classe (`@classmethod`, souvent nommée `from_...`) qui fabrique et renvoie une instance à partir d'un autre format que `__init__` | — | 0.1 |
| `context manager` (le) | A | gestionnaire de contexte | Objet qui implémente `__enter__()` et `__exit__()` pour encadrer l'exécution d'un bloc `with` et libérer automatiquement une ressource à la sortie | « kon-tèkst ma-na-djeur » | 0.1 |
| Conventional Commits (la convention) | A | Commits Conventionnels | Convention qui place un type (`feat`, `fix`, `docs`…) devant le titre d'un message de commit, pour l'équipe et les outils automatiques | « kon-vèn-cheu-neul ko-mits » | 0.2 |
| couverture des branches (la) | B | *branch coverage* | Mesure qui compte aussi les chemins possibles après chaque condition (`if` vrai, `if` faux), et pas seulement les lignes. Rien à voir avec une branche Git | — | 0.3 |
| coverage (la) | A | couverture de tests, *test coverage*, *code coverage* | Part du code exécutée pendant les tests, en pourcentage ; elle montre les lignes oubliées, sans prouver que le résultat des autres est juste | « keu-veu-ridj » | 0.3 |
| `dataclass` (la) | A | classe de données, *data class* | Classe décorée avec `@dataclass` qui génère automatiquement `__init__()`, `__repr__()` et `__eq__()` à partir de ses champs typés | « da-ta-klass » | 0.1 |
| débogueur (le) | B | *debugger* | Outil qui lance un programme, le met en pause où tu veux, et montre alors ses variables et sa pile d'appels | « di-beu-gueur » | 0.3 |
| debug (le), déboguer | A | débogage, débugger | Chercher et corriger un bug. À l'oral, on entend surtout « débugger » | « di-beug » | 0.3 |
| `Decimal` | A | — | Type du module `decimal` qui représente et calcule les nombres décimaux exactement en base 10, avec une précision réglable (28 chiffres par défaut) | « dé-si-meul » | 0.1 |
| décorateur (le) | A | *decorator* | Fonction qui reçoit une fonction et renvoie une nouvelle fonction pour la transformer, appliquée avec la syntaxe `@decorateur` | « dé-co-ra-teur » | 0.1 |
| def | A | — | Mot-clé Python qui introduit la définition d'une fonction (`def nom():`) | « dèf » | 0.1 |
| default_factory (la) | A | fabrique par défaut | Paramètre et attribut d'un `defaultdict` contenant la fonction appelée sans argument pour fournir la valeur initiale d'une clé absente (`None` par défaut) | « di-folt-fak-to-ri » | 0.1 |
| defaultdict (le) | A | — | Sous-classe de `dict` du module `collections` qui appelle automatiquement une fabrique (`default_factory`) pour créer la valeur d'une clé absente lors d'un accès par crochets | « di-folt-dikt » | 0.1 |
| délégation (la) | B | *delegation* | Technique orientée objet où une classe confie une tâche à un autre objet qu'elle conserve en attribut | — | 0.1 |
| délimiteur (le) | B | *delimiter* | Caractère unique qui sépare deux colonnes (`cut -d`) ou les parties d'une commande `sed` (`s\|\|\|`) | — | 0.2 |
| dépendance transitive (la) | B | *transitive dependency* | Package dont une bibliothèque installée a elle-même besoin pour fonctionner, capturé automatiquement par `pip freeze` | — | 0.1 |
| dépôt (le) | B | *repository*, *repo* | Dossier suivi par Git, qui garde tout l'historique du code | « ri-po » | 0.0 |
| dépôt nu (le) | B | *bare repository* | Dépôt sans dossier de travail, qui ne garde que l'historique ; les serveurs comme GitHub en utilisent, et `git init --bare` en crée un | — | 0.2 |
| detached HEAD (le) | A | HEAD détaché | État où `HEAD` désigne directement un commit, et non le nom d'une branche (pendant un bisect ou un rebase, par exemple) ; un commit fait dans cet état n'avance aucune branche | « di-tatcht hèd » | 0.2 |
| dictionnaire (le) | B | *dictionary*, `dict` | Collection modifiable qui associe des clés uniques et hachables à des valeurs quelconques, en conservant l'ordre d'insertion (`{"mil": 100}`) | — | 0.1 |
| `diff` (le) | A | différence | Affichage ligne par ligne des ajouts (`+`) et suppressions (`-`) entre deux versions d'un fichier | « dif » | 0.1 |
| différence symétrique (la) | B | *symmetric difference* | Opération sur deux ensembles (`^` ou `.symmetric_difference()`) qui garde les éléments présents dans un seul des deux, mais pas dans les deux | — | 0.1 |
| division entière (la) | B | *floor division* | Division qui renvoie le quotient entier arrondi vers moins l'infini (`//`), par exemple `7 // 2` donne `3` | — | 0.1 |
| docstring (la) | A | *documentation string*, chaîne de documentation | Chaîne littérale placée en première instruction d'une fonction, d'une classe ou d'un module, stockée dans `__doc__` | « dok-string » | 0.1 |
| doctest (le) | A | — | Module de Python qui lance les exemples écrits après `>>>` dans les docstrings et compare ce qui s'affiche au texte attendu ; aussi, un de ces exemples | « dok-test » | 0.3 |
| documentation (la) | B | *documentation*, *docs* | Manuel officiel qui décrit le fonctionnement, les paramètres et les exemples d'un langage ou d'un outil | — | 0.1 |
| donnée imbriquée (la) | B | *nested data* | Collection placée à l'intérieur d'une autre collection (par exemple une liste de dictionnaires) | — | 0.1 |
| dotfile (le) | A | fichier caché | Fichier ou dossier Linux dont le nom commence par un point (`.gitignore`, `.bashrc`), masqué par défaut par `ls` | « dot-faïl » | 0.2 |
| double authentification (la) | B | *two-factor authentication*, 2FA | Vérification d'identité en deux étapes : mot de passe plus code temporaire sur téléphone | « tou-fak-teur » | 0.0 |
| draft pull request (la) | A | brouillon de PR, *draft PR* | Pull request marquée comme travail en cours : elle ne peut pas être fusionnée tant qu'on ne l'a pas marquée prête pour la relecture (*ready for review*) | « draft poul ri-kouest » | 0.2 |
| duplication de code (la) | B | *code duplication* | Répétition d'un même bloc d'instructions à plusieurs endroits d'un programme | — | 0.1 |
| `dunder` | A | *double underscore* | Identifiant entouré de deux tirets bas de chaque côté (`__init__`, `__file__`), réservé aux attributs et méthodes spéciaux documentés de Python | « deun-deur » | 0.1 |
| `duck typing` (le) | A | typage par comportement | Style de programmation qui ne vérifie pas le type d'un objet avant d'agir, mais appelle directement la méthode attendue en supposant qu'elle existe | « deuk taï-ping » | 0.1 |
| complétion (la) | B | *completion*, *tab completion* | Le shell termine un nom (commande, fichier, dossier) quand tu appuies sur `Tab` | — | 0.0 |
| compréhension de dictionnaire (la) | B | *dict comprehension*, *dictionary comprehension* | Syntaxe concise entre accolades `{cle: valeur for ...}` qui construit un dictionnaire en une expression | — | 0.1 |
| compréhension de liste (la) | B | *list comprehension*, liste en compréhension | Syntaxe concise entre crochets (`[expr for x in it]`) qui crée une nouvelle liste en transformant et éventuellement en filtrant un itérable | — | 0.1 |
| compréhension d'ensemble (la) | B | *set comprehension* | Syntaxe concise entre accolades `{expr for ...}` qui construit un ensemble sans doublons en une expression | — | 0.1 |
| compteur (le) | B | *counter* | Accumulateur qui augmente ou diminue de `1` à chaque tour ou selon une condition pour compter des éléments | — | 0.1 |
| `conftest.py` (le) | A | — | Fichier que pytest ouvre tout seul : ses fixtures servent à tous les tests du dossier et de ses sous-dossiers, sans import | « conne-f-test point paï » | 0.3 |
| conteneur (Python) (le) | B | *container* | Objet qui regroupe plusieurs valeurs (`list`, `tuple`, `set`, `dict`). À ne pas confondre avec le conteneur Docker (section Production, module `4.3`) | — | 0.1 |
| continue (le) | A | — | Mot-clé Python qui interrompt le tour en cours d'une boucle et passe tout de suite à l'itération suivante | « kon-ti-niou » | 0.1 |
| conversion (la) | B | *type conversion*, *cast* | Création d'une nouvelle valeur dans un autre type (`int()`, `float()`, `str()`) | — | 0.1 |
| copie profonde (la) | B | *deep copy* | Copie récursive qui duplique aussi tous les objets modifiables contenus dans une structure imbriquée (`copy.deepcopy()`) | — | 0.1 |
| copie superficielle (la) | B | *shallow copy* | Copie d'une liste qui crée une nouvelle liste externe mais conserve des références vers les sous-objets internes (`copy()`, `[:]`, `list()`) | — | 0.1 |
| Counter (le) | A | compteur (`collections.Counter`) | Sous-classe de dictionnaire du module `collections` qui compte les occurrences d'objets hachables et renvoie `0` pour toute clé absente | « kaoun-teur » | 0.1 |
| court-circuit (le) | B | *short-circuit* | Évaluation paresseuse de `and` et `or` : Python s'arrête dès que le premier opérande suffit à déterminer le résultat | — | 0.1 |
| `CSV` (le) | A | *Comma-Separated Values* | Format de fichier texte qui stocke un tableau dont les colonnes sont séparées par un caractère (virgule ou point-virgule) | « cé-èss-vé » | 0.1 |
| Dependabot | A | — | Robot de GitHub qui signale les dépendances à risque et ouvre des pull requests pour les mettre à jour | « di-pènn-da-bott » | 0.2 |
| DVCS (le) | A | *Distributed Version Control System* | Gestionnaire de versions distribué (comme Git) où chaque PC garde une copie complète du dépôt | « dé-vé-cé-ès » | 0.2 |
| `EAFP` | A | *Easier to Ask for Forgiveness than Permission* | Style Python consistant à exécuter directement une opération et à attraper l'exception (`try` / `except`) si elle échoue | « i-a-èf-pi » | 0.1 |
| early return (l', m.) | A | retour anticipé | Technique qui consiste à quitter tôt une fonction avec `return` dès qu'une condition particulière ou d'erreur est vérifiée, afin d'éviter les blocs imbriqués | « eur-li ri-teurne » | 0.1 |
| `editable install` (l', m.) | A | installation en mode développement | Installation locale (`pip install -e .`) qui relie le dossier source à l'environnement Python sans copier les fichiers, rendant les modifications de code immédiatement actives | « é-di-ta-beul inn-stôl » | 0.1 |
| écart-type (l', m.) | B | *standard deviation* | Mesure de la dispersion des valeurs autour de la moyenne, exprimée dans la même unité que les données (`stdev()` pour un échantillon, `pstdev()` pour une population) | — | 0.1 |
| effet de bord (l', m.) | B | *side effect* | Action produite par un code en plus de renvoyer une valeur (afficher à l'écran, écrire dans un fichier, modifier une variable ou une collection existante) | — | 0.1 |
| en place | B | *in-place* | Modification directe d'un objet mutable en mémoire, sans créer de nouvel objet ; la méthode renvoie alors `None` | — | 0.1 |
| encodage (l', m.) | B | *encoding* | Règle qui associe chaque caractère Unicode à une suite d'octets (`UTF-8`, `cp1252`) | — | 0.1 |
| en-tête (l', m.) | B | *header* | Première ligne d'un fichier CSV (ou d'un message/tableau) qui donne le nom de chaque colonne | — | 0.1 |
| enregistrement (l', m.) | B | *record* | Unité de lecture d'`awk`, qui correspond par défaut à une ligne complète (`$0`) | — | 0.2 |
| ensemble (l', m.) | B | *set* | Collection modifiable, non ordonnée et sans doublons en Python (`{"mil", "bissap"}`, `set()`) | — | 0.1 |
| entrée vide (l', f.) | B | *empty input* | Saisie utilisateur sans aucun caractère (`""`), souvent causée par un appui direct sur Entrée | — | 0.1 |
| entrées/sorties (les, f.) | B | *input/output*, *I/O* | Échanges d'un programme avec l'extérieur (saisie clavier avec `input()`, affichage avec `print()`, lecture ou écriture de fichiers) | — | 0.1 |
| enumerate | A | — | Fonction intégrée qui associe un compteur (`0` par défaut, réglable avec `start`) à chaque élément d'un itérable lors d'un parcours | « i-niou-meu-rèït » | 0.1 |
| environnement virtuel (l', m.) | B | *virtual environment*, venv | Python à part, dans un dossier, où l'on installe les outils d'un projet sans toucher au reste du système ; créé avec le module venv | « vi-ène-vi » | 0.0 |
| EOFError (la) | A | erreur de fin de fichier | Exception levée par Python quand `input()` atteint la fin d'un flux sans lire de données | « i-o-èf-è-reur » | 0.1 |
| épuisé, épuisée | B | *exhausted* | État d'un itérateur ou d'un générateur qui a déjà fourni tous ses éléments et lève `StopIteration` au prochain appel à `next()` | — | 0.1 |
| espace de nommage (l', m.) | B | *namespace* | Espace où Python associe les noms (variables, fonctions, modules) aux objets correspondants pour éviter les collisions | « nèïm-spèïss » | 0.1 |
| évaluation paresseuse (l', f.) | B | *lazy evaluation* | Stratégie qui calcule chaque valeur uniquement au moment où le programme la demande, sans tout stocker à l'avance | — | 0.1 |
| `except` | A | — | Mot-clé Python qui introduit un bloc exécuté lorsqu'une exception du type indiqué survient dans le `try` qui précède | « èk-sèpt » | 0.1 |
| exception (l', f.) | B | *exception* | Erreur détectée pendant l'exécution d'un programme Python (`TypeError`, `NameError`, `ZeroDivisionError`) | — | 0.0 |
| `Exception` (la) | A | — | Classe de base de toutes les exceptions non fatales en Python (dont dérivent `OSError`, `LookupError`, `ValueError`), à distinguer de `BaseException` | « èk-sèp-cheune » | 0.1 |
| exception active (l', f.) | B | *active exception* | Exception en cours de traitement dans un bloc `except`, qui peut être relancée telle quelle avec `raise` sans argument | — | 0.1 |
| exception personnalisée (l', f.) | B | *user-defined exception*, *custom exception* | Classe d'erreur créée par le programmeur en dérivant d'`Exception` pour signaler et attraper un cas métier précis | — | 0.1 |
| expansion des noms de fichiers (l', f.) | B | *filename expansion*, *globbing* | Opération par laquelle le shell remplace un motif contenant des jokers par la liste triée des chemins correspondants avant de lancer la commande | — | 0.2 |
| expression (l', f.) | B | *expression* | Morceau de code Python qui s'évalue pour produire une valeur (`1500 * 3`) | — | 0.1 |
| expression conditionnelle (l', f.) | B | *conditional expression*, opérateur ternaire | Expression de la forme `a if cond else b` qui évalue `cond` en premier et renvoie `a` si elle est vraie, sinon `b` | — | 0.1 |
| expression génératrice (l', f.) | B | *generator expression* | Syntaxe proche d'une compréhension entre parenthèses qui produit ses valeurs une par une sans créer de liste en mémoire | — | 0.1 |
| extension (de VS Code) (l', f.) | B | *extension* | Module qu'on ajoute à VS Code pour lui apprendre une chose de plus (WSL, Python). À ne pas confondre avec l'extension d'un fichier | — | 0.0 |
| fast-forward (le) | A | avance rapide | Fusion où Git avance seulement le pointeur de la branche courante jusqu'au commit fusionné, sans créer de commit, car cette branche n'a pas bougé | « fast-for-oueurd » | 0.2 |
| feature branch (la) | A | branche de fonctionnalité, *topic branch* | Branche de courte durée créée pour une seule tâche (une page, une correction), puis fusionnée et supprimée. Ici, *feature* veut dire fonctionnalité (voir aussi « feature » en ML) | « fi-tcheur brannch » | 0.2 |
| fetch (le) | A | récupération ; `git fetch` | Commande Git qui télécharge les nouveaux commits et branches d'un dépôt distant et met à jour les branches de suivi à distance, sans rien fusionner dans tes branches (« faire un fetch ») | « fètch » | 0.2 |
| fichier suivi (le) | B | *tracked file* | Fichier que Git connaît : présent dans le dernier commit ou ajouté depuis avec `git add` ; `.gitignore` n'a plus d'effet sur lui | — | 0.2 |
| `FileExistsError` (la) | A | erreur de fichier déjà existant | Exception (sous-classe d'`OSError`) levée lorsqu'on tente de créer un fichier ou un dossier qui existe déjà (notamment avec le mode `"x"` de `open()`) | « faïl-ég-zists-è-reur » | 0.1 |
| `FileNotFoundError` (la) | A | erreur de fichier introuvable | Exception (sous-classe d'`OSError`) levée quand un fichier ou dossier demandé n'existe pas | « faïl-not-faound-è-reur » | 0.1 |
| filtre (le) | B | *filter* | Clause `if` placée après un `for` dans une compréhension pour ne garder que les éléments qui vérifient une condition | — | 0.1 |
| `finally` | A | — | Mot-clé Python qui introduit une clause de nettoyage toujours exécutée à la sortie d'un bloc `try`, qu'une exception ou un `return` survienne ou non | « faï-na-li » | 0.1 |
| flag (le) | A | drapeau, variable témoin | Variable booléenne (`True` ou `False`) utilisée pour retenir si un événement s'est produit pendant une boucle | « flag » | 0.1 |
| `flat layout` (le) | A | organisation à plat | Organisation de projet Python où les packages importables et les fichiers de configuration sont placés directement à la racine du dépôt | « flat lè-aout » | 0.1 |
| float | A | — | Type des nombres à virgule flottante (décimaux) en Python, écrits avec un point et stockés en binaire | « flôt » | 0.1 |
| flux (le) | B | *stream* | Suite de données traitées élément par élément au fil de l'eau, sans tout charger en mémoire | — | 0.1 |
| f-string (la) | A | *formatted string literal* | Chaîne préfixée par `f` ou `F` qui insère directement des expressions Python entre accolades `{...}` | « èf-string » | 0.1 |
| éditeur de code (l', m.) | B | *code editor* | Programme fait pour écrire du code : couleurs, parenthèses, indentation (VS Code) | — | 0.0 |
| event (l', m.) | A | événement, déclencheur | Dans GitHub Actions, activité du dépôt (un push, une pull request) qui lance un workflow, écrite sous `on:` | « i-vènt » | 0.2 |
| faille de sécurité (la) | B | *vulnerability* | Défaut d'un logiciel qu'une personne malveillante peut exploiter | « veul-neu-ra-bi-li-ti » | 0.2 |
| fixture (la) | A | — | Fonction décorée par `@pytest.fixture` qui prépare ce dont un test a besoin, et que le test demande par le nom d'un paramètre | « fix-tcheur » | 0.3 |
| fonction (la) | B | *function* | Bloc de code nommé qu'on peut appeler plusieurs fois | — | 0.1 |
| fonction anonyme (la) | B | *anonymous function* | Petite fonction sans nom définie en une seule expression avec `lambda`, souvent passée en argument | — | 0.1 |
| fonction d'ordre supérieur (la) | B | *higher-order function* | Fonction qui reçoit une autre fonction en paramètre ou renvoie une fonction en résultat | — | 0.1 |
| fonction génératrice (la) | B | *generator function* | Fonction contenant `yield` qui renvoie un objet générateur sans exécuter son corps immédiatement | — | 0.1 |
| fonction intégrée (la) | B | *built-in function* | Fonction fournie directement par Python et disponible partout sans rien importer (`len()`, `min()`, `max()`, `sum()`) | — | 0.1 |
| fonction pure (la) | B | *pure function* | Fonction dont le résultat dépend uniquement de ses arguments et qui ne produit aucun effet de bord (elle ne modifie rien à l'extérieur et n'affiche rien) | — | 0.1 |
| `formatter` (le) | A | formateur de code | Outil qui réécrit automatiquement la mise en page du code source (indentation, espaces, guillemets, retours à la ligne) sans modifier son comportement (`ruff format`) | « for-ma-teur » | 0.1 |
| `FrozenInstanceError` (la) | A | erreur d'instance figée | Exception (sous-classe d'`AttributeError`) levée lorsqu'on tente de modifier ou supprimer un champ d'une dataclass définie avec `frozen=True` | « fro-zeune inn-steunss è-reur » | 0.1 |
| générateur (le) | B | *generator* | Itérateur produit par une fonction génératrice (`yield`) ou une expression génératrice, qui calcule chaque valeur à la demande et garde son état entre deux appels à `next()` | — | 0.1 |
| gestionnaire d'exception (le) | B | *exception handler* | Clause `except` et son bloc de code chargés de réagir à un type d'exception précis | — | 0.1 |
| gestionnaire de mots de passe (le) | B | *password manager* | Coffre-fort numérique qui crée et retient des mots de passe uniques et aléatoires | — | 0.0 |
| fork (le) | A | — | Copie d'un dépôt dans ton propre compte GitHub, reliée au dépôt d'origine, où tu peux pousser sans demander la permission du dépôt d'origine | « fork » | 0.2 |
| `frame` (la) | A | cadre d'appel | Bloc d'un traceback correspondant à un appel de fonction (ou au module), indiquant le fichier, le numéro de ligne, le nom de la fonction et la ligne exécutée | « frèïm » | 0.1 |
| git pull | A | — | Commande Git qui télécharge les nouveautés d'un dépôt distant et les intègre dans ton dossier local | « guit poul » | 0.0 |
| framework (le) | A | cadriciel (rare) | Ensemble d'outils qui impose une structure pour construire une application | « frème-weurk » | 4.2 |
| garde (la) | B | *guard* | Condition `if` placée après un motif dans un `case` pour affiner la correspondance | — | 0.1 |
| gestion de version (la) | B | *version control*, VCS | Enregistrement de l'évolution des fichiers pour revenir à une version antérieure (Git) | — | 0.0 |
| gestion sémantique de version (la) | B | *semantic versioning*, SemVer | Convention de numéros `MAJEUR.MINEUR.CORRECTIF` qui annonce le risque d'une mise à jour | « sèm-vèr » | 0.2 |
| Git | A | — | Outil libre de gestion de version : il garde l'historique du code et sert à récupérer la formation | « guit » | 0.0 |
| GitHub Discussions | A | — | Forum collaboratif intégré à un dépôt GitHub pour poser des questions et partager des solutions | « guit-heub dis-keu-cheunz » | 0.0 |
| `getter` (le) | A | accesseur, fonction de lecture | Méthode décorée par `@property` appelée automatiquement lors de la lecture d'un attribut | « gué-teur » | 0.1 |
| GitHub Actions | A | — | Service de GitHub qui exécute des workflows quand un event se produit dans un dépôt | « guit-heub ak-cheunz » | 0.2 |
| GitHub Pages | A | Pages | Service de GitHub qui publie en site statique les fichiers d'un dépôt, à l'adresse `https://<compte>.github.io/<depot>/` | « guit-heub pè-djiz » | 0.2 |
| `glob` | A | *glob pattern*, motif glob | Langage de motifs utilisant des jokers (comme `*`) pour filtrer des noms de fichiers ou de dossiers | « glob » | 0.1 |
| globbing (le) | A | *filename expansion*, expansion des noms de fichiers | Remplacement automatique d'un motif avec jokers (`*.md`) par les noms de fichiers correspondants par le shell | « glo-bing » | 0.2 |
| goulot d'étranglement (le) | B | *bottleneck* | Partie d'un programme qui prend l'essentiel du temps : accélérer le reste ne change presque rien | « botol-nèk » | 0.3 |
| `grep` | A | — | Commande du terminal qui filtre les lignes d'un fichier ou d'un flux selon un motif | « grèp » | 0.2 |
| groupe de capture (le) | B | *capturing group* | Sous-partie d'un motif entourée de parenthèses `(...)` dont le texte correspondant est récupérable avec `.group()` | — | 0.1 |
| hachable | B | *hashable* | Se dit d'un objet dont l'empreinte numérique calculée par `hash()` ne change pas pendant sa vie, ce qui l'autorise comme clé de dictionnaire ou élément d'ensemble (`str`, `int`, `tuple` d'immuables) | — | 0.1 |
| hash (le) | A | empreinte SHA-1 | Identifiant unique de 40 caractères hexadécimaux calculé par Git pour chaque commit (affiché en version courte sur 7 caractères, 8 dans `git blame` jusqu'à Git 2.55) | « hach » | 0.2 |
| hashable | A | hachable | Se dit d'un objet dont Python peut calculer une empreinte numérique fixe pendant l'exécution via `hash()` (`str`, `int`, `tuple` d'immuables) | « ha-cha-beul » | 0.1 |
| HEAD (le) | A | sommet de la branche | Pointeur spécial de Git qui désigne la branche courante ou le commit actif | « hèd » | 0.2 |
| héritage (l', m.) | B | *inheritance* | Mécanisme qui permet à une classe (sous-classe) de réutiliser et d'étendre les attributs et méthodes d'une classe parente | — | 0.1 |
| historique (l', m.) | B | *history* | Liste des commandes déjà lancées dans le terminal ; la flèche Haut les rappelle | — | 0.0 |
| identifiant de test (le) | B | *test ID* | Texte entre crochets, à la fin du node id, qui distingue chaque cas d'un test paramétré (`test_fee[500-50]`) | — | 0.3 |
| identité (l', f.) | B | *identity* | Fait pour deux variables de désigner exactement le même objet en mémoire, testé avec `is` et `is not` | — | 0.1 |
| IEEE 754 | A | — | Norme internationale qui fixe la représentation binaire des nombres à virgule flottante | « i trois e sept cent cinquante-quatre » | 0.1 |
| import (l', m.) | A | — | Instruction Python (`import`, `from ... import ...`) qui charge un module ou certains de ses outils dans l'espace de nommage courant | « im-port » | 0.1 |
| import absolu (l', m.) | B | *absolute import* | Import qui indique le chemin complet depuis le nom du package racine (`from coop_app.storage import csv_store`) | — | 0.1 |
| import circulaire (l', m.) | B | *circular import* | Situation où deux modules s'importent mutuellement au chargement, provoquant une `ImportError` si l'un réclame un nom pas encore défini dans l'autre | — | 0.1 |
| import relatif (l', m.) | B | *relative import* | Import interne à un package utilisant des points (`.` pour le package courant, `..` pour le parent) avec la syntaxe `from ... import ...` | — | 0.1 |
| immuable | B | *immutable* | Qui ne peut pas être modifié après sa création (comme les chaînes `str` en Python) | — | 0.1 |
| indentation (l', f.) | B | *indentation* | Décalage d'une ligne vers la droite par des espaces (4 par niveau selon PEP 8) pour délimiter un bloc de code | — | 0.1 |
| IndentationError (l', f.) | A | erreur d'indentation | Exception (sous-classe de `SyntaxError`) levée avant l'exécution quand l'indentation d'un script est invalide | — | 0.1 |
| IndexError (la) | A | erreur d'indice | Exception levée par Python quand on demande un indice hors des limites d'une chaîne ou d'une liste | « in-dèks-è-reur » | 0.1 |
| indice (l', m.) | B | *index* | Position numérique d'un élément dans une chaîne ou une liste, en commençant à `0` | — | 0.1 |
| instance (l', f.) | B | *instance* | Objet concret fabriqué à partir d'une classe (`milk = Product()`) | — | 0.1 |
| instanciation (l', f.) | B | *instantiation* | Action de créer une nouvelle instance en appelant une classe avec des parenthèses (`Product()`) | — | 0.1 |
| instantané (l', m.) | B | *snapshot* | Photographie complète de l'état de tous les fichiers d'un projet enregistrée par Git à chaque commit | « snap-chot » | 0.2 |
| instruction (l', f.) | B | *statement* | Ordre complet exécuté par Python qui réalise une action (`for`, `if`, `break`, affectation), à la différence d'une expression qui s'évalue en une valeur | — | 0.1 |
| instruction conditionnelle (l', f.) | B | *conditional statement* | Instruction (`if`, `elif`, `else`) qui exécute un bloc de code seulement si une condition est vraie | — | 0.1 |
| int | A | — | Type des nombres entiers en Python, sans virgule et à précision illimitée | « int » | 0.1 |
| interpréteur (l', m.) | B | *interpreter* | Programme qui lit ton code Python, vérifie son écriture, puis exécute ses ordres un par un | — | 0.0 |
| intersection (l', f.) | B | *intersection* | Opération sur deux ensembles (`&` ou `.intersection()`) qui garde uniquement les éléments communs aux deux | — | 0.1 |
| `InvalidOperation` (l', f.) | A | opération invalide | Exception (sous-classe de `DecimalException`) levée par `decimal` lors d'une conversion de chaîne malformée ou d'une opération mathématique impossible (`0/0`) | « inn-va-lid o-pé-ré-cheune » | 0.1 |
| `isinstance` | A | — | Fonction intégrée qui renvoie `True` si un objet est une instance d'une classe donnée ou d'une de ses sous-classes | « iz-inn-steunss » | 0.1 |
| `issubclass` | A | — | Fonction intégrée qui renvoie `True` si une classe est une sous-classe directe ou indirecte d'une autre classe (ou d'elle-même) | « iz-seub-klass » | 0.1 |
| issue (la) | A | ticket | Tâche, bug ou idée enregistré dans GitHub | « i-chou » | 0.2 |
| `iter` | A | — | Fonction intégrée qui renvoie un itérateur à partir d'un itérable (en appelant `__iter__()`) | « i-teur » | 0.1 |
| itérable (l', m.) | B | *iterable* | Objet capable de fournir ses éléments un par un dans une boucle `for` (chaîne, liste, tuple, `range`) | — | 0.1 |
| itérateur (l', m.) | B | *iterator* | Objet qui produit les éléments d'un flux un par un à la demande et s'épuise après un seul parcours | — | 0.1 |
| itération (l', f.) | B | *iteration* | Un tour complet d'exécution du bloc d'une boucle, pour un élément donné | — | 0.1 |
| job (le) | A | — | Dans GitHub Actions, groupe de steps exécutés sur le même runner. À ne pas confondre avec les tâches du shell affichées par `jobs` | « djob » | 0.2 |
| joker (le) | B | *wildcard* | Caractère spécial (`*`, `?`, `[...]`) utilisé dans le shell pour représenter un ou plusieurs caractères dans un nom de fichier | — | 0.2 |
| `JSON` | A | *JavaScript Object Notation* | Format texte structuré qui représente des données sous forme d'objets `{...}` et de tableaux `[...]` | « dji-zone » | 0.2 |
| key (la), clé de tri | A | *key function*, clé de tri | Fonction passée en argument à `sorted()` (ou `.sort()`) pour calculer la valeur sur laquelle comparer chaque élément (`key=len`, `key=str.lower`) | « ki » | 0.1 |
| KeyboardInterrupt (la) | A | interruption clavier | Exception levée par Python quand l'utilisateur interrompt l'exécution au clavier (en général `Ctrl+C`) | « ki-bord in-teu-reupt » | 0.1 |
| KeyError (la) | A | erreur de clé | Exception levée par Python quand on tente d'accéder à une clé absente dans un dictionnaire (`d[cle]`) | « ki-è-reur » | 0.1 |
| lambda | A | expression lambda (*lambda expression*) | Mot-clé Python qui crée une fonction anonyme limitée à une seule expression sans `return` (`lambda x: x * 2`) | « lam-da » | 0.1 |
| `LBYL` | A | *Look Before You Leap* | Style de programmation qui teste explicitement les préconditions avec des `if` avant d'exécuter une opération, à l'opposé d'EAFP | « èl-bi-waï-èl » | 0.1 |
| linter (le), lint (le) | A | — | Outil qui vérifie le style et repère des erreurs dans le code sans le lancer | — | 0.3 |
| lisibilité (la) | B | *readability* | Facilité avec laquelle un humain comprend un code en le lisant ; priorité n° 1 de PEP 8 et PEP 20 | — | 0.1 |
| list | A | — | Type Python des listes : collection ordonnée et modifiable de valeurs entre crochets (`[1, 2, 3]`) | « list » | 0.1 |
| liste (la) | B | *list* | Suite ordonnée de valeurs, en Python `[1, 2, 3]` | — | 0.1 |
| `locale` (la) | A | réglage régional | Paramètre système qui fixe la langue, l'encodage et les règles de tri des caractères | « lo-kal » | 0.2 |
| logger (le) | A | enregistreur | Objet qui reçoit les messages de log d'un module et porte son nom | « lo-gueur » | 0.3 |
| logging (le) | A | journalisation | Module de la bibliothèque standard de Python qui écrit des messages datés et classés par niveau, à l'écran ou dans un fichier | « lo-guigne » | 0.3 |
| logique métier (la) | B | *business logic* | Ensemble des règles, calculs et validations propres au problème traité, indépendants de l'affichage ou du stockage | — | 0.1 |
| `LookupError` (la) | A | erreur de recherche | Exception de base dont héritent `KeyError` et `IndexError` quand une clé ou un indice est introuvable | « louk-eup-è-reur » | 0.1 |
| marqueur (de test) (le) | B | *marker*, *mark* | Étiquette `@pytest.mark.nom` posée au-dessus d'un test, qui dit à pytest comment le traiter ou sert à le choisir avec `-m`. À ne pas confondre avec un marqueur de conflit de Git | — | 0.3 |
| marqueur de conflit (le), marqueurs de conflit (les) | B | *conflict marker* | Ligne spéciale (`<<<<<<<`, `=======`, `>>>>>>>`) que Git écrit dans un fichier en conflit pour encadrer les deux versions | — | 0.2 |
| masquage (le) | B | *shadowing* | Fait qu'un fichier, un dossier ou une variable locale portant le même nom qu'un module ou d'une fonction intégrée empêche Python d'y accéder | — | 0.1 |
| médiane (la) | B | *median* | Valeur centrale d'une série triée (ou moyenne des deux valeurs centrales si l'effectif est pair), moins sensible aux valeurs extrêmes que la moyenne | — | 0.1 |
| merge (le) | A | fusion | Intégration des modifications d'une branche dans une autre | « meurdj » | 0.2 |
| merge commit (le) | A | commit de fusion | Commit créé par `git merge` quand les branches ont divergé (ou avec `--no-ff`) ; il a au moins deux parents (deux quand on fusionne une seule branche) | « meurdj ko-mit » | 0.2 |
| merge conflict (le) | A | conflit de fusion, conflit | Arrêt d'une fusion quand les deux branches ont modifié les mêmes lignes, ou des lignes qui se touchent : Git écrit les deux versions dans le fichier et attend que tu choisisses le contenu final | « meurdj kon-flikt » | 0.2 |
| message de commit (le) | B | *commit message* | Texte joint à un commit : un titre court, une ligne vide, puis un corps qui explique le pourquoi | — | 0.2 |
| métacaractère (le) | B | *metacharacter* | Caractère spécial d'une regex (`.`, `^`, `$`, `+`, `*`, `?`, `\`) qui a un sens particulier au lieu de se représenter lui-même | — | 0.1 |
| métadonnées (les, f.) | B | *metadata* | Informations annexes attachées à un fichier (dates de modification, permissions) en plus de son contenu | — | 0.1 |
| méthode (la) | B | *method* | Fonction attachée à un type d'objet, appelée avec un point (`texte.strip()`, `texte.upper()`) | — | 0.1 |
| méthode abstraite (la) | B | *abstract method* | Méthode décorée par `@abstractmethod` dans une classe abstraite, que toute sous-classe concrète doit obligatoirement redéfinir | — | 0.1 |
| méthode de classe (la) | B | *class method* | Méthode décorée par `@classmethod` qui reçoit la classe (`cls`) comme premier argument implicite, qu'elle soit appelée sur la classe ou sur une instance | — | 0.1 |
| méthode spéciale (la) | B | *special method*, *dunder method* | Méthode au nom entouré de deux tirets bas (`__str__`, `__eq__`, `__len__`) appelée automatiquement par Python via une syntaxe ou une fonction intégrée (`print()`, `==`, `len()`) | — | 0.1 |
| méthode statique (la) | B | *static method* | Méthode décorée par `@staticmethod` qui ne reçoit aucun argument implicite (`self` ni `cls`) et sert de fonction utilitaire rattachée à une classe | — | 0.1 |
| microseconde (la) | B | *microsecond* | Un millionième de seconde ; s'écrit `usec` dans la sortie de timeit | — | 0.3 |
| mock (le) | A | double de test, *test double* | Remplaçant d'un vrai morceau du programme, utilisé seulement pendant un test, qui donne une réponse choisie. Au sens strict, un mock vérifie aussi les appels reçus | « mok » | 0.3 |
| mode d'ouverture (le) | B | *file mode* | Chaîne passée en second argument à `open()` pour indiquer l'opération autorisée (`"r"` lecture, `"w"` écriture avec effacement, `"a"` ajout en fin de fichier, `"x"` création exclusive) | — | 0.1 |
| mode interactif (le) | B | *interactive mode* | Mode dans lequel l'interpréteur Python lit et exécute tes instructions ligne par ligne après l'invite `>>>` | — | 0.1 |
| modularité (la) | B | *modularity* | Découpage d'un programme en petites fonctions indépendantes qui ont chacune un rôle précis | — | 0.1 |
| modifiable | B | *mutable* | Qui peut être modifié sur place après sa création, comme une liste en Python (contraire d'immuable) | — | 0.1 |
| `ModuleNotFoundError` (la) | A | erreur de module introuvable | Exception (sous-classe d'`ImportError`) levée quand Python ne trouve pas le module ou package demandé | « mo-dioul-not-faound-è-reur » | 0.1 |
| modulo (le) | B | *modulo*, *remainder* | Reste de la division entière, calculé avec `%` (par exemple `7 % 2` donne `1`) | — | 0.1 |
| `monkeypatch` | A | — | Fixture fournie par pytest qui remplace une fonction, un attribut ou une variable d'environnement pendant un test, puis annule le changement | « monn-ki-patch » | 0.3 |
| mot-clé de fermeture (le) | B | *closing keyword* | Mot que GitHub lit devant un numéro d'issue (`close`, `fix`, `resolve` et leurs formes, comme `Fixes #12`) dans la description d'une pull request ou un message de commit, pour fermer l'issue quand le code arrive dans la branche par défaut ; rien à voir avec les mots-clés de Python | — | 0.2 |
| motif (le) | B | *pattern* (« pa-teurne ») | Texte que l'on cherche avec `grep`, `git grep` ou une regex : un mot simple (`karité`) ou une forme plus générale (`r"\d{4}"`, quatre chiffres) | — | 0.1 |
| multiset (le) | A | multi-ensemble (*bag*) | Collection proche d'un ensemble où un même élément peut apparaître plusieurs fois avec un effectif positif | « meul-ti-sèt » | 0.1 |
| mutable | B | *mutable*, modifiable | Qui peut être modifié sur place après sa création (comme une liste en Python), à l'inverse d'un objet immuable | « miou-ta-beul » | 0.1 |
| mutable default (le) | A | valeur par défaut modifiable | Objet modifiable (`[]`, `{}`, `set()`, instance de classe) placé comme valeur par défaut dans un `def`, évalué une seule fois et partagé entre les appels qui omettent cet argument | « miou-ta-beul di-folt » | 0.1 |
| naïf | B | *naive* | Se dit d'un objet `date`, `time` ou `datetime` sans information de fuseau horaire (`tzinfo` vaut `None` ou `utcoffset()` renvoie `None`) | — | 0.1 |
| `Namespace` | A | — | Objet simple renvoyé par `parse_args()` qui stocke chaque argument de ligne de commande comme un attribut (`args.filename`) | « nèïm-spèïss » | 0.1 |
| `namespace package` (le) | A | package d'espace de nommage | Package Python sans fichier `__init__.py` (PEP 420) dont les sous-dossiers peuvent être répartis sur plusieurs emplacements | « nèïm-spèïss pa-kidj » | 0.1 |
| `name mangling` (le) | A | altération de nom | Mécanisme Python qui réécrit dans une classe tout identifiant commençant par au moins deux tirets bas (`__nom`, sans deux tirets bas à la fin) en `_NomClasse__nom` pour éviter les collisions avec des sous-classes | « nèïm man-gling » | 0.1 |
| NameError (la) | A | erreur de nom | Erreur que Python lève quand il ne connaît pas un nom, par exemple un texte sans guillemets | « neïm-è-reur » | 0.1 |
| namedtuple (le) | A | n-uplet nommé | Fonction de `collections` qui crée un type de tuple immuable dont chaque position est accessible par un nom d'attribut (`sale.price`) en plus de son indice | « nèïmd-tiou-peul » | 0.1 |
| niveau de log (le) | B | *log level* | Importance d'un message de log : `DEBUG`, `INFO`, `WARNING`, `ERROR` ou `CRITICAL` | — | 0.3 |
| None | A | — | Constante intégrée et mot-clé de Python représentant l'absence de valeur | « nonne » | 0.1 |
| NoneType | A | — | Type unique dont `None` est la seule instance | « nonne-taïp » | 0.1 |
| `null` | A | valeur nulle | Valeur JSON qui représente l'absence de donnée, renvoyée par `jq` quand une clé est absente | « neul » | 0.2 |
| `noqa` | A | — | Commentaire (`# noqa: CODE`) placé sur une ligne pour demander au linter d'ignorer une règle précise à cet endroit | « no-kiou-é » | 0.1 |
| `NotImplemented` | A | — | Singleton renvoyé par une méthode spéciale binaire (comme `__eq__`) pour indiquer qu'elle ne sait pas traiter le type de l'autre opérande | « not im-pleu-mèn-tid » | 0.1 |
| module (le) | B | *module* | Partie de Python qu'on appelle par son nom (`venv`, `ensurepip`), ou fichier `.py` qu'on importe | — | 0.0 |
| mot-clé (le) | B | *keyword* | Mot réservé du langage Python (`if`, `for`, `class`, `True`, `None`…) qu'on ne peut pas utiliser comme nom de variable | — | 0.1 |
| mot-clé contextuel (le) | B | *soft keyword* | Mot réservé uniquement dans un contexte précis (`match`, `case`, `_`), utilisable ailleurs comme nom | — | 0.1 |
| `next` | A | — | Fonction intégrée qui demande l'élément suivant à un itérateur (en appelant `__next__()`) et renvoie une valeur par défaut optionnelle au lieu de lever `StopIteration` | « nèkst » | 0.1 |
| node id (le) | A | identifiant de nœud | Adresse d'un test pour pytest : le fichier, `::`, puis la fonction (`test_fees.py::test_minimum`) | « nôd aï-di » | 0.3 |
| objet (l', m.) | B | *object* | Donnée manipulée par Python, dotée d'une identité, d'un type et d'une valeur | — | 0.1 |
| objet fichier (l', m.) | B | *file object* | Objet renvoyé par `open()` qui sert d'intermédiaire vers le fichier sur disque et maintient la position du curseur de lecture | — | 0.1 |
| octet (l', m.) | B | *byte* | Unité qui sert à compter la mémoire et la taille des fichiers ; un Ko vaut 1 000 octets, un Mo 1 000 000 d'octets | « baït » | 0.3 |
| opérande (l', m.) | B | *operand* | Valeur sur laquelle agit un opérateur (`10` et `3` dans `10 + 3`) | — | 0.1 |
| opérateur (l', m.) | B | *operator* | Symbole qui réalise une opération sur une ou plusieurs valeurs (`+`, `-`, `*`, `/`, `//`, `%`, `**`) | — | 0.1 |
| optimiser | B | *to optimize*, optimisation (*optimization*) | Rendre un code plus rapide, ou moins gourmand en mémoire, sans changer son résultat | — | 0.3 |
| option (l', f.) | B | *option* | Argument facultatif de ligne de commande préfixé par `-` (forme courte) ou `--` (forme longue) | — | 0.1 |
| ordre lexicographique (l', m.) | B | *lexicographical order* | Méthode de comparaison des séquences élément par élément de gauche à droite, qui s'arrête dès la première différence (ou classe la plus courte en premier) | — | 0.1 |
| Optional | A | `X \| None` | Ancienne annotation du module `typing` (`Optional[int]`) indiquant qu'une valeur peut être de type `X` ou valoir `None`, remplacée depuis Python 3.10 par `X \| None` | « op-cheu-neul » | 0.1 |
| `OSError` (la) | A | erreur système | Exception levée par Python lorsqu'une opération système ou d'entrée/sortie échoue (fichier introuvable, permission refusée, disque plein) | « o-ès-è-reur » | 0.1 |
| package (le) | A | paquet | Code réutilisable qu'on installe, par exemple avec `pip` | « pa-kidj » | 0.1 |
| package régulier (le) | B | *regular package* | Package Python classique implémenté par un dossier contenant un fichier `__init__.py` | — | 0.1 |
| paire clé-valeur (la) | B | *key-value pair* | Association d'une clé unique et de sa valeur correspondante dans un dictionnaire (`"bissap": 500`) | — | 0.1 |
| paramètre (de fonction) (le) | B | *parameter* | Nom écrit entre les parenthèses d'une définition `def` pour recevoir un argument lors de l'appel (à distinguer du *paramètre* d'un modèle ML, module `1.4`) | — | 0.1 |
| paramètre seulement nommé (le) | B | *keyword-only parameter* | Paramètre placé après `*` (ou `*args`) dans une définition `def`, qui doit obligatoirement être passé par nom (`nom=valeur`) à l'appel | — | 0.1 |
| paramètre seulement positionnel (le) | B | *positional-only parameter* | Paramètre placé avant `/` dans une définition `def`, qui ne peut être passé que par position et jamais par nom à l'appel | — | 0.1 |
| `parametrize` | A | paramétrer un test | Décorateur de pytest (`@pytest.mark.parametrize`) qui lance une même fonction de test une fois par ligne d'un tableau de valeurs, avec un résultat par ligne | « pa-ra-mé-traïz » | 0.3 |
| pas (le) | B | *step* | Écart entier ajouté à chaque étape d'un `range` pour passer d'un nombre au suivant (`1` par défaut) | — | 0.1 |
| pas à pas (le) | B | *step*, *stepping* | Façon d'avancer dans un programme en pause, une ligne à la fois | « stèp » | 0.3 |
| pass (le) | A | — | Mot-clé Python qui forme une opération nulle : il satisfait la syntaxe d'un bloc sans rien exécuter | « pass » | 0.1 |
| passphrase (la) | A | phrase secrète | Mot de passe, parfois fait de plusieurs mots, qui sert à chiffrer la clé privée SSH sur le disque ; perdue, elle ne se récupère pas | « pass-fréïz » | 0.2 |
| path-like | A | objet chemin | Objet accepté comme chemin par `os` et `shutil` (chaîne `str`, `bytes` ou `pathlib.Path`) | « pass-laïk » | 0.1 |
| pathspec (le) | A | motif de chemin | Motif qui limite les chemins traités par une commande Git (`git add`, `git grep`, `git diff`), souvent placé après `--` : un dossier (`pages/`) ou un motif avec jokers (`'*.md'`), dont le `*` traverse les dossiers | « pass-spèk » | 0.2 |
| `pattern space` (le) | A | espace de motif | Mémoire temporaire où `sed` place la ligne en cours de lecture pour y appliquer ses commandes | « pa-teurne spèss » | 0.2 |
| pattern matching (le) | A | filtrage par motif | Mécanisme qui compare une valeur à une suite de motifs (`match` / `case`) et peut en extraire des parties | « pa-teurne ma-tching » | 0.1 |
| pdb | A | *Python debugger* | Débogueur livré avec Python, qui se commande au clavier dans le terminal | « pi-di-bi » | 0.3 |
| PEP 8 | A | — | Guide de style officiel du code Python (espaces, noms, commentaires, lisibilité) | « pèp huit » | 0.1 |
| `PermissionError` (la) | A | erreur de permission | Exception (sous-classe d'`OSError`) levée lorsqu'une opération échoue faute de droits d'accès suffisants (par exemple sur un fichier ou dossier) | « peur-mi-cheune-è-reur » | 0.1 |
| personal access token (le) | A | PAT | Long code créé par GitHub, à coller à la place du mot de passe quand Git le demande en HTTPS ; à ne pas confondre avec le token d'un LLM | « peur-so-nal ak-sès to-keun » | 0.2 |
| pic de mémoire (le) | B | *peak* | Plus grande quantité de mémoire occupée par un programme pendant une mesure ; la RAM doit pouvoir la contenir | « pik » | 0.3 |
| pickaxe (la) | A | la pioche, l'option `-S` | Surnom de l'option `-S` de `git log`, qui trouve les commits qui ajoutent ou retirent un texte donné ; la doc de Git emploie aussi le mot pour `-G` | « pik-aks » | 0.2 |
| pile d'appels (la) | B | *call stack* | Suite ordonnée des appels de fonctions en cours d'exécution, affichée dans un traceback de l'appel le plus ancien (en haut) au plus récent (en bas) | — | 0.1 |
| `pinning` (le) | A | épinglage de version | Pratique consistant à fixer la version exacte d'un package avec `==` dans `requirements.txt` pour garantir des installations reproductibles | « pi-ning » | 0.1 |
| plage (la) | B | *range* | Intervalle continu de numéros de champs, de caractères (`1-3` dans `cut`) ou de lignes (`1,5` dans `sed`) | — | 0.2 |
| pip | A | — | Gestionnaire de packages de Python : il télécharge les bibliothèques ; venv l'installe dans chaque environnement virtuel | « pip » | 0.0 |
| pipe (le) | A | tube | Opérateur `\|` qui branche la sortie standard (`stdout`) d'une commande sur l'entrée standard (`stdin`) de la suivante | « païp » | 0.2 |
| placeholder (le) | A | espace réservé | Élément provisoire (`pass`) placé dans un bloc en attendant d'y écrire le vrai code | « plèïss-hôl-deur » | 0.1 |
| point d'arrêt (le) | B | *breakpoint* | Marque posée sur une ligne : le débogueur met le programme en pause juste avant de l'exécuter | « brèk-poïnt » | 0.3 |
| point d'arrêt conditionnel (le) | B | *conditional breakpoint* | Point d'arrêt qui ne met en pause que si une condition est vraie | — | 0.3 |
| point d'entrée (le) | B | *entry point* | Module ou fonction par lequel démarre l'exécution d'un programme | — | 0.1 |
| polymorphisme (le) | B | *polymorphism* | Capacité d'appeler une même méthode sur des objets de classes différentes, chacun exécutant le comportement propre à sa classe | — | 0.1 |
| portée (la) | B | *scope* | Zone textuelle d'un programme Python où un espace de nommage est directement accessible sans préfixe | — | 0.1 |
| post-mortem (le) | A | débogage post-mortem | Examen d'un programme juste après son plantage, à l'endroit de l'erreur, avec les valeurs du moment | « post-mor-tèm » | 0.3 |
| `pre-commit` (le) | A | hook pre-commit | Outil qui exécute automatiquement des vérifications (linter, formatter) avant chaque commit Git, configuré dans `.pre-commit-config.yaml` | « pri-ko-mit » | 0.1 |
| prédicat (le) | B | *predicate* | Fonction d'un seul argument qui renvoie un booléen (`True` ou `False`) pour tester une condition, par exemple avec `filter()` | — | 0.1 |
| préfixe (le) | B | *prefix* | Morceau de texte placé tout au début d'une chaîne de caractères | — | 0.1 |
| premier mauvais commit (le) | B | *first bad commit* | Commit qui introduit le comportement cherché : il l'a, et le commit juste avant lui ne l'a pas ; c'est celui que `git bisect` désigne à la fin (il peut y en avoir plusieurs dans un historique) | — | 0.2 |
| préparation (d'une mesure) (la) | B | *setup* | Code lancé avant une mesure pour créer ce dont elle a besoin, sans être chronométré | — | 0.3 |
| `pretty-print` (le) | A | affichage mis en forme | Présentation d'un texte structuré avec des retours à la ligne et une indentation pour le rendre lisible | « pri-ti-printe » | 0.2 |
| priorité des opérateurs (la) | B | *operator precedence* | Ordre dans lequel Python calcule les opérations d'une même expression (`()`, `**`, `* / // %`, `+ -`) | — | 0.1 |
| produit cartésien (le) | B | *cartesian product* | Ensemble de toutes les combinaisons possibles obtenues en associant chaque élément d'une collection avec chaque élément des autres (`itertools.product()`) | — | 0.1 |
| profileur (le) | B | *profiler* ; verbe : profiler | Outil qui compte les appels de chaque fonction d'un programme et le temps passé dedans, pour trouver ce qui ralentit | « pro-faï-leur » | 0.3 |
| programme (le) | B | *program* | Suite d'ordres écrits dans un langage de programmation, que l'ordinateur exécute | — | 0.1 |
| `property` (la) | A | propriété gérée | Attribut géré par des méthodes de lecture (`@property`), d'écriture (`@nom.setter`) ou de suppression (`@nom.deleter`) via une syntaxe d'attribut simple | « pro-peur-ti » | 0.1 |
| `Protocol` (le) | A | protocole structurel | Classe de base du module `typing` qui décrit une interface structurelle vérifiée par un type checker sans imposer d'héritage | « pro-to-kol » | 0.1 |
| protocole d'itération (le) | B | *iterator protocol* | Contrat Python reposant sur `__iter__` et `__next__` qui permet à un objet d'être parcouru élément par élément par `for`, `iter()` et `next()` | — | 0.1 |
| pseudo-aléatoire | B | *pseudo-random* | Suite de nombres calculée par un algorithme déterministe qui imite le hasard et peut être reproduite avec la même *seed* | — | 0.1 |
| `pyproject.toml` (le) | A | — | Fichier de configuration standardisé à la racine d'un projet Python qui décrit les métadonnées du paquet (`[project]`) et son système de construction (`[build-system]`) | « paï-pro-djekt-point-to-meul » | 0.1 |
| `PyPI` | A | *Python Package Index* | Catalogue officiel en ligne des packages Python, d'où `pip` télécharge les bibliothèques par défaut | « paï-pi-aï » | 0.1 |
| pytest | A | — | Outil qui lance les tests automatiques en Python et vérifie que ton code répond comme attendu | « paï-test » | 0.0 |
| pytest-cov | A | — | Plugin de pytest qui mesure la couverture avec l'outil `coverage`, grâce à l'option `--cov` | « paï-test kov » | 0.3 |
| Python | A | — | Langage de programmation de la formation, et programme (l'interpréteur) qui exécute ce langage | « païe-tone » | 0.0 |
| `PYTHONPATH` | A | — | Variable d'environnement qui ajoute des dossiers à `sys.path` après le dossier de départ | « païe-tone-pass » | 0.1 |
| pull request (la) | A | PR | Demande d'intégrer une branche (`compare`) dans une autre (`base`), avec discussion et relecture avant la fusion | « poul ri-kouest » | 0.2 |
| push (le) | A | — | Envoi de ses commits vers le dépôt en ligne (« faire un push ») | « pouch » | 0.2 |
| push protection (la) | A | — | Protection de GitHub qui bloque un push quand elle y reconnaît un secret ; active par défaut pour les dépôts publics | « pouch pro-tèk-cheune » | 0.2 |
| `pytest.raises` | A | — | Outil de pytest, employé avec `with`, qui fait réussir un test seulement si le bloc lève l'exception annoncée ou une de ses sous-classes | « paï-test rèï-ziz » | 0.3 |
| quantile (le) | B | *quantile* | Valeur seuil qui découpe une série ordonnée en intervalles de même probabilité (comme les quartiles avec `quantiles(data, n=4)`) | — | 0.1 |
| `quantize` | A | — | Méthode d'un objet `Decimal` qui l'arrondit à un exposant fixe défini par un modèle (par exemple `Decimal("0.01")`) selon un mode d'arrondi donné | « kouane-taïz » | 0.1 |
| quantificateur (le) | B | *quantifier* | Symbole placé après un élément d'une regex (`*`, `+`, `?`, `{m,n}`) pour préciser son nombre de répétitions | — | 0.1 |
| racine (la) | B | *root directory*, *project root* | Dossier de plus haut niveau d'un projet ou d'un dépôt, qui contient les fichiers de repère (`pyproject.toml`, `README.md`, `.gitignore`) et les sous-dossiers principaux (`src/`, `tests/`, `docs/`) | — | 0.1 |
| `raise` | A | — | Mot-clé Python qui interrompt l'exécution en cours pour lever une exception (ou relancer l'exception active dans un bloc `except`) | « rèïz » | 0.1 |
| range | A | — | Type de séquence immuable qui génère une suite d'entiers à la demande selon `start`, `stop` et `step` | « réndj » | 0.1 |
| rapport de test (le) | B | *test report* | Texte affiché après un lancement : tests trouvés, réussis, échoués, et détail de chaque échec | — | 0.3 |
| raw string (la) | A | chaîne brute | Chaîne préfixée par `r` ou `R` où l'antislash `\` est traité comme un caractère ordinaire | « rô string » | 0.1 |
| README (le) | A | — | Fichier qui présente un projet : ce qu'il fait, comment l'installer, comment l'utiliser | « rid-mi » | 0.2 |
| rebase (le) | A | rebasage | Opération Git (`git rebase`) qui rejoue les commits d'une branche, un par un, sur un autre point de départ ; les commits rejoués reçoivent de nouveaux hash | « ri-béïss » | 0.2 |
| recherche dichotomique (la) | B | *binary search*, recherche binaire, recherche par dichotomie | Méthode de recherche qui divise par deux, à chaque étape, l'ensemble où l'on cherche | — | 0.2 |
| récursif, récursive | B | *recursive* | Action qui s'applique à un dossier puis descend automatiquement dans tous ses sous-dossiers | — | 0.2 |
| `RecursionError` (la) | A | erreur de récursion | Exception (sous-classe de `RuntimeError`) levée lorsque l'interpréteur dépasse la profondeur maximale d'appels récursifs | « ri-keur-cheune-è-reur » | 0.1 |
| redéfinition (la) | B | *overriding* | Réécriture dans une sous-classe d'une méthode déjà définie dans sa classe parente pour en adapter le comportement | — | 0.1 |
| redirection (la) | B | *redirection* | Opération du shell qui détourne l'entrée ou la sortie d'une commande vers un fichier ou un autre flux (`>`, `>>`, `2>`, `<`) | — | 0.2 |
| refactoring (le) | A | refactoriser, *refactor* | Modification de l'intérieur d'un code pour le rendre plus facile à lire et à changer, sans modifier ce qu'il fait vu de l'extérieur | « ri-fak-to-ring » | 0.3 |
| référence (la) | B | *reference* | Lien entre un nom de variable et un objet en mémoire | — | 0.1 |
| reflog (le) | A | journal des références (Pro Git en français), *reference log* | Journal local où Git note chaque mise à jour de `HEAD` et des branches ; `git reflog` l'affiche et `HEAD@{n}` désigne la n-ième position précédente. Ses entrées expirent | « ref-log » | 0.2 |
| `regex` (la) | A | expression régulière (*regular expression*) | Petit langage de motifs qui décrit la forme d'un texte pour chercher, valider, extraire ou remplacer | « rè-guèks » | 0.1 |
| règle LEGB (la) | B | *LEGB rule* | Ordre suivi par Python pour chercher un nom : Local, Enclosing (englobant), Global (module), puis Built-in (intégré) | « èl-e-djé-bé » | 0.1 |
| régression (la) | B | *regression* | 1. En test : défaut apparu après une modification, quand quelque chose qui marchait avant ne marche plus. 2. En machine learning : prédire un nombre à partir de données (la régression logistique, malgré son nom, sert à classer) | — | 0.3 (sens 1), 0.6 (sens 2) |
| release (la) | A | version publiée | Version stable d'un projet livrée ou rendue publique, souvent marquée par un tag annoté | « ri-liz » | 0.2 |
| remote (le) | A | dépôt distant | Nom court (`origin` en général) associé à l'URL d'un autre dépôt, vers lequel tu pousses (`git push`) et depuis lequel tu tires (`git pull`) ; `git remote -v` les affiche | « ri-mote » | 0.2 |
| REPL (le) | A | *Read-Eval-Print Loop*, mode interactif | Boucle interactive qui lit une instruction, l'évalue, affiche le résultat puis recommence | « ré-peul » | 0.1 |
| reproduire un bug | B | *to reproduce*, « repro » | Trouver des gestes précis qui font apparaître le bug à chaque fois | — | 0.3 |
| `requirements.txt` (le) | A | — | Fichier texte (UTF-8 par défaut) qui liste les packages et contraintes de version à installer avec `pip install -r` | « ri-kouaï-eur-ments-point-té-iks-té » | 0.1 |
| responsabilité unique (la) | B | *single responsibility* | Principe selon lequel chaque classe ou fonction n'a qu'un seul rôle clair et une seule raison de changer | — | 0.1 |
| return (le) | A | — | Mot-clé Python qui évalue une expression, quitte immédiatement la fonction en cours et transmet la valeur obtenue au code appelant | « ri-teurne » | 0.1 |
| revert (le) | A | annulation par commit inverse | Commande Git (`git revert`) qui annule un commit passé en créant un nouveau commit inverse, sans réécrire l'historique | « ri-veurt » | 0.2 |
| rubber duck debugging (le) | A | méthode du canard en plastique | Expliquer son code ligne par ligne, à voix haute, à un objet ou à une personne, pour trouver l'endroit qui ne va pas | « reu-beur dok » | 0.3 |
| ruff | A | — | Linter Python rapide qui repère les erreurs de style et les règles enfreintes (`ruff check`) | « reuf » | 0.0 |
| runner (le) | A | exécuteur | Machine qui exécute les jobs d'un workflow ; GitHub en prête une neuve à chaque job | « reu-neur » | 0.2 |
| RuntimeError (la) | A | erreur d'exécution | Exception levée par Python quand une erreur survient pendant l'exécution d'une opération impossible, par exemple modifier la taille d'un dictionnaire pendant son parcours | « reune-taïm-è-reur » | 0.1 |
| saisie utilisateur (la) | B | *user input* | Donnée tapée au clavier par la personne qui utilise le programme, lue avec `input()` | — | 0.1 |
| saut de ligne (le) | B | *newline* | Caractère invisible qui fait passer à la ligne suivante ; `print` en ajoute un à la fin | « niou-laïne » | 0.1 |
| scope d'une fixture (le) | A | *fixture scope*, durée de vie | Durée pendant laquelle pytest garde la valeur d'une fixture : un test (`"function"`, par défaut), un fichier (`"module"`) ou tout le lancement (`"session"`). À ne pas confondre avec la portée d'une variable | « skôp » | 0.3 |
| script (le) | B | *script* | Programme enregistré dans un fichier (`.py` pour Python), qu'on lance d'un coup | « skript » | 0.1 |
| secret (le) | A | *secret* | Donnée sensible (mot de passe, clé d'API, jeton, `.env`) à ne jamais enregistrer dans un dépôt Git | — | 0.2 |
| `seed` (la) | A | graine | Valeur qui initialise un générateur pseudo-aléatoire pour fixer le point de départ d'une suite et la rendre reproductible | « sid » | 0.1 |
| `self` | A | — | Premier paramètre d'une méthode d'instance par convention, qui reçoit automatiquement l'objet concerné | « sèlf » | 0.1 |
| séparateur (le) | B | *delimiter*, *separator* | Caractère ou texte utilisé pour découper ou joindre des morceaux (`split(",")`, `";".join(...)`) | — | 0.1 |
| séparateur de champs (le) | B | *field separator* | Caractère ou motif utilisé par `awk` pour découper chaque ligne en colonnes (réglé avec `-F`) | — | 0.2 |
| séquence (la) | B | *sequence* | Suite ordonnée de valeurs accessibles par position entière (`str`, `range`, `list`, `tuple`) | — | 0.1 |
| séquence d'échappement (la) | B | *escape sequence* | Suite commençant par `\` qui représente un caractère spécial (`\n`, `\t`, `\\`, `\'`) | — | 0.1 |
| `setter` (le) | A | mutateur, fonction d'écriture | Méthode décorée par `@nom.setter` appelée automatiquement lors de l'affectation d'un attribut pour valider ou transformer la valeur | « sé-teur » | 0.1 |
| signature (la) | B | *signature* | Liste officielle du nom d'une fonction, de ses paramètres et de leurs valeurs par défaut | — | 0.1 |
| singleton (le) | A | — | Objet dont il n'existe qu'une seule instance en mémoire dans tout le programme (`None`) | « sin-gle-tonne » | 0.1 |
| site statique (le) | B | *static site* | Site fait de fichiers prêts d'avance (HTML, images), envoyés tels quels à tous les visiteurs, sans programme exécuté à chaque visite | « sta-tik saït » | 0.2 |
| `site-packages` (le) | A | — | Dossier d'un environnement Python (ou d'un `.venv`) où `pip` installe les packages tiers | « saït-pa-ki-djiz » | 0.1 |
| `skip` | A | sauter un test | Marqueur de pytest qui empêche de lancer un test ; `skipif` le fait seulement si une condition est vraie | « skip » | 0.3 |
| slicing (le) | A | découpage par tranches | Extraction d'une partie d'une séquence (`liste[debut:fin:pas]`) qui renvoie une nouvelle séquence | « slaï-sing » | 0.1 |
| snake_case (le) | A | — | Convention de nommage PEP 8 en minuscules avec des tirets bas entre les mots (`unit_price`) | « snèïk-kèïss » | 0.1 |
| somme de contrôle (la) | B | *checksum*, empreinte | Signature unique (SHA-1 dans Git) calculée d'après le contenu d'un fichier pour détecter toute altération | « tchèk-seum » | 0.2 |
| sous-classe (la) | B | *subclass* | Classe plus précise qui hérite du comportement d'une classe parente (par exemple `DailyLimitError` qui dérive de `MobileMoneyError`) | — | 0.1 |
| sous-package (le) | B | *subpackage* | Package placé à l'intérieur d'un autre package pour organiser ses modules par thème | — | 0.1 |
| sous-chaîne (la) | B | *substring* | Suite de caractères contenue dans une chaîne plus grande | — | 0.1 |
| spécificateur de format (le) | B | *format specifier* | Code placé après `:` dans une f-string pour régler l'arrondi, l'alignement ou les séparateurs (`:,.2f`) | — | 0.1 |
| squash (le) | A | — | Réunir plusieurs commits en un seul ; sur GitHub, « Squash and merge » réunit les commits d'une pull request en un seul commit sur la branche de base | « skouach » | 0.2 |
| `src layout` (le) | A | — | Organisation de projet qui place les packages Python importables dans un sous-dossier `src/` séparé de la racine pour éviter les imports accidentels depuis le dossier courant | « ès-èr-cé lè-aout » | 0.1 |
| stash (le) | A | remisage, remise (Pro Git en français) ; *stash entry* : entrée du stash | Pile où Git met de côté les modifications des fichiers suivis non enregistrées dans un commit (`git stash push`), pour les réappliquer plus tard (`git stash pop`, `git stash apply`) | « stach » | 0.2 |
| status check (le) | A | contrôle, *check* | Résultat d'un contrôle automatique (job de GitHub Actions, par exemple) attaché à un commit ; on peut l'exiger avant une fusion | « sta-teuss tchèk » | 0.2 |
| `stderr` | A | *standard error* | Flux de sortie réservé aux messages d'erreur et diagnostics (`sys.stderr`), séparé de la sortie normale (`sys.stdout`) | « ès-té-dé-è-reur » | 0.1 |
| `stdin` | A | *standard input*, entrée standard | Flux d'entrée par défaut d'un programme (descripteur `0`), relié au clavier | « ès-té-dé-inn » | 0.2 |
| `stdout` | A | *standard output*, sortie standard | Flux de sortie normale d'un programme (descripteur `1`), relié à l'écran | « ès-té-dé-aout » | 0.2 |
| step (le) | A | étape | Élément d'un job, exécuté dans l'ordre : une commande (`run`) ou une action (`uses`) | « stèp » | 0.2 |
| StopIteration (la) | A | — | Exception levée par un itérateur lorsqu'il n'a plus d'élément à fournir | « stop i-té-ré-cheune » | 0.1 |
| str | A | — | Type des chaînes de caractères (texte) en Python, immuables et entourées de guillemets | « ès-té-èr » | 0.1 |
| `stream editor` (le) | A | éditeur de flux | Programme (`sed`) qui modifie un flux de texte ligne par ligne au fil de la lecture | « strim é-di-tor » | 0.2 |
| sucre syntaxique (le) | B | *syntactic sugar* | Écriture courte et plus lisible d'une syntaxe que le langage sait déjà exprimer autrement (comme `@dec` pour `f = dec(f)`) | — | 0.1 |
| suffixe (le) | B | *suffix* | Morceau de texte placé tout à la fin d'une chaîne de caractères | — | 0.1 |
| `super` | A | — | Fonction intégrée qui renvoie un objet proxy pour appeler une méthode de la classe parente (`super().__init__(...)`) | « sou-peur » | 0.1 |
| syntaxe (la) | B | *syntax* | Règles d'écriture d'un langage de programmation | — | 0.1 |
| `SyntaxError` (la) | A | erreur de syntaxe | Erreur que Python lève quand le code ne respecte pas la syntaxe ; rien ne s'exécute | « sin-taks-è-reur » | 0.1 |
| `SystemExit` (la) | A | sortie système | Exception (sous-classe de `BaseException`) levée quand un programme demande son arrêt avec `sys.exit()` | « sis-tèm-èg-zit » | 0.1 |
| `sys.path` | A | — | Liste de chaînes de caractères contenant les dossiers où Python cherche les modules lors d'un import | « sis-point-pass » | 0.1 |
| TabError (la) | A | erreur de tabulation | Exception (sous-classe d'`IndentationError`) levée quand un fichier mélange tabulations et espaces de façon ambiguë | — | 0.1 |
| tag (le) | A | étiquette | Repère fixe et nommé posé sur un commit précis de l'historique Git (léger ou annoté) | « tag » | 0.2 |
| tag annoté (le) | B | *annotated tag* | Objet Git complet qui pointe vers un commit et stocke auteur, date et message | — | 0.2 |
| tag léger (le) | B | *lightweight tag* | Simple pointeur nommé vers un commit, sans métadonnée propre | — | 0.2 |
| TDD (le) | A | *test-driven development*, développement piloté par les tests | Façon de programmer qui part d'une liste de cas, puis avance un test à la fois : écrire un test qui échoue, le faire réussir, ranger le code | « té-dé-dé » | 0.3 |
| temps écoulé (le) | B | *wall-clock time*, *elapsed time*, `real` | Durée vue sur une montre, du lancement à la fin d'un programme, attentes comprises | « ouol klok taïm » | 0.3 |
| temps processeur (le) | B | *CPU time*, `user` + `sys` | Temps pendant lequel le processeur travaille pour un programme, sans compter les attentes | « si-pi-you taïm » | 0.3 |
| test (le) | B | *test*, test automatique (*automated test*) | Code qui vérifie automatiquement qu'un autre code fait ce qu'il doit faire | — | 0.3 |
| test d'appartenance (le) | B | *membership test* | Opération qui vérifie avec `in` ou `not in` si une valeur appartient à un conteneur ou apparaît comme sous-chaîne dans un texte | — | 0.1 |
| test d'intégration (le) | B | *integration test* | Test qui vérifie que plusieurs parties du code, écrites séparément, marchent une fois reliées ; certaines équipes le réservent aux tests avec de vrais services | — | 0.3 |
| test unitaire (le) | B | *unit test* | Test qui vérifie le comportement d'une seule fonction isolée à partir d'entrées choisies | — | 0.1 |
| timeit | A | — | Module livré avec Python qui répète un petit code de nombreuses fois pour mesurer la durée d'un seul tour | « taïm-it » | 0.3 |
| `tmp_path` (la) | A | *temporary path* | Fixture fournie par pytest qui donne à chaque test un dossier temporaire neuf, sous la forme d'un objet `pathlib.Path` | « tèmp pass » | 0.3 |
| TOTP (le) | A | *time-based one-time password*, mot de passe à usage unique basé sur le temps | Code à usage unique calculé par une application à partir de l'heure ; pour GitHub, 6 chiffres renouvelés toutes les 30 secondes | « té-o-té-pé » | 0.2 |
| traceback (le) | A | trace d'appels | Liste des appels de fonctions affichée par Python juste avant une erreur, à lire de bas en haut | « trèïss-bak » | 0.0 |
| tri en place (le) | B | *in-place sort* | Tri qui modifie directement la liste existante en mémoire sans en créer une nouvelle, comme `list.sort()` qui renvoie `None` | — | 0.1 |
| tri stable (le) | B | *stable sort* | Propriété d'un tri (comme `sorted()` en Python) qui conserve l'ordre d'origine des éléments ayant une même clé de comparaison | — | 0.1 |
| troncature (la) | B | *truncation* | Suppression de la partie décimale vers zéro sans arrondir (`int(3.9)` donne `3`) | — | 0.1 |
| trunk (le) | A | tronc, branche principale | Branche longue unique sur laquelle toute l'équipe travaille en trunk-based development ; en général `main` dans Git | « treunk » | 0.2 |
| trunk-based development (le) | A | développement sur le tronc | Workflow où toute l'équipe travaille sur une seule branche longue (le *trunk*, en général `main`), avec des commits directs ou des branches de deux jours environ | « treunk-béïst di-vè-lop-meunt » | 0.2 |
| `try` | A | — | Mot-clé Python qui délimite le bloc de code surveillé dont les exceptions peuvent être attrapées par `except` | « traï » | 0.1 |
| tuple (le) | A | — | Suite ordonnée de valeurs entre parenthèses, non modifiable après sa création | « tiou-peul » | 0.1 |
| tuple packing (le) | A | emballage en tuple | Création implicite d'un tuple en séparant plusieurs valeurs par des virgules (`a, b` à droite de `=`) | « tiou-peul pa-king » | 0.1 |
| `TSV` | A | *Tab-Separated Values* | Format de tableau texte où les colonnes sont séparées par des tabulations | « té-èss-vé » | 0.2 |
| type (le) | B | *type* | Catégorie d'une valeur Python (`int`, `float`, `str`, `bool`, `NoneType`) qui fixe ses valeurs possibles et les opérations autorisées | — | 0.1 |
| type checker (le) | A | vérificateur de types | Outil qui analyse le code sans l'exécuter pour vérifier que les types utilisés correspondent aux type hints (`mypy`, etc.) | « taïp tchè-keur » | 0.1 |
| type hint (le) | A | annotation de type, *type annotation* | Indication facultative écrite dans le code (`prix: int`, `-> str`) pour préciser le type attendu d'une variable, d'un paramètre ou d'un retour | « taïp hint » | 0.1 |
| type union (le) | B | *union type* | Annotation combinant plusieurs types possibles avec la barre verticale (`int \| float`, `str \| None`), équivalente à `typing.Union` | — | 0.1 |
| TypeError (la) | A | erreur de type | Exception levée par Python quand une opération ou une fonction reçoit une valeur d'un type incompatible | « taïp-è-reur » | 0.1 |
| UnboundLocalError (l', f.) | A | erreur de variable locale non liée | Exception (sous-classe de `NameError`) levée quand une fonction lit une variable locale avant qu'une valeur lui soit associée | « eun-baound-lo-keul-è-reur » | 0.1 |
| `UnicodeDecodeError` (la) | A | erreur de décodage Unicode | Exception (sous-classe de `UnicodeError` et `ValueError`) levée lorsqu'une suite d'octets ne peut pas être décodée avec l'encodage demandé | « iou-ni-kod di-kod è-reur » | 0.1 |
| unpacking (l', m.) | A | déballage (*sequence unpacking*) | Affectation en une ligne des éléments d'un itérable (tuple, liste, chaîne) à plusieurs variables, de gauche à droite | « eun-pa-king » | 0.1 |
| union (l', f.) | B | *union* | Opération sur deux ensembles (`\|` ou `.union()`) qui rassemble tous les éléments présents dans au moins un des deux ensembles, sans doublon | — | 0.1 |
| upstream (le) | A | dépôt en amont (Pro Git en français), dépôt d'origine | Dépôt d'origine d'un fork, d'où viennent les changements ; par habitude, nom du remote qui pointe vers lui (`git remote add upstream`). À ne pas confondre avec la branche amont (*upstream branch*) d'une branche | « eup-strim » | 0.2 |
| `UTF-8` | A | — | Encodage universel capable de représenter tous les caractères Unicode sur 1 à 4 octets, recommandé par défaut dans `open()` | « iou-té-èf-huit » | 0.1 |
| `UTC` | A | *Coordinated Universal Time*, temps universel coordonné | Heure de référence mondiale sans décalage géographique ni changement d'heure saisonnier, utilisée pour stocker et comparer des dates entre pays | « iou-té-cé » | 0.1 |
| valeur absolue (la) | B | *absolute value* | Distance positive ou nulle d'un nombre à zéro, calculée avec `abs()` (`abs(-500)` vaut `500`) | — | 0.1 |
| valeur de hachage (la) | B | *hash value* | Empreinte numérique fixe calculée à partir d'un objet pour le ranger et le retrouver rapidement dans un ensemble ou un dictionnaire | — | 0.1 |
| valeur de retour (la) | B | *return value* | Valeur transmise par une fonction au code qui l'a appelée via `return` (`None` par défaut si aucun résultat n'est précisé) | — | 0.1 |
| valeur par défaut (la) | B | *default value* | Valeur de secours renvoyée par une fonction ou prise par un paramètre quand rien d'autre n'est fourni (ex. `default=0` dans `min()`) | — | 0.1 |
| valeur sentinelle (la) | B | *sentinel value* | Valeur neutre (souvent `None` en Python) utilisée comme signal pour indiquer qu'aucune valeur ou collection n'a été fournie lors de l'appel | — | 0.1 |
| validation de saisie (la) | B | *input validation* | Vérification du format et des bornes d'une donnée saisie au clavier avant de la convertir ou de l'utiliser | — | 0.1 |
| ValueError (la) | A | erreur de valeur | Exception levée quand un argument a le bon type mais une valeur invalide (`int("12.5")`) | « va-liou-è-reur » | 0.1 |
| variable (la) | B | *variable* | Nom qui désigne une valeur gardée en mémoire | — | 0.1 |
| variable de classe (la) | B | *class variable* | Variable définie directement dans le bloc `class`, stockée dans l'espace de nommage de la classe et partagée par toutes ses instances | — | 0.1 |
| variable d'instance (la) | B | *instance variable* | Variable attachée à un objet précis via `self` (souvent dans `__init__`), propre à cette instance | — | 0.1 |
| variable d'environnement (la) | B | *environment variable* | Paire clé-valeur stockée par le système d'exploitation pour le programme en cours, lue en Python via `os.environ` ou `os.getenv()` | — | 0.1 |
| virgule fixe (la) | B | *fixed-point* | Représentation numérique imposant un nombre fixe de chiffres après la virgule (courante pour les montants monétaires) | — | 0.1 |
| VS Code | A | Visual Studio Code | Éditeur de code gratuit de Microsoft, avec un terminal intégré et des extensions | « vi-èss code » | 0.0 |
| vue (de dictionnaire) (la) | B | *dictionary view*, *view object* | Objet dynamique renvoyé par `keys()`, `values()` ou `items()` qui reflète en direct le contenu du dictionnaire sans le copier | — | 0.1 |
| `with` | A | — | Mot-clé Python qui exécute un bloc de code sous le contrôle d'un context manager pour garantir le nettoyage (comme la fermeture d'un fichier) | « ouiss » | 0.1 |
| `xfail` | A | échec attendu (*expected failure*) | Marqueur de pytest pour un test qui doit échouer pour l'instant, par exemple à cause d'un bug connu ; le test est lancé quand même | « ex-féïl » | 0.3 |
| YAML (le) | A | — | Format de texte à base de clés, de listes et de retraits par espaces, courant pour les fichiers de configuration | « ya-meul » | 0.2 |
| workflow (le) | A | flux de travail | Suite d'étapes automatisées ou habituelles pour accomplir une tâche ; pour les branches, la règle commune d'une équipe | « weurk-flo » | 0.2 |
| working tree (le) | A | répertoire de travail, *working directory* | Ensemble des fichiers visibles et modifiables sur ton disque dans le dossier du dépôt | « weur-king tri » | 0.2 |
| wrapper (le) | A | enveloppe, fonction enveloppe | Fonction imbriquée définie à l'intérieur d'un décorateur pour encadrer l'appel de la fonction d'origine (`*args`, `**kwargs`) | « ra-peur » | 0.1 |
| `yield` | A | — | Mot-clé Python qui met en pause une fonction génératrice et renvoie une valeur, en reprenant juste après au prochain `next()` | « yild » | 0.1 |
| `yield from` | A | *subgenerator delegation* | Syntaxe Python qui délègue directement la production des valeurs à un autre itérable ou sous-générateur | « yild from » | 0.1 |
| ZeroDivisionError (la) | A | division par zéro | Exception levée par Python quand on tente de diviser par zéro (`/`, `//` ou `%`) | « zi-ro di-vi-jeun è-reur » | 0.1 |
| zip | A | — | Fonction intégrée qui parcourt plusieurs itérables en parallèle élément par élément (avec `strict=True` depuis Python 3.10) | « zip » | 0.1 |
| archive (l', f.) | B | *archive* | Fichier unique qui regroupe plusieurs fichiers et dossiers en conservant leur structure, souvent avec compression | — | 0.2 |
| `buffer` (le) | A | tampon | Petite zone de mémoire où un programme garde des données en attente : le texte d'un éditeur comme `nano` avant l'enregistrement, ou le bloc d'un fichier en cours de lecture | « beu-feur » | 0.2 |
| `builtin` (le) | A | commande interne | Commande intégrée directement dans le shell (`cd`, `echo`, `export`), exécutée sans chercher de fichier dans `$PATH` | « bil-tinn » | 0.2 |
| `chmod` | A | *change mode* | Commande Linux qui modifie les droits d'accès (`rwx`) d'un fichier ou d'un dossier, en mode symbolique ou octal | « cé-ach-mod » | 0.2 |
| `chown` | A | *change owner* | Commande Linux qui modifie l'utilisateur propriétaire ou le groupe associé à un fichier ou un dossier | « cé-ach-ôwn » | 0.2 |
| `curl` | A | — | Outil en ligne de commande pour transférer des données ou lire des en-têtes depuis une URL (HTTP, HTTPS, FTP) | « keurl » | 0.2 |
| droits (les, m.) | B | *permissions* | Règles (`r` lecture, `w` écriture, `x` exécution ou traversée) qui fixent ce que le propriétaire (`u`), le groupe (`g`) et les autres (`o`) peuvent faire sur un fichier ou un dossier | — | 0.2 |
| gestionnaire de paquets (le) | B | *package manager* | Outil (`apt` sous Ubuntu) qui automatise la recherche, l'installation, la mise à jour et la suppression des logiciels et de leurs dépendances | — | 0.2 |
| `nano` | A | — | Éditeur de texte simple et sans mode utilisable directement dans le terminal | « na-no » | 0.2 |
| `PID` (le) | A | *Process ID*, identifiant de processus | Numéro entier unique attribué par le système à chaque processus actif | « pé-i-dé » | 0.2 |
| processus (le) | B | *process* | Instance d'un programme en cours d'exécution, avec sa mémoire propre et un `PID` | — | 0.2 |
| shell de connexion (le) | B | *login shell* | Session shell démarrée lors d'une connexion (SSH ou `--login`), qui lit `/etc/profile` et `~/.bash_profile` | — | 0.2 |
| signal (le) | B | *signal* | Message court envoyé par le noyau ou un utilisateur à un processus pour l'interrompre ou l'arrêter (`SIGINT`, `SIGTERM`, `SIGKILL`) | — | 0.2 |
| `tar` | A | *tape archiver* | Utilitaire Linux qui assemble plusieurs fichiers et dossiers en une archive (souvent compressée en `.tar.gz` avec `-z`) | « tar » | 0.2 |
| variable shell (la) | B | *shell variable* | Variable définie dans la session shell en cours (`NOM=valeur`), non transmise aux sous-programmes tant qu'elle n'est pas exportée | — | 0.2 |
| `Vim` | A | — | Éditeur de texte modal en terminal, souvent configuré par défaut sur les systèmes Unix (quitter sans sauver avec `:q!`) | « vim » | 0.2 |
| `zsh` | A | Z shell | Interpréteur de commandes Unix utilisé par défaut sur macOS récent, dont le fichier de configuration est `~/.zshrc` | « zède-ès-ach » | 0.2 |
| client (le) | B | *client* | Programme ou machine qui initie une connexion pour demander un service à un serveur (`ssh`, navigateur web) | — | 0.2 |
| code de retour (le) | B | *exit status*, code de sortie | Nombre entier (`0` à `255`) renvoyé par une commande ou un script à sa fin ; `0` indique le succès | — | 0.2 |
| condition (la) | B | *condition* | Expression ou commande évaluée pour choisir quelle branche d'un programme exécuter | — | 0.2 |
| `cron` | A | — | Service système (démon) sous Linux qui exécute des commandes automatiquement selon un calendrier | « kronn » | 0.2 |
| `crontab` (la) | A | *cron table* | Fichier de configuration (et commande) listant les tâches planifiées d'un utilisateur pour `cron` | « kronn-tab » | 0.2 |
| démon (le) | B | *daemon* | Programme qui tourne en arrière-plan sur le système sans interaction directe avec l'utilisateur | — | 0.2 |
| empreinte (l', f.) | B | *fingerprint* | Résumé court et unique d'une clé publique permettant de vérifier l'identité d'un serveur SSH | — | 0.2 |
| `local` | A | — | Mot-clé bash qui restreint la portée d'une variable à la fonction en cours et à ses sous-fonctions | — | 0.2 |
| paramètre positionnel (le) | B | *positional parameter* | Variable numérotée (`$1`, `$2`, …) qui reçoit automatiquement un argument passé au script ou à une fonction | — | 0.2 |
| script shell (le) | B | *shell script* | Fichier texte contenant des commandes shell exécutées d'un coup par un interpréteur comme bash | « skript chèl » | 0.2 |
| serveur (le) | B | *server* | Machine ou programme (`sshd`) qui attend les connexions entrantes et fournit un service à distance | — | 0.2 |
| shebang (le) | A | `#!` | Première ligne d'un script (`#!/usr/bin/env bash`) qui indique au système quel interpréteur doit lire le fichier | « chi-bang » | 0.2 |
| SSH (le) | A | *Secure Shell* | Protocole et outil qui ouvrent une connexion chiffrée et authentifiée vers une machine distante | « ès-ès-ach » | 0.2 |
| substitution de commande (la) | B | *command substitution* | Syntaxe `$(commande)` qui exécute une commande et remplace l'expression par sa sortie standard | — | 0.2 |
| word splitting (le) | A | découpage en mots | Opération par laquelle bash découpe le résultat d'une expansion non protégée sur les caractères de `$IFS` (espaces, tabulations, sauts de ligne) | « weurd spli-ting » | 0.2 |
| backtick (le) | A | accent grave | Caractère `` ` `` utilisé en Markdown pour délimiter du code en ligne ou des blocs de code clôturés | « bak-tik » | 0.2 |
| badge (le) | A | indicateur | 1. Lettre (`M`, `U`, `D`) ou pastille chiffrée affichée par VS Code pour signaler l'état des fichiers Git. 2. Sur GitHub, petite image qui dit si un workflow passe ou échoue (badge d'état, *status badge*) | « badj » | 0.2 |
| Command Palette (la) | A | palette de commandes | Barre de recherche ouverte avec `Ctrl+Shift+P` (`Cmd+Shift+P`) pour lancer n'importe quelle action de VS Code et voir son raccourci | « ko-mand pa-lèt » | 0.2 |
| espace de travail (l', m.) | B | *workspace* | Dossier d'un projet ouvert dans VS Code, où sont enregistrés les réglages propres au projet (`.vscode/settings.json`) | « weurk-spèïss » | 0.2 |
| Explorer (l', m.) | A | explorateur de fichiers | Panneau latéral de VS Code qui affiche les dossiers et fichiers du projet ouvert | « èks-plo-reur » | 0.2 |
| GFM | A | *GitHub Flavored Markdown* | Dialecte de Markdown utilisé sur GitHub qui ajoute notamment les tableaux et les listes de tâches à CommonMark | « gé-èf-èm » | 0.2 |
| HTML (le) | A | *HyperText Markup Language* | Langage à balises utilisé pour structurer et afficher les pages web dans un navigateur | « ach-té-èm-èl » | 0.2 |
| Markdown (le) | A | — | Langage léger qui met en forme du texte brut avec des symboles simples (`#`, `*`, `-`, `>`) avant de le convertir en HTML | « mark-daoun » | 0.2 |
| Quick Open (le) | A | ouverture rapide | Barre ouverte avec `Ctrl+P` (`Cmd+P`) pour ouvrir rapidement un fichier ou un symbole du projet par son nom | « kouik o-peune » | 0.2 |
| réglages (les, m.) | B | *settings* | Options de configuration de VS Code enregistrées au format JSON au niveau utilisateur ou espace de travail | — | 0.2 |
| Source Control (le) | A | contrôle de source | Panneau de VS Code (`Ctrl+Shift+G`) qui pilote Git visuellement pour trier, relire et enregistrer les changements dans des commits | « sours kon-trôl » | 0.2 |
| staging area (la) | A | zone d'attente, *index* | Zone intermédiaire (`Staged Changes`) où l'on place les modifications sélectionnées pour le prochain commit | « sté-djing é-ri-a » | 0.2 |
| terminal intégré (le) | B | *integrated terminal* | Terminal intégré dans le panneau du bas de VS Code (``Ctrl+` ``) qui démarre directement à la racine du projet | — | 0.2 |
| texte alternatif (le) | B | *alt text* | Courte description écrite entre crochets pour décrire une image aux lecteurs d'écran ou quand l'image ne charge pas | — | 0.2 |
| untracked | A | non suivi | Se dit d'un fichier présent dans le dossier du dépôt que Git ne suit pas encore : absent du dernier commit et jamais ajouté avec `git add` (`??` dans `git status -s`, `U` dans VS Code) | « eun-trakt » | 0.2 |

## Données et machine learning

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| baseline (la) | A | modèle de référence | Solution simple à battre, pour savoir si un modèle apporte vraiment quelque chose | « béss-laïne » | 1.4 |
| batch (le) | A | lot | Petit groupe d'exemples traités ensemble pendant l'entraînement | « batch » | 2.2 |
| dataset (le) | A | jeu de données | Ensemble de données rangées pour une analyse ou un entraînement | « dé-ta-sète » | 0.5 |
| edge case (le) | A | cas limite | Situation au bord de ce qu'une règle prévoit (première ou dernière valeur acceptée, liste vide), où un programme se trompe plus facilement | « èdj kèss » | 0.3 |
| entraînement (l') | B | *training* | Étape où le modèle apprend à partir des données | « tré-ning » | 1.4 |
| epoch (l', f.) | A | — | Un passage complet sur toutes les données d'entraînement | « i-pok » | 2.2 |
| feature (la) | A | variable explicative | Information donnée au modèle pour faire sa prédiction (attention : en produit, *feature* veut dire « fonctionnalité ») | « fi-tcheur » | 1.4 |
| généralisation (la) | B | *generalization* | Capacité d'un modèle à bien prédire sur des données qu'il n'a jamais vues | — | 1.4 |
| inférence (l') | B | *inference* | Utilisation d'un modèle déjà entraîné pour faire une prédiction | — | 2.2 |
| label (le) | A | étiquette | 1. Machine learning : bonne réponse associée à un exemple, que le modèle doit apprendre. 2. GitHub : étiquette de couleur posée sur une issue, une pull request ou une discussion pour la classer (`bug`, `question`, `good first issue`…) | « lé-beul » | 1.3 (sens 1), 0.2 (sens 2) |
| learning rate (le) | A | taux d'apprentissage | Taille des pas que fait le modèle pour corriger ses erreurs | « leur-ning rét » | 2.1 |
| loss (la) | A | fonction de perte | Nombre qui mesure à quel point le modèle se trompe | « loss » | 2.1 |
| machine learning (le) | A | apprentissage automatique | Champ de l'IA où un programme apprend à partir de données au lieu de suivre des règles écrites à la main | « ma-chine leur-ning » | 1.4 |
| modèle (le) | B | *model* | Relation mathématique tirée des données, dont les paramètres sont réglés à l'entraînement | — | 1.4 |
| notebook (le) | A | — | Document (Jupyter) qui mélange code, résultats et texte | « nôt-bouk » | 1.2 |
| overfitting (l', m.) | A | surapprentissage | Le modèle apprend par cœur les données d'entraînement et se trompe sur les nouvelles | « o-veur-fi-ting » | 1.4 |
| paramètre (le) | B | *parameter* | Réglage d'un modèle choisi pendant l'entraînement (pour une fonction Python, on dit plutôt argument) | — | 1.4 |
| pipeline (le) | A | chaîne de traitement | Suite d'étapes enchaînées automatiquement, des données brutes au résultat | « paï-p-laïne » | 1.7 |
| poids (les, m.) | B | *weights* | Paramètres numériques d'un réseau de neurones ou d'un LLM, fixés à l'entraînement | « ouéts » | 3.4 |
| tenseur (le) | B | *tensor* | Tableau de nombres à plusieurs dimensions, l'objet de base de PyTorch | — | 2.2 |

## LLM et IA générative

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| agent (l', m.) | B | *agent* | Programme qui utilise un LLM pour décider d'actions et appeler des outils | — | 3.6 |
| base vectorielle (la) | B | *vector store*, *vector database* | Base qui range des embeddings et retrouve les plus proches d'une question | « vèk-teur stor » | 3.4 |
| benchmark (le) | A | banc d'essai | Ensemble de tests standard pour comparer des modèles | « bèntch-mark » | 3.1 |
| chaîne d'approvisionnement (la) | B | *supply chain* | Tout ce qui vient de tiers : modèles, jeux de données, bibliothèques, fichiers | « seu-plaï tchéne » | 5.1 |
| embedding (l', m.) | A | plongement (rare) | Liste de nombres qui représente le sens d'un texte | « èm-bè-ding » | 2.4 |
| fenêtre de contexte (la) | B | *context window* | Quantité maximale de tokens qu'un LLM peut lire en une fois | « kon-tèkst ouinn-do » | 3.4 |
| fine-tuning (le) | A | ajustement fin | Réentraîner un modèle existant sur des données d'un domaine précis | « faïne-tiou-ning » | 3.7 |
| hallucination (l', f.) | B | *hallucination* | Réponse inventée ou fausse qu'un LLM présente comme vraie | — | 3.4 |
| index (l', m.) | B | *index* | Structure qui permet de retrouver vite des passages dans une collection de documents | — | 3.4 |
| injection de prompt (l', f.) | B | *prompt injection* | Texte qui pousse un LLM à suivre les consignes d'un attaquant ; directe ou cachée dans un document | « prompte in-djèk-cheune » | 3.4 |
| lethal trifecta (la) | A | trio fatal | Accès à des données privées, contenu non fiable et sortie vers l'extérieur réunis dans un même agent | « li-theul traï-fèk-ta » | 5.1 |
| LLM (le) | A | grand modèle de langage | *Large Language Model* : modèle entraîné sur d'énormes quantités de texte | « èl-èl-èm » | 3.1 |
| model card (la) | A | fiche du modèle | Document qui décrit un modèle : usage prévu, performances, limites | « mo-deul kard » | 2.5 |
| prompt (le) | A | consigne | Texte qu'on envoie à un LLM pour lui demander quelque chose | « prompte » | 3.2 |
| prompt système (le) | B | *system prompt* | Consignes cachées que l'application envoie au LLM avant la question de l'utilisateur | « sis-teum prompte » | 3.2 |
| RAG (le) | A | — | *Retrieval-Augmented Generation* : le LLM répond en s'appuyant sur des documents retrouvés | « rag » | 3.4 |
| token (le) | A | jeton | Morceau de mot que le LLM lit et produit ; les coûts se comptent en tokens | « to-keun » | 3.1 |
| XSS (le) | A | *cross-site scripting* | Attaque où du code JavaScript glissé dans une page s'exécute dans le navigateur de la victime | « iks-èss-èss » | 5.1 |

## Production

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| API (l', f.) | A | — | Moyen pour deux programmes de communiquer, souvent par HTTP | « a-pé-i » ou « é-pi-aï » | 0.5 |
| ASGI (l', f.) | A | — | Norme qui fixe comment un serveur web et un framework Python se parlent | « a-èss-dji-aï » | 4.2 |
| backend (le) | A | — | Partie d'une application qui tourne sur le serveur | « bak-ènd » | 4.2 |
| cache (le) | A | — | Mémoire où l'on garde un résultat pour ne pas le recalculer | « kache » | 4.8 |
| CI/CD (la) | A | intégration et déploiement continus | Automatisation des tests et de la mise en ligne à chaque modification | « si-aï si-di » | 4.6 |
| conteneur (le) | B | *container* | Paquet qui contient une application et tout ce qu'il lui faut pour tourner (Docker) | — | 4.3 |
| déploiement (le) | B | *deployment* | Mise en ligne d'une application pour de vrais utilisateurs | — | 4.4 |
| endpoint (le) | A | point d'accès | Adresse précise d'une API qui répond à un type de demande | « ènd-poïnte » | 4.2 |
| frontend (le) | A | — | Partie d'une application que voit l'utilisateur | « fronte-ènd » | 4.2 |
| gestionnaire (le) | B | *handler* | Code du serveur qui traite une requête et construit la réponse | « an-dleur » | 4.2 |
| localhost (le) | A | boucle locale, `127.0.0.1` | Nom qui désigne ta propre machine ; un serveur qui y écoute n'est joignable que depuis elle | « lo-keul-host » | 4.2 |
| log (le) | A | journal | Message enregistré par un programme pour garder la trace de ce qu'il fait | — | 0.3 |
| monitoring (le) | A | supervision | Surveillance continue d'un service en production | « mo-ni-to-ring » | 4.7 |
| port (le) | B | *port* | Numéro qui distingue les programmes réseau d'une même machine (80, 443, 8000) | — | 4.2 |
| sans état | B | *stateless* | Se dit d'un protocole où chaque requête se comprend seule, sans la précédente (HTTP) | « stéte-lèss » | 4.2 |
| socket (le) | A | — | Point de connexion réseau qu'un programme ouvre pour envoyer et recevoir des messages | « so-kète » | 4.2 |
| TCP (le) | A | — | Protocole qui transporte les messages HTTP entre deux machines | « té-cé-pé » | 4.2 |
