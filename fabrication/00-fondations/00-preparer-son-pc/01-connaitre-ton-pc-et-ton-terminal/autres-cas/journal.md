## Recherche — 2026-11-26

### Décisions
- **Exclusion des règles de la formation des questions à sourcer** : les règles sur la RAM (4 Go pour les étapes 0 et 1 sur tout système, puis 8 Go nécessaires avec Colab/Kaggle en option ou ajout de RAM non obligatoire), le nombre de cœurs (4 conseillés, 2 acceptés), et la conduite à tenir sur un Mac ou un Linux trop ancien (essayer les étapes 0 et 1, sinon un autre ordinateur d'un proche/école ou un autre ordinateur sous Linux) viennent d'`AGENTS.md` § 4.2 et de la fiche du module. Conformément à la consigne, elles ne figurent pas dans `questions:`.
- **Réutilisation ciblée des pages déjà vérifiées dans `pc-pas-pret` et `pc-pret`** : six pages officielles déjà lues et vérifiées pour les leçons voisines couvrent directement le cadrage de `autres-cas` (`support.apple.com/fr-fr/108382`, `102624`, `122867`, `127255`, `code.visualstudio.com/docs/supporting/requirements`, `help.gnome.org/users/gnome-help/stable/files-delete.html.fr` et `disk-capacity.html.fr`, soit 7 pages au total déjà validées).
- **Ajout de sources officielles pour les points nouveaux du cadrage** :
  - `support.apple.com/fr-fr/102662` pour compléter la mise à jour de macOS sur les versions antérieures à Ventura.
  - `support.apple.com/fr-fr/104984` et `support.apple.com/fr-fr/guide/mac-help/mh35860/mac` pour couvrir la sauvegarde d'un Mac avec Time Machine sur un périphérique de stockage externe.
  - `documentation.ubuntu.com/desktop/en/latest/how-to/upgrade-ubuntu-desktop/` et `ubuntu.com/tutorials/upgrading-ubuntu-desktop` pour couvrir la mise à jour et la mise à niveau d'une distribution Linux Ubuntu Desktop (avec sauvegarde préalable, espace disque et outil graphique).
- **Respect strict de la limite de 12 pages et de la règle « au moins deux pages par question »** : les 12 candidates retenues sont toutes des documentations officielles (`documentation-officielle`), et chacune des 5 questions est couverte par 2 à 4 pages.

### Écarté
- `https://code.visualstudio.com/docs/remote/linux` : documentation officielle de VS Code sur les prérequis Linux de *VS Code Server* (Remote - SSH / Dev Containers), pas directement de VS Code bureau. Écartée pour éviter toute confusion de périmètre et rester dans la limite des 12 pages, d'autant que `code.visualstudio.com/docs/supporting/requirements` (déjà vérifiée) documente déjà explicitement Ubuntu Desktop 20.04, Debian 10, GLIBC 2.28 et macOS.
- `https://support.apple.com/fr-fr/guide/mac-help/mchlpx1065/mac` (« Garder votre Mac à jour ») : redondante avec `support.apple.com/fr-fr/108382` et orientée uniquement vers la dernière version de macOS ; `102662` a été préférée car elle traite aussi des versions antérieures.
- `https://support.apple.com/fr-fr/guide/mac-help/mchlp1093/mac` (« Supprimer des fichiers et dossiers sur Mac ») : redondante avec `support.apple.com/fr-fr/102624` (déjà vérifiée) qui couvre déjà le déplacement vers un lecteur externe, le dossier Téléchargements et le vidage de la Corbeille.
- `https://support.apple.com/fr-fr/guide/mac-help/mh11422/mac` : vérifiée comme portant sur la *restauration* depuis Time Machine, et non sur la création d'une sauvegarde.
- `https://support.apple.com/fr-fr/102371` : apparue dans une recherche d'URL mais vérifiée comme hors sujet (code d'accès oublié iPhone/iPad).
- `https://www.debian.org/releases/stable/releasenotes` : page d'index renvoyant vers les notes de publication par architecture plutôt qu'une page précise sur la mise à jour.
- `https://help.ubuntu.com/stable/ubuntu-help/addremove-update.html.fr` et `files-trash.html.fr` : URLs proposées dans un résumé de recherche appuyé sur des sources tierces (Blogspot, AskUbuntu) sans confirmation directe sur `help.ubuntu.com` ; écartées pour éviter un 404.
- Wiki communautaire francophone (`ubuntu-fr.org`, `fr.ubuntuwire.net`), blogs/sites grand public (`lecrabeinfo.net`, `clubic.com`, `mackeeper.com`, `mcprice.fr`, `astuces-pratiques.fr`, `utilisersonmac.com`) et forums (`stackoverflow.com`, `askubuntu.com`) : écartés au profit des documentations officielles d'Apple, de Microsoft (VS Code), de GNOME et de Canonical (Ubuntu).

### Doutes
- **Mention explicite de « Préférences Système » avant macOS Ventura 13** : la page `108382` (déjà lue) ne cite que « Réglages Système », et `102624` (déjà lue) cite « Réglages Système » depuis Ventura 13 mais renvoie vers « À propos de ce Mac » pour le stockage avant Ventura. Il faudra vérifier lors de la lecture par le pilote si `support.apple.com/fr-fr/102662` cite explicitement le libellé « Préférences Système » pour les versions antérieures à macOS Ventura 13 ; sinon, il faudra soit ajouter une page d'aide Apple spécifique à macOS Monterey, soit poser `TODO(vérifier)` sur le libellé « Préférences Système » conformément au cadrage.
- **Libellés d'interface Ubuntu en français** : aucune page officielle en français n'a été trouvée sur `help.ubuntu.com` pour le gestionnaire de mises à jour graphique (`Software Updater`). Les deux pages Ubuntu retenues sont en anglais : lors de la rédaction, il faudra éviter de traduire les libellés d'interface depuis l'anglais sans source francophone officielle (ou poser `TODO(vérifier): libellé exact`, conformément à la règle 8).
- **Copie manuelle de sauvegarde sur Mac** : `104984` et `mh35860/mac` documentent Time Machine sur périphérique externe, et `102624` documente le déplacement de fichiers vers un lecteur externe pour libérer de la place. Il faudra vérifier lors de l'extraction si l'une de ces pages mentionne explicitement la copie manuelle sur disque externe comme méthode de sauvegarde (ou s'en tenir à ce que les pages disent exactement).


## Extraction — 2026-11-26

### Décisions
- **Rétention des documentations officielles lues utiles** : toutes les sources retenues dans `sources.yaml` proviennent des fichiers lus par le pilote dans `pages/` (Apple Support et Guide d'utilisation du Mac en français, Microsoft Visual Studio Code en anglais, Aide de GNOME en français, documentation officielle Ubuntu Desktop de Canonical en anglais).
- **Extraction ciblée et vérifiable** : chaque fait est formulé en une phrase simple en français et appuyé par une citation recopiée mot pour mot (caractères typographiques et espaces insécables compris) depuis le fichier de la page correspondante.
- **Couverture des 5 questions** : les questions 1 à 5 disposent toutes de plusieurs faits sourcés (`questions_sans_source: []`), complétés lors de la rédaction par les règles de la formation issues d'`AGENTS.md` § 4.2 (RAM 4 Go / 8 Go, 2 cœurs / 4 cœurs, conduite à tenir sur Mac ou Linux trop ancien).
- **Respect strict de ce que dit chaque source** : pour `apple-compat-macos-26` (`122867`), la page liste des modèles de 2019–2020 (ex. `MacBook Pro (16 pouces, 2019)`) sans mentionner le mot « Intel » ; l'affirmation `f22` s'en tient donc aux modèles listés, tandis que `f24` (`apple-compat-macos-27`) documente explicitement l'exigence d'une « puce Apple » pour macOS 27 Golden Gate.

### Écarté
- `https://support.apple.com/fr-fr/102662` : non lue par le pilote (`URLError : <urlopen error _ssl.c:1011: The handshake operation timed out>`). Conformément aux règles, elle n'est pas listée dans `sources.yaml`.
- `https://ubuntu.com/tutorials/upgrading-ubuntu-desktop` : lue dans `4f5247e20c4eaaf6.txt`, mais son propre avertissement en tête d'article indique qu'elle a été remplacée par la documentation produit (`This tutorial has been rewritten and replaced by the Upgrade Ubuntu Desktop guide in the product documentation`) et ses exemples portent sur d'anciennes versions (Ubuntu 22.04 LTS / 22.10). Écartée au profit de la documentation produit à jour (`ubuntu-doc-upgrade`, mise à jour le 15 octobre 2026).

### Doutes
- **Libellé « Préférences Système » avant macOS Ventura 13** : la page `support.apple.com/fr-fr/102662` n'ayant pas pu être téléchargée (timeout SSL), aucune des 10 pages lues ne cite explicitement le libellé « Préférences Système » pour les versions de macOS antérieures à Ventura 13 (les pages `108382`, `104984` et `102624` ne citent que « Réglages Système » depuis Ventura 13, et « À propos de ce Mac » pour le stockage avant Ventura). Conformément au cadrage et à la règle 8, si aucune page Apple en français sur macOS Monterey ou antérieur n'est ajoutée, le libellé « Préférences Système » devra porter un `TODO(vérifier)` lors de la rédaction (ou ne pas être affirmé sans source). Pour lever ce doute, il faudrait lire une page du Guide d'utilisation du Mac en français pour macOS Monterey 12 portant sur la mise à jour logicielle.
- **Libellés d'interface Ubuntu en français** : la documentation retenue pour Ubuntu (`ubuntu-doc-upgrade`) est en anglais (`Software Updater`, `Upgrade`). Lors de la rédaction, il ne faudra pas traduire ces libellés depuis l'anglais sans source officielle francophone : garder le libellé anglais avec `TODO(vérifier): libellé exact` (règle 8) ou décrire l'action sans inventer un nom de menu français.
- **Copie manuelle de fichiers comme sauvegarde sur Mac** : les pages Apple lues documentent la sauvegarde avec Time Machine sur clé USB ou disque externe (`104984`, `mh35860/mac`) et le déplacement de fichiers vers un lecteur externe pour libérer de l'espace (`102624`), sans présenter explicitement la copie manuelle comme procédure de sauvegarde. La rédaction devra donc s'en tenir à ce que les pages disent (Time Machine sur périphérique externe pour sauvegarder, déplacement vers un lecteur externe pour libérer de la place), conformément au cadrage (« si une page le dit »).
- **Taille exacte du téléchargement d'une mise à jour macOS ou Ubuntu** : `ubuntu-doc-upgrade` mentionne « plusieurs gigaoctets » d'espace libre nécessaires pendant la mise à niveau (`several gigabytes`), sans donner une taille exacte de téléchargement ; `apple-maj-macos` ne donne pas de taille de téléchargement. Lors de la rédaction, il faudra annoncer l'ordre de grandeur sourcé (« plusieurs gigaoctets » pour Ubuntu) et poser `TODO(vérifier)` sur la taille exacte du téléchargement si elle est évoquée.


## Plan — 2026-11-26

### Décisions
- **Unification autour d'une seule idée directrice** : la leçon regroupe trois situations (Mac, Linux, et PC modeste à 4 Go de RAM ou 2 cœurs) issues du découpage de `pc-pas-pret`. Elles sont articulées autour d'une seule démarche de décision : sauvegarder puis libérer le disque et mettre à jour sans consommer son forfait, ou appliquer les règles gratuites de la formation avant de poser un verdict clair et de revérifier avec `pc-pret`.
- **Séparation stricte entre faits sourcés et règles de la formation** : les procédures Mac, Linux (GNOME, Ubuntu) et seuils VS Code s'appuient exclusivement sur `sources.yaml` (`f1` à `f45`), tandis que les règles sur 40 Go libres, 4 Go de RAM / 8 Go, 2 cœurs / 4 cœurs, Colab/Kaggle gratuits et la conduite sur Mac ou Linux trop ancien (« essayer les étapes 0 et 1, sinon un autre ordinateur d'un proche/école ou un autre ordinateur sous Linux », sans jamais installer Linux sur un Mac) sont traitées comme des règles de la formation (`AGENTS.md` § 4.2), sans renvoi externe.
- **Formulation systématique sur la connexion et l'absence d'achat** : conformément à la règle 13, chaque téléchargement lourd précise « avec une connexion qui n'utilise pas ton forfait (école, université, cybercafé, box d'un proche) ; le partage de connexion de ton téléphone utilise ton forfait » avec taille ou `TODO(vérifier)`, et tout support externe (disque, clé USB) prévoit explicitement l'emprunt sans achat.
- **Fil rouge et double couverture Exemple / Mini-exercice** : l'exemple reprend Moussa à Bamako aidant deux camarades (un Mac presque plein + un PC Linux Ubuntu à 4 Go de RAM et 2 cœurs), et le mini-exercice reprend Awa à Bafoussam avec un PC Linux trop ancien à 4 Go / 2 cœurs / disque plein et un Mac trop ancien, ce qui permet d'exercer les trois verdicts possibles.
- **Maintien de `termes_nouveaux: []`** : conforme à la fiche du module (« Termes prévus par la fiche : aucun ») ; les outils cités (Time Machine, GNOME, Colab, Kaggle) seront expliqués en français simple à leur première apparition sans alourdir le glossaire.

### Écarté
- **Faits secondaires de `sources.yaml` non retenus dans `faits_utilises`** : afin de respecter la limite bloquante de 800 mots en phrases complètes niveau B1 lors de la rédaction, les faits suivants ont été écartés du plan : `f8` (capacité double recommandée pour Time Machine), `f13` (menu « Sauvegarder maintenant »), `f15` (instantanés locaux APFS), `f16` (fichiers système exclus de Time Machine), `f22` (modèle MacBook Pro 16 pouces 2019 sous Tahoe 26), `f24` (condition puce Apple pour macOS 27), `f27` (RHEL 8 et Fedora 36), `f29` (GLIBCXX 3.4.25), `f30` (taille de téléchargement de VS Code, qui relève du chapitre 2), `f33` (vérification de l'espace libre sous GNOME, déjà vue dans `pc-pret`) et `f38` (version Ubuntu 26.04 LTS, non nécessaire pour vérifier le seuil minimal Ubuntu 20.04 de VS Code).
- **Copie manuelle comme procédure de sauvegarde sur Mac** : aucune page Apple lue dans `sources.yaml` ne décrit la copie manuelle comme procédure de sauvegarde (seulement Time Machine pour sauvegarder, `f7`, et le déplacement vers un lecteur externe pour libérer de l'espace, `f18`). Le plan s'en tient strictement à ce que disent les sources, conformément au cadrage (« si une page le dit »).
- **Traduction maison du libellé `Software Updater` d'Ubuntu** : conformément à la règle 8, le libellé anglais issu de `ubuntu-doc-upgrade` (`f43`) est conservé avec `TODO(vérifier): libellé exact en français` plutôt que traduit de mémoire.
- **Conseil d'installer Linux sur un ancien Mac** : explicitement écarté (opération risquée non expliquée, conformément au cadrage et à la relecture 2 de `pc-pas-pret`).

### Doutes
- **Nombre d'idées et contrainte des 800 mots** : bien qu'unifiée autour d'une seule logique de décision et de verdict, la leçon couvre trois profils distincts (Mac, Linux, matériel modeste 4 Go / 2 cœurs). Lors de la rédaction, il faudra veiller à garder des paragraphes courts et des phrases complètes de niveau B1 pour tenir sous 800 mots sans retomber dans un style télégraphique.
- **Menu de mise à jour macOS avant Ventura 13** : aucune source lue dans `sources.yaml` ne prouve le libellé « Préférences Système » (la page `support.apple.com/fr-fr/102662` n'ayant pas pu être lue). Le plan prévoit donc un `TODO(vérifier)` explicite lors de la rédaction, sauf si une source Apple fr-fr sur macOS Monterey ou antérieur est ajoutée avant.
- **Libellé français de `Software Updater` sous Ubuntu Desktop** : la documentation officielle retenue (`ubuntu-doc-upgrade`) est en anglais ; `TODO(vérifier): libellé exact en français` devra apparaître dans la leçon si aucune page officielle Ubuntu en français n'est ajoutée.
- **Tailles exactes de téléchargement (mise à jour macOS et mise à niveau Ubuntu)** : `f40` indique « plusieurs gigaoctets » d'espace libre requis pour Ubuntu sans préciser le volume téléchargé, et `apple-maj-macos` n'indique aucune taille. Des `TODO(vérifier)` sont prévus sur ces tailles.
- **Libération d'espace sous d'autres bureaux Linux que GNOME** : seule l'aide officielle GNOME a été lue (`f31`, `f32`, `f34`, `f35`). Le plan prévoit un renvoi à la documentation de la distribution assorti d'un `TODO(vérifier)`.


## Rédaction — 2026-11-26

### Décisions
- **Structure en 4 sous-sections suivant `plan.yaml`** : 1. Sur Mac (sauvegarde Time Machine avec encadré `<Attention>`, libération de l'espace disque, mise à jour de macOS, Mac trop ancien), 2. Sous Linux (exigences VS Code, libération d'espace sous GNOME et autres bureaux, mise à niveau Ubuntu Desktop, Linux trop ancien), 3. Peu de RAM ou de cœurs (règles de la formation sans renvoi externe), 4. Ton verdict (revérification via `pc-pret` et passage à la leçon suivante).
- **Formulation sans ambiguïté sur la connexion et l'absence d'achat** : la formulation complète de la règle 13 sur la connexion qui n'utilise pas le forfait et sur le partage de connexion du téléphone est placée en tête de leçon ; pour chaque procédure de mise à jour, la formulation « sans utiliser ton forfait » évite l'ambiguïté de « hors forfait » (souvent compris comme un dépassement facturé). L'emprunt sans achat et la vérification que les copies s'ouvrent avant suppression sont rappelés à chaque étape concernée.
- **Respect strict des conditions des sources (règle 14)** : conservation de la compatibilité dans `f1`, du chemin `menu Apple → « À propos de ce Mac » → « Stockage »` dans `f17`, des conditions de durée (`selon ta connexion et ton PC`, `f36`) et de mise à niveau séquentielle (`LTS ou intermédiaire`, `f37`) sous Ubuntu, et retrait de toute mention non sourcée (comme présenter GNOME comme « le bureau d'Ubuntu »).
- **Définition immédiate des termes et outils** : Time Machine, GLIBC, LTS, Colab et Kaggle sont expliqués en quelques mots simples dès leur première apparition dans la leçon ; la règle pour un Mac ou un Linux trop ancien précise « utilise un autre ordinateur (proche, école ou autre PC sous Linux) » afin de ne jamais suggérer un achat ni l'installation de Linux sur un Mac.
- **Fil rouge, exemple et mini-exercice** : l'exemple suit Moussa à Bamako aidant Kadiatou (Mac Ventura 13 presque plein) et Oumar (Ubuntu 20.04, GNOME, 4 Go, 2 cœurs) ; le mini-exercice suit deux proches d'Awa à Bafoussam (Brice sous Ubuntu 18.04 à 4 Go / 2 cœurs / 15 Go libres, et Nadine sur Mac trop ancien) afin de couvrir les trois verdicts et le passage à la leçon suivante.
- **Transparence des incertitudes** : les cinq points non prouvés par les pages lues dans `sources.yaml` (libellé « Préférences Système » avant Ventura 13, taille de la mise à jour macOS, autres bureaux Linux que GNOME, taille exacte du téléchargement Ubuntu, libellé français de « Software Updater ») portent chacun un `TODO(vérifier)` directement dans la leçon.

### Écarté
- **Analogie de la moto du plan** : écartée afin de garder de la marge sur la longueur de la leçon au profit des consignes de sécurité (Time Machine, vérification des copies, secteur, redémarrage), des conditions des sources et des trois verdicts en phrases complètes.
- **Expression « hors forfait »** : écartée car elle désigne couramment un dépassement de forfait payant ; remplacée par « sans utiliser ton forfait » après la règle complète en tête de leçon.
- **Mention « bureau d'Ubuntu » pour GNOME** : écartée car aucune source de `sources.yaml` ne l'établit explicitement.
- **Sources de `sources.yaml` non mobilisées par `plan.yaml`** : `apple-time-machine-guide` et `apple-compat-macos-26` ne figurent pas dans les renvois, conformément à `faits_utilises`.

### Doutes
- **Menu de mise à jour macOS avant Ventura 13** : aucune page lue dans `sources.yaml` ne prouve le libellé « Préférences Système » ni son chemin exact ; signalé par `TODO(vérifier)` dans la leçon.
- **Tailles exactes de téléchargement (macOS et Ubuntu)** : `ubuntu-doc-upgrade` mentionne « plusieurs gigaoctets » d'espace libre requis (`f40`) sans volume téléchargé exact, et `apple-maj-macos` n'indique aucune taille ; les deux portent `TODO(vérifier)` dans la leçon.
- **Libellé français de « Software Updater »** : `ubuntu-doc-upgrade` est en anglais (`f43`) ; le libellé anglais est conservé avec `TODO(vérifier): nom français`.
- **Autres bureaux Linux que GNOME** : seule la documentation officielle GNOME a été lue ; le renvoi vers la documentation de la distribution porte `TODO(vérifier): autres bureaux`.
- **Densité de la leçon face à la limite de longueur** : la leçon rassemble trois profils (Mac, Linux, matériel modeste 4 Go / 2 cœurs) avec exemple et mini-exercice ; si la mesure du pilote dépasse la limite malgré la concision retenue, il faudra envisager de couper la notion plutôt que de passer au style télégraphique.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Fais les gros téléchargements avec une connexion… » | règle de la formation (règle 13) |
| « Le partage de connexion de ton téléphone… » | règle de la formation (règle 13) |
| « Avant une mise à jour, Apple conseille de sauvegarder ton Mac… » | f2 (`apple-maj-macos`) |
| « Utilise Time Machine (sauvegarde du Mac)… » | f7 (`apple-time-machine-support`) + règle de la formation (emprunt sans achat) |
| « Depuis macOS Ventura 13, ouvre « Réglages Système » → « Général » → « Time Machine »… » | f10, f11 (`apple-time-machine-support`) |
| « Réserve ce disque à Time Machine, car le Mac peut proposer de l'effacer. » | f9, f12 (`apple-time-machine-support`) |
| « Éjecte-le ou éteins le Mac avant de le débrancher… » | f14 (`apple-time-machine-support`) |
| « Fais d'abord vider un disque emprunté par son propriétaire. » | déduction de sécurité à partir de f12 + règle de la formation (sans achat) |
| « Dans « Général », ouvre « Stockage » (avant Ventura 13 : menu Apple… » | f17 (`apple-liberer-espace-mac`) |
| « Pour libérer 40 Go, déplace des fichiers sur un lecteur emprunté… » | règle de la formation (40 Go, sans achat) + f18 (`apple-liberer-espace-mac`) + règle de sécurité (vérifier les copies) |
| « Vide Téléchargements, supprime les apps inutiles et vide la corbeille… » | f19, f20, f21 (`apple-liberer-espace-mac`) |
| « Apple conseille la dernière version compatible (sécurité, stabilité, compatibilité). » | f1 (`apple-maj-macos`) |
| « Ouvre « Mise à jour logicielle » dans « Général » (avant Ventura 13, TODO(vérifier)… » | f3 (`apple-maj-macos`) + TODO(vérifier) avant Ventura 13 |
| « Sans utiliser ton forfait (TODO(vérifier): taille), clique sur le bouton proposé. » | f4 (`apple-maj-macos`) + règle de la formation (règle 13) + TODO(vérifier) taille |
| « Patiente sans veille ni couvercle fermé, même si le Mac redémarre… » | f5 (`apple-maj-macos`) |
| « VS Code suit les macOS protégés par Apple… » | f25 (`vscode-requirements`) |
| « En novembre 2026, la dernière est macOS 27 Golden Gate… » | f23 (`apple-compat-macos-27`) |
| « Si « Mise à jour logicielle » l'affiche à jour malgré une version non suivie… » | f6 (`apple-maj-macos`) |
| « Essaie les étapes 0 et 1, sans acheter de Mac ni installer Linux dessus. » | règle de la formation (`AGENTS.md` § 4.2 + cadrage) |
| « Si un outil bloque, utilise un autre ordinateur (proche, école ou autre PC sous Linux). » | règle de la formation (`AGENTS.md` § 4.2 + cadrage) |
| « VS Code prend en charge Ubuntu Desktop 20.04 ou Debian 10… » | f26, f28 (`vscode-requirements`) |
| « Sous GNOME, sauvegarde tes fichiers importants peu utilisés sur un support emprunté. » | f34 (`gnome-disk-capacity`) + règle de la formation (sans achat) |
| « Vérifie qu'ils s'ouvrent, puis efface-les avec l'inutile pour libérer 40 Go… » | f34, f35 (`gnome-disk-capacity`) + règle de la formation (40 Go) + règle de sécurité (vérifier les copies) |
| « Supprimer déplace dans la Corbeille ; fais un clic droit dessus… » | f31, f32 (`gnome-files-delete`) |
| « Sur un autre bureau, consulte ta distribution (TODO(vérifier)… » | TODO(vérifier) autres bureaux Linux |
| « Pour mettre Ubuntu à niveau, sauvegarde sur un support emprunté… » | f41 (`ubuntu-doc-upgrade`) + règle de la formation (sans achat) + règle de sécurité (vérifier les copies) |
| « Garde plusieurs gigaoctets libres, branche le PC sur secteur et mets-le à jour. » | f40, f39, f42 (`ubuntu-doc-upgrade`) |
| « Ouvre « Software Updater » (TODO(vérifier): nom français), lance la mise à niveau… » | f43, f44, f45 (`ubuntu-doc-upgrade`) + règle de la formation (règle 13) + TODO(vérifier) nom français et taille |
| « Interactive, elle dure jusqu'à une heure selon ta connexion et ton PC. » | f36 (`ubuntu-doc-upgrade`) |
| « Ubuntu passe d'une LTS (suivie longtemps) ou intermédiaire à la suivante… » | f37 (`ubuntu-doc-upgrade`) |
| « Ton Linux est trop ancien ? Applique la règle du Mac. » | règle de la formation (`AGENTS.md` § 4.2 + cadrage) |
| « Avec 4 Go de RAM, tu suis les étapes 0 et 1… » | règle de la formation (`AGENTS.md` § 4.2) |
| « Ensuite, 8 Go sont nécessaires. » | règle de la formation (`AGENTS.md` § 4.2) |
| « Utilise Colab ou Kaggle (services gratuits en ligne, compte requis)… » | règle de la formation (`AGENTS.md` § 4.2) |
| « Aucun achat n'est obligatoire. » | règle de la formation (`AGENTS.md` § 4.2) |
| « Deux cœurs sont acceptés (4 conseillés). » | règle de la formation (`AGENTS.md` § 4.2) |
| « Les étapes 0 et 1 tournent sans problème ; ensuite, les entraînements ralentissent… » | règle de la formation (`AGENTS.md` § 4.2) |
| « Refais « Vérifier que ton PC est prêt ». Passe ensuite à… » | règle de la formation (cadrage) |
| « Système compatible, 40 Go libres, 8 Go de RAM : prêt. » (et 2 autres verdicts) | règle de la formation (`AGENTS.md` § 4.2 + cadrage) |


## Correction relecture-1 — 2026-11-26

### Erratum sur la page Apple 102662 (bloquant 5)
- Le journal précédent indiquait par erreur que `https://support.apple.com/fr-fr/102662` n'avait pas été lue (timeout SSL). Vérification faite dans `pages.yaml` et `pages/02b41e75e5696a5e.txt`, la page a bien été lue par le pilote le 26 novembre 2026. Elle ne mentionne toutefois pas « Préférences Système » ni le chemin de mise à jour antérieur à macOS Ventura 13 : le `TODO(vérifier): chemin` reste donc nécessaire dans la leçon.

### Corrections apportées (point par point)
- **Portée et longueur (décision du pilote)** : la leçon se concentre sur la décision (seuils, verdicts) et les précautions contre les pertes (fichiers, forfait, coupure) ; les étapes détaillées de Time Machine, de la mise à jour macOS et de la mise à niveau Ubuntu renvoient par lien Markdown vers les pages officielles déjà lues (`apple-time-machine-support`, `apple-maj-macos`, `ubuntu-doc-upgrade`). Phrases complètes en français B1.
- **Bloquant 1 (seule copie sur support emprunté)** : ajout de la règle de la formation en tête (« Si tu empruntes un disque, garde une deuxième copie avant de le rendre (autre support ou proche) »), alignée dans l'exemple de Kadiatou et la solution de Brice.
- **Bloquant 2 (Time Machine)** : rétablissement de la condition `f8` (« au moins deux fois la capacité du Mac », une clé USB suffit rarement), maintien de `f12` (le Mac peut proposer d'effacer le disque ; son propriétaire vide d'abord ses fichiers) et ajout de la copie manuelle sur disque externe comme alternative simple valable sur toutes les versions.
- **Bloquant 3 (Linux trop ancien)** : seuil explicite (« Ubuntu 20.04, Debian 10 (ou plus récent) ») + ajout de Red Hat Enterprise Linux 8 et Fedora 36 (`f27`) ; retrait de GLIBC (Awa ne sait pas la lire et aucune page lue n'explique comment la vérifier) ; ordre clair (tenter d'abord la mise à niveau, puis si elle échoue appliquer le verdict « À tester ») ; retrait de « sans installer Linux dessus » côté Linux (conservé uniquement côté Mac).
- **Bloquant 4 (Mise à niveau Ubuntu)** : définition de « mise à niveau » face à « mise à jour » ; ajout du fait `f46` (répéter parfois de LTS en LTS depuis une ancienne version) et de `f38` (viser une LTS récente jusqu'à 26.04 LTS en octobre 2026) ; réserve sur Ubuntu 20.04 avec `TODO(vérifier): fin du support standard d'Ubuntu 20.04` ; conservation de « Software Updater » avec `TODO(vérifier): libellé français` ; alignement de Brice qui passe de LTS en LTS dans la solution.
- **Bloquant 5 (Vieux Mac avant Ventura 13)** : mention que la copie manuelle sur disque externe marche sur toute version, conservation du `TODO(vérifier): chemin` avant Ventura 13 pour la mise à jour, et erratum ci-dessus sur la page `102662`.
- **Majeur 6 (Cœurs vs RAM, `AGENTS.md` § 4.2)** : séparation claire entre 2 cœurs (tout le parcours, calculs lourds plus lents ensuite avec Colab ou Kaggle en option) et 4 Go de RAM (étapes 0 et 1, puis 8 Go nécessaires avec Colab/Kaggle ou ajout de RAM sans achat obligatoire) ; remplacement de « entraînements » par « calculs lourds (entraîner un modèle) » ; deux verdicts distincts dans la section 4.
- **Majeur 7 (Verdict « Pas prête » et « À tester »)** : ajout explicite du verdict **Pas prête** (moins de 40 Go libres → libérer encore de la place) et du verdict **À tester** (Mac bloqué ou Linux non mis à niveau → essayer les étapes 0 et 1, sinon changer d'ordinateur).
- **Majeur 8 (Versions macOS suivies)** : nomination explicite des trois versions en novembre 2026 (« macOS 27, Tahoe 26 et Sequoia 15 ») appuyée par `f25`, `f23`, `f48` et `f49` ; remplacement de « il n'est plus compatible » par « ton Mac ne peut pas aller plus loin » (`f6`) ; rétablissement de « Rechercher les mises à jour » (`f47`).
- **Majeur 9 (Exemple Kadiatou)** : Kadiatou (Ventura 13) passe explicitement à macOS Tahoe 26, accepté par son Mac.
- **Majeur 10 (Mise à jour macOS)** : ajout du mot de passe administrateur (`f50`), de l'écran vide et des redémarrages (`f5`), du branchement sur secteur, et distinction entre la fonction « Mise à jour de logiciels » et le panneau « Mise à jour logicielle » (`f3`).
- **Majeur 11 (40 Go)** : formulation systématique « jusqu'à avoir 40 Go libres en tout » / « jusqu'à 40 Go libres en tout ».
- **Majeur 12 (Tailles macOS et Ubuntu)** : règle de la formation sans renvoi (« Les mises à jour système font souvent plusieurs Go ») avec connexion sans forfait ; retrait des deux `TODO(vérifier)` de taille.
- **Majeur 13 (Autres distributions et bureaux)** : phrase claire sans `TODO(vérifier)` visible (« Sur une autre distribution ou un autre bureau, les menus changent : cherche la page d'aide officielle de ta distribution »).
- **Majeur 14 (Colab ou Kaggle)** : mention des « parties lourdes », « aucune voie n'est imposée » et « compte gratuit » (sans mentionner Google).
- **Majeur 15 (Recouvrement chapitre 2)** : renvoi explicite vers « Mettre à jour ton système avant d'installer » (chapitre 2) pour les mises à jour courantes.
- **Mineurs 16 à 20** : trier Téléchargements avant suppression ; avertissement `Maj+Suppr` sous GNOME (`f51`, `f52`) ; retrait de « interactive » et « intermédiaire » et définition simple de « LTS (suivie plusieurs années) » ; retrait des deux sources non citées (`apple-time-machine-guide`, `apple-compat-macos-26`) et de leurs faits (`f15`, `f16`, `f22`) de `sources.yaml` ; précision pour l'ajout de RAM (« demande au vendeur ou fabricant, sans achat obligatoire »).

### Décisions
- **Factorisation des précautions communes en tête** : la règle de connexion sans forfait (règle 13), le branchement sur secteur pour les mises à jour système de plusieurs Go (règle de la formation) et la deuxième copie sur support emprunté (bloquant 1) sont placés en introduction pour éviter de les répéter dans chaque section et garder la leçon sous la limite de longueur en phrases complètes.
- **Simplification de l'exemple (Kadiatou seule)** : Oumar faisait doublon avec Brice (déjà Ubuntu + 4 Go + 2 cœurs dans le mini-exercice) et présentait un cas Ubuntu 20.04 problématique vis-à-vis de la fin du support standard. Garder Kadiatou dans `<Exemple>` (Mac Ventura 13 -> Tahoe 26) et Brice + Nadine dans `<MiniExercice>` (Ubuntu 18.04 + 4 Go + 2 cœurs, et Mac bloqué) couvre les trois cas clés tout en respectant le budget de mots sans style télégraphique.
- **Ajout de faits vérifiés dans `sources.yaml`** : ajout de `f46` à `f52` à partir des pages déjà lues (`ubuntu-doc-upgrade`, `apple-maj-macos`, `gnome-files-delete`), avec citations exactes mot pour mot.

### Écarté
- **Mention de GLIBC 2.28** : retirée car Awa ne sait pas la lire et aucune page lue n'explique comment la vérifier ; les versions de distribution (`Ubuntu 20.04`, `Debian 10`, `RHEL 8`, `Fedora 36`) suffisent à décider.
- **Sources `apple-time-machine-guide` et `apple-compat-macos-26`** : retirées de `sources.yaml` (ainsi que `f15`, `f16`, `f22`), aucune n'étant la seule source d'un point demandé (`apple-time-machine-support` couvre Time Machine et `apple-maj-macos` liste macOS Tahoe 26 et Sequoia 15).
- **Cas d'Oumar dans `<Exemple>`** : écarté pour éviter la redondance avec Brice dans `<MiniExercice>` et permettre des phrases complètes sous la limite de longueur.

### Doutes
- **Chemin de mise à jour macOS avant Ventura 13** : aucune page lue (y compris `102662`) ne donne le nom du menu avant Ventura 13 ; signalé par `TODO(vérifier): chemin` dans la leçon.
- **Fin du support standard d'Ubuntu 20.04** : signalée par le relecteur (31 mai 2025) mais absente des pages lues ; signalée par `TODO(vérifier): fin du support standard d'Ubuntu 20.04` dans la leçon.
- **Libellé français de « Software Updater »** : aucune documentation officielle Ubuntu en français n'a été lue ; signalé par `TODO(vérifier): libellé français` dans la leçon.
- **Copie manuelle sur Mac et branchement sur secteur sur Mac** : ce sont des précautions pratiques / règles de la formation, sans renvoi vers les pages Apple qui ne les formulent pas ainsi.

### Table des affirmations (après correction relecture-1)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Les mises à jour système font souvent plusieurs Go : branche ton PC sur secteur. » | règle de la formation (point 12 + précaution de sécurité) |
| « Fais-les avec une connexion qui n'utilise pas ton forfait… » | règle de la formation (règle 13) |
| « Le partage de connexion de ton téléphone utilise ton forfait. » | règle de la formation (règle 13) |
| « Si tu empruntes un disque, garde une deuxième copie avant de le rendre… » | règle de la formation (bloquant 1) |
| « En novembre 2026, VS Code suit en général macOS 27, Tahoe 26 et Sequoia 15… » | f25 (`vscode-requirements`), f23 (`apple-compat-macos-27`), f48 et f49 (`apple-maj-macos`) |
| « Sauvegarde avant de mettre à jour : une copie manuelle sur disque externe… » | f2 (`apple-maj-macos`) + précaution pratique / règle de la formation (copie manuelle sur toute version) |
| « Time Machine exige au moins deux fois la capacité du Mac… » | f8 (`apple-time-machine-support`) + déduction évidente sur les clés USB |
| « Le Mac peut proposer d'effacer ce disque réservé à Time Machine… » | f9, f12 (`apple-time-machine-support`) + déduction de sécurité (propriétaire vide ses fichiers) |
| « Éjecte-le ou éteins le Mac avant de le débrancher… » | f14 (`apple-time-machine-support`) |
| « Pour avoir 40 Go libres en tout, déplace des fichiers… » | règle de la formation (40 Go, vérifier copies) + f18, f19 (`apple-liberer-espace-mac`) |
| « Supprime l'inutile et vide la corbeille… » | f19, f20, f21 (`apple-liberer-espace-mac`) |
| « Utilise « Mise à jour de logiciels » (panneau « Mise à jour logicielle » ; avant Ventura 13, TODO(vérifier)… » | f2, f3 (`apple-maj-macos`) + `TODO(vérifier)` avant Ventura 13 |
| « Saisis ton mot de passe administrateur et suis l'aide Apple… » | f50 (`apple-maj-macos`) |
| « S'il redémarre ou affiche un écran vide, ne l'éteins pas… » | f5 (`apple-maj-macos`) |
| « S'il semble à jour sur une ancienne version, clique sur « Rechercher les mises à jour ». » | f47 (`apple-maj-macos`) |
| « Sans résultat, ton Mac ne peut pas aller plus loin ; n'installe pas Linux dessus. » | f6 (`apple-maj-macos`) + règle de la formation (ne pas installer Linux sur Mac) |
| « VS Code accepte Ubuntu 20.04, Debian 10 (ou plus récent), Red Hat Enterprise Linux 8 et Fedora 36… » | f26, f27 (`vscode-requirements`) |
| « Sous Ubuntu, vise une version LTS (suivie plusieurs années) récente, jusqu'à 26.04 LTS… » | f37, f38 (`ubuntu-doc-upgrade`) |
| « En 20.04 : TODO(vérifier): fin du support standard d'Ubuntu 20.04. » | `TODO(vérifier)` (remarque relecteur sans page lue) |
| « Sur une autre distribution ou un autre bureau, les menus changent… » | règle de la formation (orientation vers la documentation officielle) |
| « Sous GNOME, sauvegarde l'important peu utilisé puis efface l'inutile jusqu'à avoir 40 Go libres… » | f34, f35 (`gnome-disk-capacity`) + règle de la formation (40 Go) |
| « Vide la Corbeille ; `Maj+Suppr` efface sans y passer… » | f31, f32, f51, f52 (`gnome-files-delete`) |
| « Une mise à jour corrige la version ; une mise à niveau en change. » | définition pédagogique (bloquant 4) |
| « Avant une mise à niveau Ubuntu, sauvegarde, garde plusieurs Go libres, branche sur secteur et mets à jour. » | f41, f40, f39, f42 (`ubuntu-doc-upgrade`) |
| « Ouvre « Software Updater » (TODO(vérifier): libellé français), suis l'aide Ubuntu et redémarre. » | f43, f44, f45 (`ubuntu-doc-upgrade`) + `TODO(vérifier)` libellé français |
| « Depuis une ancienne version, répète parfois de LTS en LTS… » | f37, f46 (`ubuntu-doc-upgrade`) |
| « Sur un Linux trop ancien, tente d'abord cette mise à niveau. » | règle de la formation (bloquant 3) |
| « Mises à jour courantes : vois « Mettre à jour ton système avant d'installer » (chapitre 2). » | organisation du module (`fiche.md`) |
| « Avec 4 Go de RAM, tu suis les étapes 0 et 1… » (tout le § 3) | règles de la formation (`AGENTS.md` § 4.2) |
| « Refais « Vérifier que ton PC est prêt »… » (tout le § 4) | règles de la formation (`AGENTS.md` § 4.2 + `fiche.md`) |

## Rédaction v2 — Claude, 30 novembre 2026 (format « leçon fournie »)

Réécriture complète (ancienne version dans `versions/v1/`). Environ 1 500 mots ; schéma `assets/autres-cas-schema.svg` (4 cas).

### Décisions

- Structure : problème (Kadiatou, Brice, Fanta) → principe « réparer ou contourner » (analogie du taxi-brousse) → deux règles communes (mise à jour / mise à niveau ; sauvegarder) → Mac → Linux → peu de RAM → peu de cœurs → revérifier → 2 exemples → 1 erreur (`Maj+Suppr`) → 2 mini-exercices.
- Verdicts alignés sur `pc-pret` (relecture 6) : moins de 4 Go ou un seul cœur → pas prêt, autre ordinateur ; Mac non suivi ou Linux non mis à niveau → essayer les étapes 0 et 1 (AGENTS.md § 4.2).
- **TODO levés** : chemin de mise à jour avant Ventura (Apple, macOS Monterey 12, f53, page lue aujourd'hui) ; fin du support standard d'Ubuntu 20.04 le 29 mai 2025 et cible 22.04 (annonce Canonical, f54, f55) ; « Software Updater » : la leçon garde le nom anglais de la page lue et dit de chercher « mise à jour » dans les Activités, sans affirmer de libellé français.
- Retirés : `apple-compat-macos-27` (f23, f24) et les sources non citées ; la liste des versions de macOS s'appuie sur la page Apple 108382 (f48, f49) et la règle de VS Code (f25).
- Time Machine en option seulement (disque de deux fois la capacité recommandé, risque d'effacement d'un disque emprunté) ; copie à la main en voie principale, comme pour Windows.

### Doutes

- « 4 Go ou moins de 4 Go » : AGENTS.md ne dit rien sous 4 Go ; la leçon conclut « pas prêt » (règle déduite, à confirmer par le mainteneur).

### Corrections après la relecture 2 (expert), 30 novembre 2026

Voir `audits/relecture-2-expert.md`. Nouvelles sources : Eclectic Light, notes de version d Ubuntu 26.04, FAQ Colab (f56-f59). Reste 1 TODO : règle sous 4 Go (mainteneur).
