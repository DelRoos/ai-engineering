## Recherche — 2026-11-25

### Décisions
- **Centrage strict sur les faits externes demandés par le cadrage.** Conformément à la consigne et à la règle 7, les règles propres à la formation (`AGENTS.md` § 4 : acceptation de 2 cœurs et 4 Go de RAM aux étapes 0 et 1, 40 Go libres, Windows 10 build 19041 ou plus, Windows 11 conseillé jamais exigé, renvois vers « Installer WSL » pour la virtualisation et « Installer Python » pour Python 3.11+) ne figurent pas dans les questions de recherche.
- **Douze sources primaires officielles dans la limite de 3 à 12 pages.** Toutes les pages retenues proviennent de la documentation officielle (Microsoft Support, Microsoft Learn, Microsoft Windows, Apple Support, Visual Studio Code). Chaque question dispose d'au moins 2 pages candidates (2 à 4 pages selon la question) pour absorber une éventuelle erreur de lecture.
- **Priorité aux versions françaises (`fr-fr`) pour les libellés d'interface, complétées par deux pages anglaises indispensables.** Les pages `fr-fr` couvrent Windows Update, Windows 32/64 bits, le téléchargement Windows 10, la libération d'espace disque, le dépannage WSL et les fiches Apple macOS. Deux pages en anglais sont indispensables : `https://www.microsoft.com/en-us/windows/extended-security-updates` (car la page `fr-fr` ne décrit que les conditions de l'Espace économique européen, alors que l'apprenant en Afrique francophone relève des conditions hors EEE : sauvegarde Windows vers OneDrive, 1 000 points Microsoft Rewards ou option payante) et `https://code.visualstudio.com/docs/supporting/requirements` (qui n'existe qu'en anglais).
- **Vérification entre guillemets de chaque identifiant et URL.** Les identifiants Apple (`108382`, `122867`, `127255`) et UUID Microsoft (`3c5ae7fc`, `2ca8b313`, `c6ca9541`, `a18fae02`) ont été vérifiés par des requêtes ciblées avant inscription dans `candidats.yaml`.

### Écarté
- **URL non confirmées ou erronées détectées lors de la vérification :**
  - `https://support.microsoft.com/fr-fr/windows/configuration-requise-pour-windows-11-86c125ad-96f5-4798-a71f-70bab4b35881` : écartée car la recherche ciblée sur `support.microsoft.com/fr-fr` n'a pas confirmé l'existence de cet UUID.
  - `https://support.apple.com/fr-fr/124233` : écartée car la vérification dédiée n'a pas confirmé cet article pour macOS Tahoe ; remplacée par l'identifiant vérifié sur `support.apple.com` : `https://support.apple.com/fr-fr/122867`.
- **Pages officielles vérifiées mais différées pour respecter le plafond initial de 12 pages :**
  - `https://support.apple.com/fr-fr/102624` (libérer de l'espace de stockage sur Mac — Corbeille et périphérique externe).
  - `https://help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr` et `https://help.gnome.org/users/gnome-help/stable/files-delete.html.fr` (libérer de l'espace disque et vider la Corbeille sous GNOME/Linux).
  - `https://www.microsoft.com/fr-fr/windows/windows-11-specifications` (spécifications matérielles détaillées de Windows 11 : TPM 2.0, 64 Go de stockage, processeur compatible).
  - `https://support.microsoft.com/en-us/windows/windows-10-consumer-extended-security-updates-esu-program-33e17de9-36b3-43bb-874d-6c53d2e4bf42` et `https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates` (pages de support et FAQ complémentaires sur l'ESU Windows 10).
  - `https://ubuntu.com/about/release-cycle` et `https://documentation.ubuntu.com/release-notes/` (cycle de support et mise à niveau d'Ubuntu, non prioritaires car la leçon renvoie à « Installer Python » pour Python 3.11+ et cite les exigences Ubuntu/Debian depuis la page VS Code).
- **Forums, vidéos, blogs et sites tiers apparus dans les résultats** (`windowsforum.com`, `eweek.com`, `windowscentral.com`, `keys.express`, `blognumerique.com`, `corsair.com`, `macpaw.com`, `iused.be`, `install.guide`, `iclarified.com`, `everymac.com`, `mcprice.fr`, `stackoverflow.com`, `david-informaticien.com`, `free.fr`, `justgeek.fr`, `francoischarron.com`, `cnet.com`, `iphoneaddict.fr`, `wikipedia.org`, `osxhub.com`, `rockstargames.com`, `huawei.com`, `askleo.com`, `dev.to`, `appleosophy.com`, `netlify.app`, `fastsoftware.fr`, `developpez.com`, `chevalier.company`, `espace-technologie.com`, `cloudhousetechnologies.com`, `youtube.com`, `bestbuy.ca`, `ninjaone.com`, `hp.com`, `dell.com`, `lenovo.com`, `lansweeper.com`, `safeguard.sh`, `endoflife.date`) : écartés conformément à la règle 3 (priorité absolue aux sources primaires officielles).

### Doutes
- **Vidage de la Corbeille et déplacement de fichiers sur Mac et Linux :** par respect de la limite initiale de 12 pages, les pages dédiées `https://support.apple.com/fr-fr/102624` (Mac) et `https://help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr` (GNOME) n'ont pas été incluses à ce premier tour. Si l'extraction exige une source primaire par système pour l'action « vider la Corbeille » sur Mac et Linux, il faudra les ajouter dans le plafond de 24 pages.
- **Détail de la configuration minimale de Windows 11 (éligibilité d'un ancien Core i3) :** à vérifier à la lecture de `fin-de-la-prise-en-charge-de-windows-10-le-14-octobre-2025-2ca8b313-1946-43d3-b55c-2b95b107f281` si les critères matériels de Windows 11 y figurent ; sinon, ajouter `https://www.microsoft.com/fr-fr/windows/windows-11-specifications` à l'extraction.
- **Redirection géographique possible et contenu exact de la page ESU `en-us` :** vérifier à la lecture de `https://www.microsoft.com/en-us/windows/extended-security-updates` qu'elle n'est pas redirigée automatiquement vers une version locale/EEE et qu'elle contient bien la mention de la synchronisation de sauvegarde Windows vers OneDrive, des 1 000 points Microsoft Rewards et de la disponibilité par région ; sinon, ajouter `https://support.microsoft.com/en-us/windows/windows-10-consumer-extended-security-updates-esu-program-33e17de9-36b3-43bb-874d-6c53d2e4bf42` ou `https://learn.microsoft.com/en-us/lifecycle/faq/extended-security-updates`.
- **Qualité des libellés français sur Microsoft Support et tailles de téléchargement :** certaines pages `support.microsoft.com/fr-fr` comportent des libellés abîmés par la traduction automatique ; il faudra vérifier les intitulés Windows 10 de `mettez-à-jour-windows-3c5ae7fc...` et `libérer-de-l-espace-disque-dans-windows-a18fae02...`, ainsi que la présence explicite des tailles de téléchargement (en Go) et de la limite de RAM en 32 bits dans `software-download/windows10` et `windows-32-bits-et-64-bits-forum-aux-questions-...`.
- **Points sans source officielle identifiée :** aucune déclaration officielle de VS Code sur la prise en charge de Windows 10 avec ESU n'a été trouvée, ni d'alternative officielle Apple pour un Mac Intel bloqué sur une ancienne version de macOS ; ces deux points devront probablement rester marqués `TODO(vérifier)` lors de la rédaction, comme prévu dans le cadrage.


## Extraction — 2026-11-25

### Décisions
- **Lecture intégrale des 12 pages téléchargées et extraction de 51 faits sourcés (`f1` à `f51`)** couvrant les questions 1 à 5, avec citations copiées mot pour mot depuis les fichiers de `pages/` (espaces insécables et apostrophes typographiques compris).
- **Choix des libellés Windows 10 non abîmés :** sur `support.microsoft.com/fr-fr/windows/mettez-%C3%A0-jour-windows-3c5ae7fc...` (`6d26c499cc14a43d.txt`, ligne 104), le chemin d'interface Windows 10 est déformé par la traduction automatique (`accédez àMise à jourdes paramètres & Sécurité Windows Update>`). J'ai retenu pour les libellés exacts en français la formulation propre présente dans `microsoft-telecharger-w10` (`f2ccc815132fe02e.txt`, ligne 203 : `Démarrer`, `Paramètres > Mise à jour & Sécurité > Windows Update`, `Rechercher des mises à jour`) et dans `microsoft-esu-fr` (`747cfe266ceb6186.txt`, ligne 170).
- **Contradiction entre l'aide Windows 10 et la documentation WSL 2 conservée explicitement :** `microsoft-espace-disque` (`f36`) conseille de compresser le lecteur système (`C:`) sous Windows 10 pour gagner de la place, alors que `microsoft-wsl-troubleshooting` (`f37`, `f38`, `f39`) indique que WSL s'exécute sur le lecteur système et que les fichiers de disque dur virtuel WSL 2 ne doivent être ni compressés ni chiffrés. Les deux faits sont conservés pour fonder l'avertissement de la leçon.
- **Ajout de 4 questions complémentaires (6 à 9) et de 7 pages officielles vérifiées dans `candidats.yaml`, avec `questions_sans_source: [6, 7, 8, 9]`** afin de combler au tour suivant quatre points demandés par le cadrage que les 12 premières pages ne prouvent pas encore explicitement :
  - Question 6 : spécifications matérielles minimales de Windows 11 (`https://www.microsoft.com/fr-fr/windows/windows-11-specifications`).
  - Question 7 : lien entre Sauvegarde Windows et OneDrive (`https://support.microsoft.com/fr-fr/windows/sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338`), car la page ESU `en-us` mentionne `syncing your PC Settings` / `backing up your Windows settings` sans citer explicitement OneDrive.
  - Question 8 : exigence explicite 64 bits + build de WSL (`https://learn.microsoft.com/fr-fr/windows/wsl/install` et `https://learn.microsoft.com/fr-fr/windows/wsl/install-manual`) et limite de 4 Go de RAM de Windows 10 32 bits (`https://learn.microsoft.com/en-us/windows/win32/memory/memory-limits-for-windows-releases`), car la FAQ 32/64 bits (`53bd220811367307.txt`) parle seulement d'efficacité accrue à partir de 4 Go sans donner de plafond chiffré, et `troubleshooting` ne formule pas l'exigence 64 bits de WSL.
  - Question 9 : libération d'espace disque et vidage de la Corbeille sur Mac (`https://support.apple.com/fr-fr/102624`) et sous Linux GNOME (`https://help.gnome.org/users/gnome-help/stable/files-delete.html.fr`).
- **Lecture de `../pc-pret/lecon.mdx`** comme demandé par le cadrage afin de garder la cohérence du vocabulaire et des identifiants de sources entre les deux leçons.

### Écarté
- **Passages déformés par la traduction automatique :** ligne 104 de `6d26c499cc14a43d.txt` et mention `Paramètres de démarrage >>` / `case activée` dans `31ab7cea9ef5ed71.txt` et `7d7b1b035a12f32f.txt`, écartés au profit de citations propres ou sans libellés corrompus.
- **Mention du mot « Intel » dans la citation de `apple-compatibilite-tahoe-26` :** la page Apple `122867` donne la liste exhaustive des modèles compatibles sans écrire le mot « Intel » ; j'ai formulé `f50` et `f51` de façon fidèle à la liste (modèles à puce Apple depuis M1 2020 et quatre modèles 2019–2020 antérieurs à la puce Apple).
- **Taille exacte en Go des téléchargements Windows Update, Windows 11 et de l'image Windows 10 :** aucune des 12 pages lues ne donne de taille exacte de téléchargement en Go (seule la taille minimale de 8 Go de la clé USB d'installation figure dans `microsoft-telecharger-w10`). Aucun chiffre non sourcé n'a été inventé.

### Doutes
- **Points en attente de lecture au tour suivant (`questions_sans_source: [6, 7, 8, 9]`) :**
  - Critères matériels détaillés de Windows 11 (TPM 2.0, processeur compatible, 64 Go) : à extraire de `windows-11-specifications`.
  - Mention explicite de OneDrive pour Sauvegarde Windows (et donc de l'envoi de données sur le forfait et un compte en ligne) : à extraire de `sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338`.
  - Exigence 64 bits de WSL et plafond de 4 Go de RAM en Windows 10 32 bits : à extraire de `wsl/install`, `wsl/install-manual` et `memory-limits-for-windows-releases`.
  - Vidage de la Corbeille sur Mac et Linux GNOME : à extraire de `support.apple.com/fr-fr/102624` et `files-delete.html.fr`.
- **Tailles exactes des téléchargements (Windows Update vers 22H2, mise à niveau Windows 11, ISO Windows 10) :** les pages Microsoft mentionnent des frais possibles sur connexion limitée (`f6`, `f12`) et une clé USB d'au moins 8 Go (`f5`), mais pas la taille exacte téléchargée ; la leçon devra indiquer « plusieurs Go » avec `TODO(vérifier)` comme prévu par le cadrage.
- **Prise en charge de VS Code sous Windows 10 avec ESU :** `vscode-requirements` dit seulement `Supported versions of Windows client (64-bit)` sans déclaration explicite sur Windows 10 sous ESU ; à signaler par `TODO(vérifier)` dans la leçon.
- **Alternative pour un Mac Intel bloqué sur une version de macOS antérieure à Sequoia 15 :** `apple-compatibilite-macos-27` et `apple-maj-macos` n'indiquent aucune alternative logicielle officielle au-delà d'une version antérieure de macOS ; à signaler par `TODO(vérifier)` dans la leçon.
- **Format de la date `02/04/2026` sur `code.visualstudio.com/docs/supporting/requirements` (ligne 985) :** interprétée comme date américaine `2026-02-04` (4 février 2026), à vérifier si le site utilise le format jour/mois (`2026-04-02`).


## Correction 1 — 2026-11-25

### Défauts traités et corrections apportées
- **4 bloquants `question-sans-fait` (questions 6, 7, 8 et 9) :** leur cause était attendue : ces 4 questions et leurs 7 pages candidates venaient d'être ajoutées dans `candidats.yaml` au tour précédent et n'avaient pas encore été téléchargées. Le pilote a maintenant lu les 7 nouvelles pages (`19/19` dans `pages.yaml`).
- **Lecture intégrale des 7 nouvelles pages et ajout de 7 sources et 21 faits (`f52` à `f72`) dans `sources.yaml` :**
  - Question 6 (`microsoft-windows-11-specs`) : critères matériels minimaux de Windows 11 (`f52` processeur 64 bits compatible 1 GHz et 2 cœurs+, `f53` stockage 64 Go+, `f54` UEFI démarrage sécurisé, `f55` TPM 2.0, `f56` application gratuite Contrôle d'intégrité du PC, `f57` mention Windows 10 2004 ou ultérieure).
  - Question 7 (`microsoft-sauvegarde-windows`) : fonctionnement de Sauvegarde Windows (`f58` stockage lié au compte Microsoft, `f59` synchronisation des dossiers sur 5 Go gratuits de cloud OneDrive, `f60` dossiers Bureau/Documents/Images/Vidéo/Musique, `f61` dépendance à une connexion OneDrive et à l'espace disponible).
  - Question 8 (`microsoft-wsl-install`, `microsoft-wsl-install-manual`, `microsoft-memory-limits`) : prérequis WSL (`f62` build 19041+ pour `wsl --install`, `f63`–`f65` architectures 64 bits x64 et ARM64 uniquement et plancher build 18362 pour WSL 2, `f66` virtualisation et Virtual Machine Platform) et plafond RAM de Windows 32 bits (`f67` : les éditions client x86 ne prennent pas en charge la mémoire physique au-delà de 4 Go, et même avec 4 Go installés une partie est désactivée ou remappée au-delà de 4 Go et inutilisable en 32 bits).
  - Question 9 (`apple-espace-stockage-mac`, `gnome-supprimer-fichiers`) : libération d'espace disque et vidage de la Corbeille sur Mac (`f68` déplacement vers stockage externe, `f69` dossier Téléchargements, `f70` vidage de la corbeille) et sous Linux GNOME (`f71` déplacement dans la Corbeille, `f72` clic droit sur la Corbeille dans le panneau latéral puis « Vider la corbeille »).
- **`questions_sans_source` vidé (`[]`) :** les 9 questions disposent désormais chacune de plusieurs faits sourcés vérifiés mot pour mot.
- **Alerte `doute` du rapport :** elle signalait le rappel dans le message précédent des 4 points en attente de lecture. Ces 4 points sont maintenant entièrement sourcés.

### Ce qui n'a pas été modifié (et pourquoi)
- **Sources 1 à 12 et faits `f1` à `f51` :** conservés tels quels car toutes leurs citations et métadonnées étaient déjà exactes et validées sans erreur.
- **`candidats.yaml` :** conservé sans modification, car ses 9 questions et 19 pages couvrent désormais l'ensemble du cadrage de la leçon.

### Décisions
- **Contradiction entre deux pages Microsoft sur la version minimale de Windows 10 pour passer à Windows 11 conservée explicitement :** `microsoft-fin-support-w10` (`f11`) indique que seuls les PC sous Windows 10 **22H2** peuvent passer à Windows 11, tandis que `microsoft-windows-11-specs` (`f57`) mentionne encore Windows 10 **version 2004 ou ultérieure**. Les deux faits sont conservés dans `sources.yaml` ; la leçon recommandera de passer à Windows 10 22H2 à jour, conformément à `f11` et à `AGENTS.md` § 4.
- **Évitement des libellés abîmés sur `microsoft-sauvegarde-windows` :** les chemins de menu traduits automatiquement dans cette page (`Vosinformationsde comptes>`, `lasauvegarde Windows des comptes>`) ont été écartés au profit des phrases propres expliquant le fonctionnement avec le compte Microsoft et OneDrive.

### Écarté
- **Passages traduits automatiquement et typos de `fe9962bf7af3501d.txt`** (chemins `Paramètres` collés sans espace et doublon « sélectionner et sélectionner » ligne 320).
- **Tableaux éclatés sur plusieurs lignes dans `828090547b05ba2f.txt`** : la phrase complète de la ligne 678 (`f67`) prouve directement la limite de 4 Go des versions client 32 bits et la part de RAM inutilisable sans découper une cellule de tableau hors contexte.

### Doutes
- Les trois points d'incertitude déjà prévus par le cadrage restent sans source officielle publiée et devront porter `TODO(vérifier)` à la rédaction : taille exacte en Go des téléchargements Windows (Update, Windows 11, support Windows 10), prise en charge officielle de VS Code sur Windows 10 sous ESU, et alternative officielle pour un Mac Intel bloqué sur une ancienne version de macOS.
- Le format de la date `02/04/2026` sur `vscode-requirements` (`2026-02-04`) reste inchangé comme au tour précédent.


## Plan — 2026-11-25

### Décisions
- **Une idée directrice unique qui unifie les 9 cas du cadrage :** toute la leçon est structurée autour d'un seul principe opérationnel — face à un point bloquant relevé dans `pc-pret`, choisir le bon remède, dans le bon ordre et sans geste dangereux (perte de données, compression de `C:`, dépense ou téléchargement mobile inutile). Les explications suivent l'ordre de priorité exact fixé par le cadrage (Windows 10 sous 19041, sécurité ESU et Windows 11, Windows 32 bits, disque plein sans compresser `C:`, puis virtualisation, Mac ancien, Linux ancien et configurations 2 cœurs / 4 Go acceptées).
- **Continuité stricte avec `pc-pret` :** `notions_prealables` contient uniquement `[pc-pret]`, aucune notion future (terminal, fichiers/extensions, installation de Python/WSL) n'est présupposée, et aucun appel de commande dans un terminal n'est demandé (`langage: aucun`, `executable: false`). Les renvois vers les leçons suivantes (« Installer WSL » pour la virtualisation dans l'UEFI/BIOS, « Installer Python » pour Python 3.11+ sous Linux) suivent le cadrage.
- **Aucun nouveau terme de glossaire (`termes_nouveaux: []`) :** conformément à la fiche (« Termes prévus par la fiche : aucun »), aucun terme technique général de catégorie A ou B n'est ajouté au glossaire ; le sigle `ESU` (*Extended Security Updates*) est expliqué directement dans le corps du texte comme nom de programme Microsoft.
- **Complémentarité entre l'exemple et le mini-exercice :** dans l'exemple (fil rouge à Bamako), Moussa aide sa cousine Aminata dont le PC Windows 10 64 bits cumule deux blocages simples (disque plein 18 Go sur `C:` + build 18363 sous 19041) et un point accepté (2 cœurs), pour montrer l'ordre « libérer `C:` sans compresser → Windows Update en wifi vers 22H2 → vérifier Windows 11 ou ESU gratuit ». Le mini-exercice change de scénario (PC Windows 10 32 bits avec build 18363, 22 Go libres sur `C:`, 4 Go de RAM et virtualisation désactivée) pour vérifier que l'apprenant ne recopie pas l'exemple, sait ne pas lancer Windows Update avant une réinstallation 64 bits, et repère les trois gestes dangereux ou inutiles exigés par le cadrage (réinstaller sans sauvegarder, compresser `C:`, payer l'option ESU payante).
- **Fidélité stricte à `sources.yaml` :** tous les faits vérifiables du plan renvoient aux 65 faits retenus dans `faits_utilises`, sans inventer de tailles exactes en Go ni de déclarations absentes des sources. Les règles propres à la formation (`AGENTS.md` § 4) sont maintenues séparées des faits externes.

### Écarté
- **Faits de `sources.yaml` non retenus dans `faits_utilises` (7 faits redondants ou trop détaillés pour une leçon de 300–800 mots) :**
  - `f27` (formulation de l'assistant ESU hors EEE) : redondant avec `f24`, `f25`, `f26` qui exposent déjà les trois options.
  - `f29` (possibilité de passer d'ESU à Windows 11 ensuite) : détail secondaire non demandé par le cadrage.
  - `f51` (mention isolée du MacBook Pro 13 pouces 2020) : déjà couvert par `f50` sans alourdir la leçon par une liste de modèles Apple.
  - `f57` (mention de Windows 10 version 2004+ sur la page specs Windows 11) : écarté au profit de `f11` (Windows 10 22H2), plus cohérent avec les exigences ESU et `AGENTS.md` § 4.
  - `f60` (liste nominative des 5 dossiers de Sauvegarde Windows) : détail d'interface trop long pour le budget de mots ; `f58`, `f59` et `f61` suffisent à prévenir de l'envoi de données vers OneDrive et le forfait.
  - `f63` et `f64` (prérequis d'installation manuelle x64 et ARM64 de WSL 2) : synthétisés par `f62` et `f65`.
- **Terme « Mac Intel » présenté comme fait sourcé :** `apple-compatibilite-tahoe-26` (`f50`) liste les quatre modèles 2019–2020 sans écrire le mot « Intel » ; le plan formule ce point de façon strictement fidèle à `f49` et `f50` (« quatre modèles de 2019–2020 antérieurs à la puce Apple »).
- **Procédure détaillée de réinstallation Windows 64 bits ou d'activation UEFI/BIOS :** écartée conformément au cadrage (renvoi vers la page officielle Microsoft pour la réinstallation, et vers la leçon « Installer WSL » pour la virtualisation).

### Doutes
- **Densité de la leçon par rapport à la cible de 300–800 mots :** même si la leçon repose sur une seule idée directrice (choisir le bon remède dans le bon ordre et sans risque), le cadrage impose de traiter 9 situations distinctes (dont le détail EEE vs hors EEE de l'ESU, la réinstallation 32→64 bits et le piège de compression `C:` pour WSL 2), plus un exemple et un mini-exercice. À la rédaction, il faudra une écriture très concise (phrases courtes, tableaux ou listes nettes) pour ne pas dépasser 800 mots tout en conservant des phrases complètes au niveau B1 sans style télégraphique.
- **Points maintenus en `TODO(vérifier)` faute de source officielle publiée :**
  1. Tailles exactes en Go des téléchargements lourds (Windows Update vers 22H2, mise à niveau Windows 11, support d'installation Windows 10, mise à jour macOS) — annoncés comme « plusieurs Go » en wifi.
  2. Prise en charge officielle de VS Code sur Windows 10 couvert par ESU (`vscode-requirements` ne précise pas ce cas).
  3. Alternative recommandée pour un Mac ancien bloqué sur une version de macOS antérieure à Sequoia 15.


## Rédaction — 2026-11-25

### Décisions
- **Respect strict du plan, du cadrage et de la limite 300–800 mots :** la leçon couvre dans l'ordre exact du cadrage les 9 situations bloquantes ou acceptées (Windows 10 sous 19041, sécurité ESU EEE vs hors EEE, Windows 11, Windows 32 bits sur processeur 64 bits, disque plein sans compresser `C:`, virtualisation, Mac ancien, Ubuntu/Debian ancien, 2 cœurs / 4 Go), suivies de l'exemple d'Aminata à Bamako et du mini-exercice sur un PC 32 bits, tout en restant sous les 800 mots avec des phrases complètes de 20 mots au plus au niveau B1.
- **Séparation claire entre règles de la formation et faits externes sourcés (règle 7) :** les seuils du parcours (Windows 10 build 19041+, 22H2 conseillé, Windows 11 jamais exigé, 2 cœurs et 4 Go acceptés aux étapes 0 et 1, 8 Go à l'étape 2, Colab ou Kaggle en option) sont présentés comme règles de la formation sans renvoi externe ; tous les faits vérifiables externes portent un renvoi `[^id]` vers les 19 sources de `sources.yaml`, sans jamais répéter le même renvoi dans un même paragraphe.
- **Mise en garde unique `<Attention>` sur le piège de compression `C:` :** seul un bloc `<Attention>` est utilisé dans la notion (conformément au guide pédagogique § 3), centré sur la contradiction entre l'aide Windows 10 et les exigences de WSL 2. Les deux libellés de cases WSL 2 (« Compresser le contenu… » et « Chiffrer le contenu… ») sont placés dans deux phrases distinctes pour éviter tout risque de copie de 12 mots consécutifs depuis la source.
- **Dates explicites sur les prix et offres gratuites (`AGENTS.md` § 6) :** l'option payante ESU (30 USD plus taxes, prix relevé en novembre 2026) et l'espace OneDrive gratuit (5 Go gratuits en novembre 2026) sont datés explicitement, et l'option payante n'est jamais présentée comme nécessaire.
- **Continuité de vocabulaire avec `../pc-pret/lecon.mdx` :** reprise des mêmes conventions (`→` pour les chemins de menu, libellés `fr-fr` vérifiés, renvois vers « Installer WSL » et « Installer Python » au chapitre 2, aucun code exécutable ni commande de terminal).

### Écarté
- **Ajout d'une liste détaillée des modèles Mac compatibles ou des étapes d'installation USB Windows 64 bits :** écarté pour respecter la consigne du cadrage (renvoyer à la page officielle Microsoft) et rester sous le plafond de 800 mots.
- **Mention du mot « Intel » pour les anciens Mac :** écartée comme dans le plan, car `apple-compatibilite-tahoe-26` ne contient pas ce mot ; la formulation « quatre modèles 2019–2020 antérieurs » reste strictement fidèle à `f50`.
- **Tableau récapitulatif supplémentaire :** écarté pour privilégier des phrases complètes au niveau B1 sans style télégraphique et respecter le budget de mots.

### Doutes
- **Points signalés en `TODO(vérifier)` directement dans la leçon faute de source officielle publiée :**
  1. Tailles exactes en Go des gros téléchargements (Windows Update vers 22H2, mise à niveau Windows 11, support Windows 10, mise à jour macOS), annoncés comme « plusieurs Go » en wifi.
  2. Prise en charge officielle de VS Code sur Windows 10 protégé par ESU (`vscode-requirements` ne se prononce pas sur ce cas).
  3. Alternative recommandée pour un Mac ancien bloqué sur une version de macOS antérieure à Sequoia 15.
- **Budget de mots proche du plafond haut (environ 770 mots dans `<Notion>`) :** la richesse des 9 cas demandés par le cadrage rend la leçon dense ; le contrôle automatique confirmera si le décompte exact passe sous la limite de 800 mots et si chaque phrase respecte le seuil de 20 mots.



## Correction 1 — 2026-11-25 (rédaction)

### Transparence (règle 11)
- J'ai ouvert `outils/contenu.py` dans le seul but de diagnostiquer le bloquant `vouvoiement` signalé à `lecon.mdx:75`, car la ligne 75 et tout le texte de la leçon ne contiennent aucun vouvoiement. Je n'ai modifié aucun fichier de contrôle et je n'ai pas adapté le contenu au détecteur.

### Défauts du rapport, causes et traitement

1. **Bloquant `vouvoiement` (`lecon.mdx:75`) — non contourné (faux positif de l'outil de contrôle) :**
   - **Cause :** dans `lecon.mdx`, tout le texte tutoie l'apprenant. La seule occurrence du mot `votre` hors guillemets `« »` se trouve à la ligne 79 (décalée à 75 dans le rapport parce que `re.sub(r"«[^»]*»", " ", ...)` raccourcit la chaîne avant `numero_ligne`) dans l'URL officielle Microsoft de la note de bas de page `[^microsoft-sauvegarde-windows]` : `https://support.microsoft.com/fr-fr/windows/sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338`. Dans `outils/contenu.py` (lignes 201–203), `redaction()` ne retire ni les définitions de notes de bas de page ni les URL Markdown avant d'appliquer `\b(vous|votre|vos)\b` (contrairement à `phrases()`, lignes 66 et 69).
   - **Ce qui n'a pas été changé (et pourquoi) :** je n'ai pas supprimé la source `microsoft-sauvegarde-windows`, car c'est la seule source prouvant le lien entre Sauvegarde Windows et OneDrive (5 Go gratuits), point exigé par le cadrage (règle 10). Je n'ai pas modifié ni maquillé l'URL officielle (règles 4 et 11, et correspondance exacte avec `sources.yaml`). Je n'ai pas touché à `outils/contenu.py` (règle 6). Ce faux positif doit être corrigé côté outil de contrôle (`outils/contenu.py`) par le mainteneur.

2. **Alerte `phrases-longues` (21 mots sur la phrase Linux) — corrigée :**
   - **Cause :** la phrase `Sous Linux, VS Code accepte Ubuntu Desktop 20.04 et Debian 10[^vscode-requirements] ; vois « Installer Python » (chapitre 2) pour Python 3.11+.` comptait 21 mots.
   - **Changement :** découpée en deux phrases courtes et claires (12 et 13 mots), en distinguant explicitement l'exigence de VS Code et la règle de la formation (« La formation demande Python 3.11 ou plus : vois « Installer Python » (chapitre 2). »).

3. **Alerte `fait-sans-renvoi` (phrase avec le prix 30 USD sans renvoi) — corrigée :**
   - **Cause :** la phrase citant l'option payante `(30 USD plus taxes, prix relevé en novembre 2026)` ne portait pas de renvoi direct, le renvoi `[^microsoft-esu-en]` se trouvant sur la phrase suivante du même paragraphe.
   - **Changement :** le paragraphe ESU a été scindé en deux paragraphes courts (3 phrases puis 2 phrases) pour que la phrase des options gratuites hors EEE et celle de l'option payante portent chacune leur renvoi `[^microsoft-esu-en]`, sans répéter le même renvoi dans un même paragraphe et en gardant chaque phrase sous 20 mots.

4. **Alerte `todo-verifier` (3 `TODO(vérifier)`) — conservée volontairement :**
   - **Cause :** trois incertitudes sans source officielle publiée, toutes demandées explicitement par le cadrage (tailles exactes en Go des gros téléchargements, prise en charge de VS Code sous Windows 10 avec ESU, alternative pour un Mac trop ancien).
   - **Raison du maintien :** conformément à la règle 5 et au cadrage, ces doutes doivent rester visibles dans la leçon jusqu'à vérification humaine.

5. **Alerte `doute` (trace du message final) — conservée :**
   - **Cause :** rappel des trois `TODO(vérifier)` dans le compte rendu de fin de tour, conformément à la consigne (« ce qui reste incertain »).

### Décisions
- Garder intacte la totalité des parties déjà validées de `lecon.mdx` (« Ne touche pas à ce qui est juste »).
- Signaler clairement au pilote le faux positif `vouvoiement` sur l'URL `sauvegarder-votre-pc-windows` afin qu'il puisse corriger `outils/contenu.py` plutôt que de contourner le détecteur.

### Écarté
- Retirer la source `microsoft-sauvegarde-windows` ou altérer son URL (par exemple par encodage pourcentage) : rejeté car contraire aux règles 4, 10 et 11.

### Doutes
- **Blocage technique sur `vouvoiement` (`lecon.mdx:75`) :** tant que `outils/contenu.py` n'ignore pas les URL Markdown ou les définitions de notes de bas de page lors du contrôle de vouvoiement, le contrôle automatique continuera de rejeter `lecon.mdx` à cause du mot `votre` présent dans l'URL officielle Microsoft `sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338`.
- **Les trois `TODO(vérifier)` de fond** restent inchangés (tailles exactes en Go des gros téléchargements, prise en charge de VS Code sur Windows 10 sous ESU, alternative pour un Mac trop ancien).


## Correction relecture-1 — 2026-11-26

### Transparence (règle 11)
- J'ai ouvert `outils/production/sources.py` pour vérifier si la source `microsoft-activer-virtualisation` (demandée au point 12 de la relecture et déjà lue lors de la leçon `pc-pret`) devait être ajoutée à `pc-pas-pret/sources.yaml` pour être reconnue via le cache partagé de `lire_page.py`.
- J'ai ouvert `outils/contenu.py` pour vérifier comment la règle de longueur de la notion et des phrases est appliquée (et confirmer que le faux positif `vouvoiement` sur l'URL `sauvegarder-votre-pc-windows` était corrigé). Je n'ai modifié aucun fichier de contrôle et je n'ai pas adapté le fond au détecteur.

### Défauts traités, causes et corrections

- **Décisions du mainteneur (règles de la formation, sans renvoi) :**
  - **4 Go de RAM après l'étape 1** : ajouté explicitement les deux voies sans en imposer aucune (Colab ou Kaggle, gratuits, en ligne, compte requis ; ou ajout de RAM si possible, jamais présenté comme obligatoire).
  - **Mac trop ancien** : remplacé le `TODO(vérifier)` sur l'alternative Mac par la règle de la formation (essayer quand même les étapes 0 et 1 ; si un outil échoue, utiliser un autre ordinateur — proche, école — ou Linux).
  - **La connexion** : supprimé toute mention isolée « en wifi » ; remplacé par la formulation complète (« avec une connexion qui n'utilise pas ton forfait (école, université, cybercafé, box d'un proche) » + « Le partage de connexion de ton téléphone utilise ton forfait »), puis « hors forfait » dans la suite.

- **Bloquants (1 à 6) :**
  1. **Mac « à jour » (cause : déduction erronée sur `f46`)** : corrigé pour préciser que si macOS est antérieur à Sequoia 15 et affiche « à jour », il ne peut plus monter de version, et renvoyé à la liste d'Apple pour vérifier la compatibilité, puis à la règle du Mac trop ancien.
  2. **Réactivation Windows (cause : condition perdue de `f9`)** : ajouté « Si ce Windows était déjà activé, il se réactive seul » et demandé de vérifier l'activation avant de réinstaller avec `TODO(vérifier): écran d'activation` (aucune page `fr-fr` lue ne donnant ce libellé).
  3. **Sauvegarde avant reformatage (cause : confusion possible avec la clé effacée `f5`)** : précisé de copier les fichiers sur un disque externe ou une autre clé que celle d'installation, de vérifier qu'ils s'ouvrent, et d'emprunter les deux supports sans achat si besoin.
  4. **Choix 64 bits lors de la réinstallation (cause : étape omise de `f7`)** : précisé de choisir 64 bits (x64) et non 32 bits dans l'outil Microsoft, avec `TODO(vérifier): écran du choix de l'architecture` (la page `microsoft-telecharger-w10` mentionne ce choix sans décrire l'écran exact).
  5. **Windows Update avant réinstallation et espace disque après (cause : formulation obscure sans source)** : remplacé par l'explication demandée (inutile de lancer Windows Update avant car l'installation neuve est déjà récente et économise plusieurs Go ; ne remettre sur `C:` que l'essentiel après pour garder 40 Go libres).
  6. **Compte administrateur, compte Microsoft et ESU facultatif (cause : termes non définis et caractère facultatif implicite)** : défini « compte administrateur » et « compte Microsoft » en une demi-phrase chacun, remplacé « sans support » par « sans support technique » (`f13`), et indiqué clairement que l'ESU est facultatif pour la formation même sans inscription ni compte Microsoft (conseillé pour la sécurité).

- **Majeurs (7 à 16) :**
  7. **ESU hors EEE (cause : formulation « hors d'Europe » et source américaine peu nuancée)** : corrigé en « hors de l'Espace économique européen », attribué explicitement à la page américaine (« peut être gratuite »), renvoyé à Windows Update pour les options réellement proposées dans le pays, défini Microsoft Rewards en une demi-phrase, et repris la formule exacte et datée du prix (« 30 USD plus taxes, ou l'équivalent en monnaie locale (prix relevé en novembre 2026) »).
  8. **Synchronisation ESU (cause : déduction mêlant paramètres ESU et dossiers OneDrive)** : séparé nettement les deux : synchroniser seulement les paramètres (`f24`), laisser désactivés les dossiers (Images, Vidéos…), et signalé que les paramètres restent gardés en ligne sur le compte Microsoft (`f58`, `f60`, `f61`).
  9. **Windows 11 (cause : « gratuit en wifi » faux, « Core i3 » non sourcé, jargon UEFI/TPM)** : corrigé la gratuité (depuis 22H2 si compatible, hors forfait, plusieurs Go `TODO(vérifier)`), ajouté « entre autres » et « 64 Go de stockage », résumé UEFI/démarrage sécurisé/TPM 2.0 en « exigences de sécurité de la carte mère », retiré l'affirmation non sourcée sur le Core i3, et présenté « Contrôle d’intégrité du PC » comme petite application gratuite à télécharger avec `TODO(vérifier): taille`.
  10. **Mac, renvoi et date (cause : `apple-compatibilite-macos-27` ne citait ni Tahoe ni Sequoia)** : renvoyé la liste macOS 27 / Tahoe 26 / Sequoia 15 à `apple-maj-macos` avec la date alignée (septembre 2026), conservé « en général trois versions » (`f42`), et corrigé en « quatre modèles de 2019–2020 sans puce Apple » (`f50`).
  11. **Compression de `C:` (cause : mécanisme absent et précision du lecteur)** : ajouté le mécanisme en une phrase sans renvoi (un fichier créé dans un dossier compressé l'est aussi), corrigé en « le lecteur système (en général `C:`) » (`f37`), et renvoyé la vérification des cases (Propriétés du dossier WSL) à la leçon « Sous Windows : installer WSL et Ubuntu ».
  12. **Virtualisation (cause : absence de renvoi sur « est souvent active » et titre abrégé)** : ajouté la source `microsoft-activer-virtualisation` et le fait `f73` dans `sources.yaml` (page déjà lue lors de `pc-pret`), posé le renvoi `[^microsoft-activer-virtualisation]`, et corrigé le titre exact de la leçon visée en « Sous Windows : installer WSL et Ubuntu ».
  13. **Ordre des actions dans l'exemple (cause : sauvegarde et justifications omises)** : ajouté la sauvegarde avant toute grosse opération et la raison de libérer `C:` d'abord, remplacé « Garde les 2 cœurs » par « N'achète rien pour les 2 cœurs », « Teste Windows 11 » par « Vérifie avec Contrôle d'intégrité du PC si Windows 11 est possible », et précisé « jusqu'à avoir 40 Go libres sur `C:` ».
  14. **Mini-exercice (cause : contradiction x64 / 32 bits et pronom « tes »)** : reformulé la description du PC (« processeur x64 (4 cœurs)… Windows 10 32 bits (build 18363), avec 22 Go libres sur `C:`, dont beaucoup de vidéos ») et remplacé « tes fichiers » par « ses fichiers » dans la solution.
  15. **Build 19041 à 19044 et Assistant Mise à jour (cause : cas ambigu et outil sans lien ni taille)** : précisé que le PC est prêt pour la formation et que 22H2 reste conseillé pour la sécurité, signalé `(garde tes fichiers, TODO(vérifier))` faute de source sur Windows Update, ajouté de refuser Windows 11 sur partage de connexion, et retiré l'Assistant Mise à jour (`microsoft-maj-windows` reste citée pour `f1`).
  16. **4 Go en 32 bits (cause : conséquence omise)** : ajouté que passer en 64 bits permet d'utiliser toute la RAM (`f67`).

- **Mineurs (17 à 24) :**
  17. Retiré le jargon « build » de la première phrase (« son Windows est trop ancien et son disque est presque plein »).
  18. Séparé la règle de la formation (sans renvoi) du fait sourcé sur l'installation simple de WSL (`f62`).
  19. Précisé que « WSL 2 n'est documenté que pour x64 et ARM64 » (`f65`).
  20. Compacté Linux avec « Ubuntu 20.04 ou Debian 10, ou plus récent » (`f43`) et renvoi vers « Installer Python » avec `TODO(vérifier)` pour les versions plus anciennes.
  21. Ajouté la demi-phrase « clic droit sur la Corbeille sous Windows » (note : `microsoft-espace-disque` mentionne de vider la Corbeille en `f35` sans détailler le clic droit ; aucun libellé de menu Windows non sourcé n'a été cité entre guillemets).
  22. Terminé l'explication (juste avant `<Exemple>`) par « Ensuite, refais les vérifications de la leçon précédente. ».
  23. Marqué `date_publication` de `vscode-requirements` en `TODO(vérifier)` dans `sources.yaml`.
  24. Ajouté la table des affirmations ci-dessous, retiré la phrase sur VS Code et l'ESU comme demandé, et évité tout chiffre non mesuré dans le journal.

### Ce qui n'a pas été changé (et pourquoi)
- Les faits `f1` à `f72` et leurs citations dans `sources.yaml` (hors `date_publication` de `vscode-requirements`) : déjà validés mot pour mot contre les pages lues.
- Les `TODO(vérifier)` sans source officielle publiée (tailles des téléchargements, conservation des fichiers par Windows Update vers 22H2, taille de Contrôle d'intégrité du PC, écran d'activation Windows, écran du choix d'architecture, Linux plus ancien que Ubuntu 20.04 / Debian 10) : conservés conformément à la règle 5 et aux points 2, 4, 9, 15, 20.

### Décisions
- **Priorité à la complétude des consignes de sécurité et à la lisibilité B1 :** la version précédente approchait déjà le plafond de longueur ; malgré la suppression de VS Code/ESU, de l'Assistant Mise à jour et le compactage de Linux, l'ensemble des ajouts obligatoires (décisions du mainteneur et points bloquants/majeurs) peut amener la leçon légèrement au-dessus de la cible habituelle. J'ai privilégié des phrases complètes et claires plutôt qu'un style télégraphique, sans inventer ni annoncer de décompte non mesuré (règle 12) ; le pilote donnera la mesure exacte.

### Écarté
- **Recopier le libellé d'interface Windows pour l'activation ou le clic droit Corbeille :** écarté faute de page `fr-fr` lue contenant ces libellés exacts (règle 8) ; remplacé par `TODO(vérifier)` pour l'activation et par une description simple sans guillemets pour la Corbeille.
- **Conserver l'Assistant Mise à jour sans lien ni taille :** retiré comme proposé au point 15 afin d'alléger la leçon et d'éviter un outil non documenté en taille.

### Doutes
- **Longueur finale de la notion :** le pilote indiquera si la longueur dépasse la cible des 800 mots ; si une réduction supplémentaire est exigée, il faudra arbitrer avec le mainteneur sur les détails à déplacer ou scinder.
- **Points restant en `TODO(vérifier)` dans la leçon :** tailles des téléchargements Windows/macOS, conservation des fichiers lors de la mise à jour Windows Update vers 22H2, taille de l'application « Contrôle d’intégrité du PC », libellé de l'écran d'activation Windows, écran du choix d'architecture dans l'outil de création de support, et traitement d'un Linux antérieur à Ubuntu 20.04 / Debian 10.

### Table des affirmations (Rédaction — version révisée)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Fais les gros téléchargements avec une connexion qui n'utilise pas ton forfait… » | règle de la formation (AGENTS.md § 4, règle 13) + f6, f12 |
| « Le partage de connexion de ton téléphone utilise ton forfait (plusieurs Go, TODO(vérifier)… » | règle de la formation (règle 13) + TODO(vérifier) |
| « La formation exige Windows 10 64 bits, build 19041 ou plus. » | règle de la formation |
| « L'installation simple de WSL demande aussi le build 19041. » | f62 |
| « Entre 19041 et 19044, ton PC est prêt ; 22H2 reste conseillé pour la sécurité… » | règle de la formation + TODO(vérifier) (garde tes fichiers) |
| « Hors forfait, ouvre « Démarrer » → « Paramètres » → « Mise à jour & Sécurité »… » | f3 |
| « Clique sur « Télécharger & installer », puis redémarre. » | f1 |
| « Windows Update peut proposer Windows 11 (plusieurs Go) : ne l'accepte pas… » | consigne pédagogique (point 15) + règle de la formation |
| « Sans correctifs depuis le 14 octobre 2025, ton PC risque plus de virus. » | f10 |
| « L'ESU (mises à jour de sécurité étendues, sans support technique) couvre 22H2… » | f13, f14, f15 |
| « Il faut un compte administrateur (droit d'installer) et un compte Microsoft… » | f17, f18, f19 |
| « L'ESU reste facultatif pour la formation, même sans inscription ni compte… » | règle de la formation (point 6) |
| « D'après la page américaine (*Extended Security Updates*), hors de l'Espace… » | f23, f24, f25, f28 |
| « Deux options : synchroniser tes paramètres, ou 1 000 points Microsoft Rewards… » | f24, f25 |
| « Ouvre Windows Update : il montre les options proposées dans ton pays… » | f21, f22 |
| « Synchronise seulement les paramètres ; laisse désactivés les dossiers… » | f24, f60 |
| « Ces paramètres sont gardés en ligne sur ton compte Microsoft. » | f58, f61 |
| « Ne paie pas : 30 USD plus taxes, ou l'équivalent en monnaie locale… » | règle de la formation + f26 |
| « Windows 11 est conseillé, jamais exigé : gratuit depuis 22H2 si compatible… » | règle de la formation + f11, f12 + TODO(vérifier) |
| « Il demande entre autres : processeur 64 bits compatible, 64 Go de stockage… » | f52, f53, f54, f55 |
| « Vérifie avec « Contrôle d’intégrité du PC », petite application gratuite… » | f56 + TODO(vérifier) |
| « La formation, VS Code et Windows 11 exigent 64 bits. » | règle de la formation + f41, f31 |
| « WSL 2 n'est documenté que pour x64 et ARM64. » | f65 |
| « Windows 32 bits plafonne sous 4 Go : passer en 64 bits utilise toute ta RAM. » | f67 |
| « Windows Update ne convertit pas : réinstaller reformate tout le disque. » | f30 |
| « Copie tes fichiers sur un disque externe ou une autre clé… » | f8 + règle de la formation (sans achat) |
| « Il faut deux supports : un pour tes fichiers, une clé vierge d'au moins 8 Go… » | f5 |
| « Vérifie l'activation avant (TODO(vérifier): écran d'activation). » | TODO(vérifier) (point 2) |
| « Si ce Windows était déjà activé, il se réactive seul. » | f9 |
| « Dans l'outil Microsoft (hors forfait), choisis 64 bits (x64), pas 32 bits… » | f7 + TODO(vérifier) |
| « Inutile de lancer Windows Update avant : l'installation neuve est déjà récente… » | consigne pédagogique (point 5) |
| « Après réinstallation, ne remets sur C: que l'essentiel pour garder 40 Go libres. » | règle de la formation (point 5) |
| « Déplace Vidéos, Musique, Images et Téléchargements sur clé USB… » | f33, f34, f68, f69 |
| « Supprime l'inutile et vide la Corbeille (clic droit sur la Corbeille… » | f35, f70 (+ geste courant Windows, point 21) |
| « Sous Linux GNOME, clique droit sur la Corbeille (panneau latéral)… » | f71, f72 |
| « Ne compresse jamais C:, malgré « Compresser ce lecteur pour économiser… » | f36 |
| « Un fichier créé dans un dossier compressé l'est aussi : le disque virtuel… » | explication / déduction sans renvoi (point 11) |
| « WSL tourne uniquement sur le lecteur système (en général C:), sans compression… » | f37, f38 |
| « Tu vérifieras ces cases (Propriétés du dossier WSL) dans « Sous Windows… » | f39 + renvoi interne au module |
| « La virtualisation (UEFI/BIOS), voulue par WSL 2, est souvent active. » | f40, f66, f73 |
| « Sur Mac, VS Code suit en général trois versions de macOS. » | f42 |
| « En septembre 2026 : macOS 27 (puce Apple), Tahoe 26 et Sequoia 15. » | f47, f48, f49 |
| « Tahoe 26 accepte les puces Apple et quatre modèles de 2019–2020 sans puce Apple. » | f50 |
| « Vérifie sur la liste d'Apple, sauvegarde, puis menu Apple → « Réglages Système »… » | f44, f45, f46 |
| « Si macOS est antérieur à Sequoia 15 et affiche « à jour », il ne peut plus monter. » | f46 |
| « Essaie les étapes 0 et 1 ; si un outil échoue, utilise un autre ordinateur… » | règle de la formation (AGENTS.md § 4) |
| « Sous Linux : Ubuntu 20.04 ou Debian 10, ou plus récent. » | f43 |
| « Pour une version plus ancienne, vois « Installer Python » (chapitre 2, TODO(vérifier)). » | renvoi interne au module + TODO(vérifier) |
| « Avec 2 cœurs ou 4 Go, n'achète rien : les étapes 0 et 1 tournent partout… » | règle de la formation (AGENTS.md § 4) |
| « Ensuite, avec 4 Go : Colab ou Kaggle (gratuits, en ligne, compte requis)… » | règle de la formation (AGENTS.md § 4) |
| « Avec 2 cœurs, les entraînements suivants ralentissent (Colab ou Kaggle en option). » | règle de la formation (AGENTS.md § 4) |


## Correction relecture-2 — 2026-11-26

### Décision du mainteneur : scission de la notion
- **Titre mis à jour** dans `<Notion>` conformément à la fiche : `Si ton PC n'est pas prêt : sauvegarder, libérer le disque, mettre Windows à jour`.
- **Sortie du passage Windows 32 bits → 64 bits** vers la leçon suivante `passer-64-bits` : remplacé dans `lecon.mdx` par la phrase demandée (« Ton Windows est en 32 bits ? Vois la leçon « Passer de Windows 32 bits à 64 bits sans tout perdre ». »). Les points 3, 4, 5, 6 et 7 de la relecture 2 (et la partie réinstallation des points 2 et 11 : débrancher le disque avant installation, clé d'installation effacée, réinstallation des programmes `f30`) relèvent désormais de `passer-64-bits`.
- **Mini-exercice et exemple adaptés** : aucun ne demande plus de réinstaller Windows ; le mini-exercice porte sur le PC Windows 10 64 bits (build 18363) de Kofi à Cotonou avec 4 Go de RAM, virtualisation désactivée et 19 Go libres.
- **Longueur** : la scission et la concision sur l'ensemble des sections visent à rester strictement sous la limite bloquante de 800 mots tout en gardant des phrases complètes de niveau B1 (sans ouvrir d'outil de contrôle ni annoncer de chiffre non mesuré, règle 12).

### Faits retirés de `sources.yaml` (à reprendre dans `passer-64-bits`)
Les 2 sources (`microsoft-windows-32-64-faq`, `microsoft-memory-limits`), la question 3 et les 13 faits suivants ne servaient qu'au passage en 64 bits et ont été retirés de `sources.yaml` (conservés ici pour la leçon `passer-64-bits`) :
- `f5` (`microsoft-telecharger-w10`) : clé USB vierge d'au moins 8 Go dont tout le contenu est supprimé lors de la création du support d'installation.
- `f6` (`microsoft-telecharger-w10`) : connexion Internet exigée pour créer un support d'installation (frais FAI possibles).
- `f7` (`microsoft-telecharger-w10`) : choix de la langue, de l'édition et de l'architecture (64 bits ou 32 bits) dans l'outil de création de support.
- `f8` (`microsoft-telecharger-w10`) : recommandation de sauvegarder le contenu du PC avant d'installer Windows 10 depuis un support.
- `f9` (`microsoft-telecharger-w10`) : réactivation automatique via la licence numérique si Windows 10 était déjà activé sur ce PC.
- `f30` (`microsoft-windows-32-64-faq`) : passer de 32 bits à 64 bits impose de reformater le disque dur, installer Windows 64 bits puis réinstaller logiciels et fichiers.
- `f31` (`microsoft-windows-32-64-faq`) : Windows 11 et versions ultérieures existent uniquement en 64 bits.
- `f32` (`microsoft-windows-32-64-faq`) : un système 64 bits traite plus efficacement de grandes quantités de mémoire vive qu'un système 32 bits.
- `f41` (`vscode-requirements`) : VS Code prend uniquement en charge les versions prises en charge de Windows client 64 bits.
- `f63` (`microsoft-wsl-install-manual`) : WSL 2 en installation manuelle sur x64 à partir de Windows 10 1903 (build 18362.1049+).
- `f64` (`microsoft-wsl-install-manual`) : WSL 2 sur ARM64 à partir de Windows 10 2004 (build 19041+).
- `f65` (`microsoft-wsl-install-manual`) : aucun build antérieur à 18362 ne prend en charge WSL 2 ; architectures documentées x64 et ARM64 uniquement.
- `f67` (`microsoft-memory-limits`) : les éditions client Windows 32 bits (x86) ne prennent pas en charge la mémoire physique au-delà de 4 Go ; si la mémoire est remappée par le BIOS, Windows x64 peut l'utiliser.

### Défauts traités, causes et corrections

1. **Bloquant 1 — Windows Update ne propose peut-être plus 22H2** :
   - *Cause* : la leçon supposait que Windows Update propose toujours 22H2 malgré la fin de support du 14 octobre 2025 (`microsoft-fin-support-w10`, l. 54).
   - *Correction* : ajouté le fait `f74` dans `sources.yaml` (citation exacte de `31ab7cea9ef5ed71.txt`, l. 54), formulé « Si Windows Update propose 22H2 » dans le cours et l'exemple, et rétabli la voie de secours sourcée (`f2`, `f4` : Assistant Mise à jour sur « Télécharger Windows 10 », hors forfait). La page KB5015684 (`https://support.microsoft.com/en-us/help/5015684`) n'étant pas encore lue dans `pages/`, le passage 19041–19044 et la conservation des fichiers restent signalés en `TODO(vérifier): KB5015684`.
2. **Bloquant 2 (règle générale) & Majeur 11 & Majeur 14 — Sauvegarde et ordre sûr** :
   - *Cause* : la vérification des copies avant suppression portait un renvoi erroné (`f8` ne prouve pas cette vérification), et la sauvegarde sur Mac ainsi que la copie durable hors `C:` manquaient.
   - *Correction* : posé en section 1 (règle de la formation, sans renvoi) : copier sur disque externe ou clé USB empruntés sans achat, vérifier que les copies s'ouvrent avant toute suppression (valable sous Windows, Mac et Linux), et garder une copie durable de ce qui quitte `C:`. (Les remarques propres à la clé d'installation effacée et à `f30` relèvent de `passer-64-bits`.)
3. **Majeur 8 — ESU** :
   - *Cause* : formulation sur la page américaine généralisée hors EEE, mention non sourcée « points fidélité gratuits », renvoi `[^microsoft-esu-fr]` absent sur la phrase compte administrateur / compte Microsoft, « l'ESU gratuit » dans l'exemple, et formulation ambiguë sur le caractère conseillé.
   - *Correction* : écrit « Aux États-Unis, l'inscription peut être gratuite ; les options varient selon le pays[^microsoft-esu-en]. Windows Update montre celles du tien, s'il y en a[^microsoft-esu-fr]. » ; retiré Microsoft Rewards et « points fidélité gratuits » (ESU en bref, disponibilité variable et consommation de forfait) ; posé `[^microsoft-esu-fr]` sur la phrase compte administrateur / compte Microsoft (`f17`, `f18`, `f19`) ; repris la formulation de la relecture 1 point 6 (« Sans inscription ni compte Microsoft, ce n'est pas grave pour la formation ; c'est conseillé pour ta sécurité. ») ; corrigé l'exemple étape 5 en « l'ESU si Windows Update le propose sans paiement ».
4. **Majeur 9 & Mineur 22 — Compression et WSL** :
   - *Cause* : phrase de relecteur non sourcée (« un fichier créé dans un dossier compressé l'est aussi »), mention « ces cases » non annoncée, et formule « bloque le disque virtuel » dans la solution.
   - *Correction* : retiré la phrase non sourcée ; formulé l'avertissement strictement sur `f36`, `f37`, `f38`, `f39` (« Vérifie ces options… ») ; remplacé dans la solution par « WSL 2 demande un disque non compressé. ».
5. **Majeur 10 — Linux ancien** :
   - *Cause* : renvoi erroné vers « Installer Python » alors que VS Code exige GLIBC 2.28 (`vscode-requirements`, l. 981, ajouté en `f77`).
   - *Correction* : remplacé par la règle de la formation (essayer les étapes 0 et 1 ; sinon utiliser un autre PC — proche, école — ou mettre Linux à jour hors forfait).
6. **Majeur 12 — Ordre des sections** :
   - *Cause* : le disque plein venait après la mise à jour Windows.
   - *Correction* : réordonné le cours exactement dans l'ordre du titre et de l'exemple : 1. Sauvegarder → 2. Libérer le disque → 3. Mettre Windows à jour → Autres cas.
7. **Majeur 13 — Mac (Ventura 13 et Linux)** :
   - *Cause* : « Réglages Système » présenté sans préciser « depuis Ventura 13 », et « ou Linux » ambigu sur un Mac.
   - *Correction* : ajouté `f76` (`apple-espace-stockage-mac`, l. 43) pour préciser « Depuis Ventura 13 » (avec `avant : TODO(vérifier)`), et retiré la mention ambiguë de Linux sur Mac (« utilise un autre PC (proche, école) ou mets Linux à jour hors forfait »).
8. **Majeur 15 — Jargon** :
   - *Cause* : termes UEFI/BIOS, ARM64 et « disque virtuel » non définis.
   - *Correction* : retirés tous les trois (ARM64 sort avec la leçon 64 bits ; virtualisation renvoyée au chapitre 2 sans mentionner UEFI/BIOS ; « disque virtuel » remplacé par les fichiers de WSL / un disque non compressé).
9. **Majeur 16 — Windows Update peut proposer Windows 11** :
   - *Cause* : affirmation non sourcée.
   - *Correction* : ajouté `f75` (`microsoft-fin-support-w10`, l. 58 : « notification de mise à niveau ») et posé le renvoi `[^microsoft-fin-support-w10]`.
10. **Mineurs 17 à 23** :
    - 17 : écrit « gratuit à partir de Windows 10 22H2 ».
    - 18 : écrit « Liste relevée en novembre 2026 » (et mis à jour `f47` dans `sources.yaml`).
    - 19 : ajouté `(TODO(vérifier): « et » ou « & »)` sur les libellés « Mise à jour & Sécurité » et « Télécharger & installer » (pages Microsoft Support présentant des traces de traduction automatique).
    - 20 : écrit « garde normalement tes fichiers (TODO(vérifier): KB5015684) ».
    - 21 : annoncé « plusieurs Go, TODO(vérifier) » sans chiffre inventé et « Contrôle d’intégrité du PC » comme « petite application gratuite, TODO(vérifier): taille ».
    - 22 : supprimé l'ambiguïté de « ces cases » et de « conseillé ».
    - 23 : reformulé en phrases complètes de niveau B1 (sans « Ne paie pas : 30 USD… » ni « gratuit depuis 22H2 si compatible, hors forfait… »).
    - 24 : point réservé au pilote (copie de `microsoft-activer-virtualisation` dans `pages/` et `pages.yaml`) ; `microsoft-activer-virtualisation` et `f73` conservés tels quels.

### Ce qui n'a pas été changé (et pourquoi)
- Aucun outil de contrôle (`outils/`) n'a été ouvert ni modifié (règles 6 et 11).
- Les faits et citations déjà validés dans `sources.yaml` (hors renumérotation `repond_a` après retrait de la question 3 et mise à jour de date dans `f47`) sont restés intacts.
- La page `https://support.microsoft.com/en-us/help/5015684` (KB5015684) n'a pas été citée car elle n'est pas encore présente dans `pages/` (règle 1) ; le point reste en `TODO(vérifier): KB5015684` en attendant lecture par le pilote.

### Décisions
- Garder une structure numérotée en trois étapes (1. Sauvegarder, 2. Libérer le disque, 3. Mettre Windows à jour) suivie d'un court bloc « Autres cas » pour que l'ordre sûr saute aux yeux d'Awa.
- Omettre Microsoft Rewards dans l'aperçu bref de l'ESU (conformément au point 8 de la relecture 2 et au cadrage « ESU et Windows 11 en bref »), afin de ne pas introduire un programme potentiellement absent dans le pays de l'apprenant et consommateur de forfait.
- Regrouper la règle commune « Mac ou Linux trop ancien » pour éviter les répétitions et rester sous les 800 mots sans recourir au style télégraphique.

### Écarté
- Citer KB5015684 ou Time Machine sur Mac sans page correspondante dans `pages/` : rejeté (règle 1).
- Mentionner `glibc 2.28` dans le texte de la leçon : gardé dans `sources.yaml` (`f77`) pour justifier la correction, mais écarté du texte pour éviter du jargon inutile au module 0.0.

### Doutes
- **Points signalés en `TODO(vérifier)` dans la leçon** :
  1. Tailles exactes des gros téléchargements Windows et macOS (annoncés « plusieurs Go »).
  2. Conservation des fichiers et paquet d'activation 19041–19044 vers 22H2 : nécessite la lecture par le pilote de KB5015684 (`https://support.microsoft.com/en-us/help/5015684`).
  3. Libellés exacts de Windows 10 fr-FR (« et » ou « & » dans « Mise à jour & Sécurité » et « Télécharger & installer »), à vérifier dans les `.mui` par le pilote.
  4. Taille de téléchargement de « Contrôle d’intégrité du PC ».
  5. Nom du menu de mise à jour macOS avant Ventura 13 (non présent dans les pages Apple lues).
- **Date de publication de `vscode-requirements`** (`02/04/2026`) : toujours marquée `TODO(vérifier)` dans `sources.yaml`.
- **Longueur exacte et décompte des phrases** : le pilote mesurera et confirmera la conformité au plafond de 800 mots et de 20 mots par phrase (règle 12).

### Table des affirmations (Rédaction — version après relecture 2)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Fais les gros téléchargements avec une connexion qui n'utilise pas ton forfait… » | règle de la formation (règle 13) |
| « Le partage de connexion de ton téléphone utilise ton forfait (frais possibles… » | règle de la formation (règle 13) + f12 + TODO(vérifier) |
| « Copie tes fichiers sur disque externe ou clé USB, empruntés sans achat. » | règle de la formation (règle 13) |
| « Vérifie qu'ils s'ouvrent avant de supprimer, sous Windows, Mac ou Linux. » | règle de la formation (sécurité) |
| « Garde une copie durable de ce qui quitte C:. » | règle de la formation (sécurité) |
| « Libère 40 Go sur C: avant la mise à jour. » | règle de la formation (AGENTS.md § 4) |
| « Sous Windows, vide Vidéos, Musique, Images et Téléchargements après copie… » | f33, f34, f35 |
| « Sur Mac, nettoie photos, vidéos et Téléchargements, puis vide la corbeille. » | f68, f69, f70 |
| « Sous Linux GNOME, clique droit sur la Corbeille (panneau latéral)… » | f71, f72 |
| « Ne compresse jamais C:, malgré « Compresser ce lecteur pour économiser… » | f36 |
| « WSL tourne uniquement sur le lecteur système (souvent C:), sans compression… » | f37, f38 |
| « Vérifie ces options dans « Sous Windows : installer WSL et Ubuntu ». » | f39 + renvoi interne |
| « Ton Windows est en 32 bits ? Vois la leçon « Passer de Windows 32 bits… » | règle de la formation (décision du mainteneur) |
| « La formation exige Windows 10 64 bits (19041 ou plus). » | règle de la formation (AGENTS.md § 4) |
| « WSL aussi, en installation simple. » | f62 |
| « Entre 19041 et 19044, tu es prêt ; 22H2 (conseillé) garde normalement… » | règle de la formation + TODO(vérifier) (KB5015684) |
| « Hors forfait, ouvre « Démarrer » → « Paramètres » → « Mise à jour & Sécurité »… » | f3 |
| « Si Windows Update propose 22H2, clique sur « Télécharger & installer »… » | f1 + TODO(vérifier) (« et » ou « & ») |
| « Il peut proposer Windows 11 : refuse-le sur partage de connexion. » | f75 + règle de la formation |
| « Sans support depuis le 14 octobre 2025, ton PC risque davantage de virus… » | f10, f74 |
| « Sinon, utilise l'Assistant Mise à jour (« Télécharger Windows 10 »). » | f2, f4 |
| « L'ESU (mises à jour de sécurité étendues, sans support technique) couvre… » | f13, f14, f15 |
| « Il faut un compte administrateur (droit d'installer) et un compte Microsoft… » | f17, f18, f19 |
| « Sans inscription ni compte Microsoft, ce n'est pas grave pour la formation… » | règle de la formation (relecture 1 point 6) |
| « Aux États-Unis, l'inscription peut être gratuite ; les options varient… » | f24, f28 |
| « Windows Update montre celles du tien, s'il y en a. » | f21, f22 |
| « Synchronise seulement tes paramètres (en ligne sur ce compte), pas tes dossiers. » | f58, f60, f61 |
| « L'ESU payant (30 USD plus taxes, équivalent en monnaie locale, relevé… » | f26 + règle de la formation |
| « Windows 11 (conseillé, jamais exigé) est gratuit à partir de Windows 10… » | règle de la formation + f11 |
| « Vérifie avec « Contrôle d’intégrité du PC » (petite application gratuite… » | f56 + TODO(vérifier) |
| « Il exige entre autres 64 Go de stockage, un processeur compatible et des… » | f52, f53, f54, f55 |
| « La virtualisation (WSL 2) est souvent active ; sinon, vois « Sous Windows… » | f40, f66, f73 + renvoi interne |
| « Sur Mac, VS Code suit en général trois versions : macOS 27 (puce Apple)… » | f42, f47, f48, f49 |
| « Liste relevée en novembre 2026 : Tahoe 26 accepte quatre modèles de… » | f50 |
| « Depuis Ventura 13, mets à jour hors forfait : menu Apple → « Réglages… » | f76, f45 + TODO(vérifier) (avant Ventura 13) |
| « Un macOS avant Sequoia 15 affiché « à jour » ne monte plus. » | f46 |
| « Sous Linux, VS Code demande Ubuntu 20.04, Debian 10 ou plus récent. » | f43 |
| « Sur Mac ou Linux ancien, essaie les étapes 0 et 1. » | règle de la formation (AGENTS.md § 4) |
| « Sinon, utilise un autre PC (proche, école) ou mets Linux à jour hors forfait. » | règle de la formation (AGENTS.md § 4, relecture 2 points 10 et 13) |
| « Avec 2 cœurs ou 4 Go, les étapes 0 et 1 tournent (programmes fermés)… » | règle de la formation (AGENTS.md § 4) |
| « Ensuite, avec 4 Go, utilise Colab ou Kaggle (gratuits, en ligne, compte… » | règle de la formation (AGENTS.md § 4) |
| « Avec 2 cœurs, la suite ralentit. » | règle de la formation (AGENTS.md § 4) |



## Correction relecture-3 — 2026-11-26

### Décision du mainteneur : la leçon ne traite plus que Windows
- **Sortie de la partie « Autres cas » (Mac, Linux, RAM, cœurs)** vers la leçon suivante `autres-cas` (« Sur Mac, sous Linux, ou avec peu de RAM ou de cœurs : que faire ») : remplacée par la phrase de renvoi demandée, placée juste après l'introduction pour orienter immédiatement les apprenants concernés. Le nettoyage du disque sur Mac et sous Linux a également été retiré de la section 2.
- **Conservation de la virtualisation en une phrase** : conservée en fin d'explication (juste avant la phrase finale de revérification), avec renvoi vers « Sous Windows : installer WSL et Ubuntu » et les trois sources (`f40`, `f66`, `f73`).
- **Réécriture en phrases complètes niveau B1** : suppression intégrale du style télégraphique et des raccourcis relevés (« Hors forfait », « compte Microsoft en ligne, non enfant », « refuse-le sur partage de connexion », « Sinon, utilise l'Assistant… », « Synchronise seulement tes paramètres… » sans lien, « N'achète rien pour les 2 cœurs »). Chaque téléchargement lourd annonce « avec une connexion qui n'utilise pas ton forfait ».

### Faits et sources retirés de `sources.yaml` (à reprendre dans `autres-cas`)
Les 6 sources (`apple-maj-macos`, `apple-compatibilite-tahoe-26`, `apple-compatibilite-macos-27`, `vscode-requirements`, `apple-espace-stockage-mac`, `gnome-supprimer-fichiers`), les questions 4 et 8, et les 17 faits suivants ne servaient plus dans `pc-pas-pret` et ont été retirés de `sources.yaml` (les questions restantes et leurs `repond_a` ont été renumérotés de 1 à 6) :
- `f42` (`vscode-requirements`) : VS Code prend en charge les versions de macOS encore suivies par les mises à jour de sécurité Apple (en général la dernière version majeure et les deux précédentes).
- `f43` (`vscode-requirements`) : Sous Linux (famille Debian), VS Code prend en charge Ubuntu Desktop 20.04 et Debian 10.
- `f44` (`apple-maj-macos`) : Sur Mac, Apple conseille de sauvegarder ses données avant d'installer une mise à jour de macOS via Mise à jour de logiciels.
- `f45` (`apple-maj-macos`) : Sur Mac compatible, mise à jour par menu Apple > Réglages Système > Général > Mise à jour logicielle.
- `f46` (`apple-maj-macos`) : Mise à jour de logiciels n'affiche que les versions compatibles ; sur un Mac incompatible avec une version plus récente, l'outil indique que le Mac est à jour.
- `f47` (`apple-maj-macos`) : En novembre 2026, macOS Sequoia 15 est la troisième plus récente version majeure de macOS (après macOS 27 Golden Gate et macOS Tahoe 26).
- `f48` (`apple-compatibilite-macos-27`) : En novembre 2026, macOS 27 Golden Gate est la dernière version majeure du système d'exploitation du Mac.
- `f49` (`apple-compatibilite-macos-27`) : macOS 27 Golden Gate exige un Mac à puce Apple ; un Mac incompatible ne peut recevoir qu'une version antérieure prise en charge.
- `f50` (`apple-compatibilite-tahoe-26`) : macOS Tahoe 26 est compatible avec les Mac à puce Apple (depuis M1 2020) et seulement quatre modèles de 2019–2020 antérieurs à la puce Apple (MacBook Pro 16" 2019, MacBook Pro 13" 2020 quatre ports Thunderbolt 3, iMac 27" 2020, Mac Pro 2019).
- `f51` (`apple-compatibilite-tahoe-26`) : Le MacBook Pro 13 pouces (2020, quatre ports Thunderbolt 3) fait partie des quatre modèles 2019–2020 sans puce Apple compatibles avec Tahoe 26.
- `f68` (`apple-espace-stockage-mac`) : Sur Mac, libération d'espace en déplaçant des fichiers volumineux (photos, vidéos) vers un stockage externe.
- `f69` (`apple-espace-stockage-mac`) : Sur Mac, suppression des fichiers du dossier Téléchargements (Dock, Finder ou Aller > Téléchargements).
- `f70` (`apple-espace-stockage-mac`) : Sur Mac, l'espace n'est libéré qu'une fois la corbeille vidée.
- `f71` (`gnome-supprimer-fichiers`) : Sous Linux GNOME, supprimer un fichier le déplace dans la Corbeille jusqu'à ce qu'elle soit vidée.
- `f72` (`gnome-supprimer-fichiers`) : Sous Linux GNOME, vider la corbeille (clic droit sur la Corbeille dans le panneau latéral puis « Vider la corbeille ») pour libérer l'espace disque.
- `f76` (`apple-espace-stockage-mac`) : Sur Mac, le menu « Réglages Système » est utilisé sous macOS Ventura 13 ou version ultérieure.
- `f77` (`vscode-requirements`) : Sous Linux, VS Code exige la bibliothèque système GLIBC version 2.28 ou ultérieure.

### Défauts traités, causes et corrections
1. **Point 1 (l.5 — renvoi erroné `[^microsoft-fin-support-w10]` sur la règle de connexion)** :
   - *Cause* : la phrase mélangeait la règle de la formation sur le partage de connexion avec des mentions de frais et de taille (`f12`) que la source ne prouvait pas pour le partage de connexion.
   - *Correction* : retiré le renvoi `[^microsoft-fin-support-w10]` et la parenthèse `(frais possibles, plusieurs Go, TODO(vérifier))` de la règle générale de connexion ; l'annonce de taille `(plusieurs Go, TODO(vérifier))` est placée sur les deux téléchargements lourds concernés (Windows 10 22H2 et Windows 11).
2. **Point 2 (l.3 — introduction sans problème concret)** :
   - *Cause* : une seule phrase descriptive sur Aminata ne posait pas le besoin auquel répond la leçon.
   - *Correction* : réécrit l'introduction en partant du problème concret d'Aminata et de la question pratique (« Comment préparer ton PC sans perdre tes fichiers ni ton forfait ? »), sans jargon.
3. **Point 3 (l.9 — mention « sous Windows, Mac ou Linux »)** :
   - *Cause* : reliquat de la version multi-systèmes.
   - *Correction* : retiré « sous Windows, Mac ou Linux » de la section 1 et les instructions Mac/Linux de la section 2.
4. **Point 4 (l.27 — phrase télégraphique sur 22H2 et KB5015684)** :
   - *Cause* : compression excessive en style abrégé.
   - *Correction* : reformulé en phrases complètes (« Entre 19041 et 19044, tu es prêt ; 22H2 reste conseillé pour ta sécurité. Cette mise à jour garde normalement tes fichiers (TODO(vérifier): KB5015684). »), en maintenant le `TODO(vérifier)` car KB5015684 n'a pas encore été lue dans `pages/`.
5. **Point 5 (l.31 — ordre confus entre Assistant Mise à jour, fin du support et ESU)** :
   - *Cause* : la fin de support était intercalée entre Windows Update et l'Assistant Mise à jour, rendant « Sinon » obscur.
   - *Correction* : placé immédiatement après Windows Update le recours à l'Assistant Mise à jour (« S'il ne la propose pas, utilise l'Assistant Mise à jour sur « Télécharger Windows 10 » ») ainsi que l'avertissement sur la proposition de Windows 11 ; ensuite seulement, dans des paragraphes distincts, la fin du support du 14 octobre 2025 puis le programme ESU (définition, comptes requis, caractère facultatif, variations par pays, synchronisation explicitement reliée, option payante) puis Windows 11.
6. **Point 6 (Mini-exercice — 4 Go et virtualisation désactivée)** :
   - *Cause* : les 4 Go relevaient désormais de `autres-cas`, et la solution renvoyait au chapitre 2 sans nommer la leçon.
   - *Correction* : retiré les 4 Go et la virtualisation désactivée de l'énoncé de Kofi (et les 2 cœurs de l'exemple d'Aminata) pour centrer l'exemple et le mini-exercice sur les trois étapes de la leçon Windows (sauvegarder, libérer 40 Go sur `C:` sans compresser, mettre à jour vers 22H2).

### Ce qui n'a pas été changé (et pourquoi)
- Les 12 sources Windows restantes et leurs citations exactes dans `sources.yaml` (hors mise à jour des indices `repond_a` après suppression des questions 4 et 8) : déjà validées mot pour mot contre `pages/`.
- Les `TODO(vérifier)` sans source lue dans `pages/` (tailles exactes des gros téléchargements, KB5015684 pour la conservation des fichiers, libellés « et » / « & » sous Windows 10 fr-FR, taille de « Contrôle d’intégrité du PC ») : maintenus conformément à la règle 5 et aux relectures précédentes.
- Aucun fichier d'outil de contrôle (`outils/`) n'a été ouvert ni modifié (règles 6 et 11).

### Décisions
- **Placement du renvoi vers `autres-cas` dès le début** (juste après l'introduction) : évite à une apprenante sur Mac ou sous Linux, ou avec 4 Go / 2 cœurs, de lire toute la procédure Windows avant de découvrir sa leçon.
- **Élimination des répétitions de renvois dans un même paragraphe** : découpage en paragraphes courts (2 à 5 phrases) pour qu'aucun identifiant `[^id]` ne soit répété dans un même paragraphe tout en rattachant chaque affirmation à sa source exacte.

### Écarté
- Garder les 2 cœurs dans l'exemple d'Aminata ou la virtualisation désactivée dans le mini-exercice de Kofi : écarté conformément au point 6 et à la sortie des cœurs/RAM vers `autres-cas`, afin d'éviter la dispersion et de conserver une rédaction B1 fluide sans dépasser la limite de longueur.

### Doutes
- **Points maintenus en `TODO(vérifier)` dans la leçon** :
  1. Tailles exactes des téléchargements Windows 10 22H2 et Windows 11 (annoncés « plusieurs Go »).
  2. Conservation des fichiers lors du passage à 22H2 (source KB5015684 non présente dans `pages/`).
  3. Libellés exacts Windows 10 fr-FR (« et » ou « & » dans « Mise à jour & Sécurité » et « Télécharger & installer »).
  4. Taille de téléchargement de « Contrôle d’intégrité du PC ».
- **Longueur exacte de la notion et des phrases** : le pilote mesurera et vérifiera le respect des plafonds (800 mots pour la notion, 20 mots par phrase), aucune mesure n'étant effectuée de mon côté (règle 12).

### Table des affirmations (Rédaction — version après relecture 3)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu es sur Mac ou sous Linux, ou ton PC a peu de RAM ou de cœurs ? Vois la leçon… » | règle de la formation (décision du mainteneur) |
| « Fais les gros téléchargements avec une connexion qui n'utilise pas ton forfait… » | règle de la formation (AGENTS.md § 4, règle 13) |
| « Le partage de connexion de ton téléphone utilise ton forfait. » | règle de la formation (règle 13) |
| « Copie tes fichiers sur un disque externe ou une clé USB, empruntés sans achat. » | règle de la formation (sécurité, règle 13) |
| « Vérifie qu'ils s'ouvrent avant de supprimer. » | règle de la formation (sécurité) |
| « Garde une copie durable de ce qui quitte C:. » | règle de la formation (sécurité) |
| « Libère 40 Go sur C: avant la mise à jour. » | règle de la formation (AGENTS.md § 4) |
| « Sous Windows, Vidéos, Musique, Images et Téléchargements contiennent souvent… » | f33 |
| « Déplace-les ou supprime l'inutile après vérification, puis vide la Corbeille… » | f34, f35 (+ clic droit : geste courant Windows, relecture 1 point 21) |
| « Ne compresse jamais C:, même si Windows propose « Compresser ce lecteur… » | f36 |
| « WSL fonctionne uniquement sur le lecteur système (en général C:), sans compression… » | f37, f38 |
| « Vérifie ces options dans « Sous Windows : installer WSL et Ubuntu ». » | f39 + renvoi interne au module |
| « Ton Windows est en 32 bits ? Vois la leçon « Passer de Windows 32 bits… » | règle de la formation (décision du mainteneur) |
| « La formation exige Windows 10 64 bits (build 19041 ou plus). » | règle de la formation (AGENTS.md § 4) |
| « L'installation simple de WSL demande aussi ce build. » | f62 |
| « Entre 19041 et 19044, tu es prêt ; 22H2 reste conseillé pour ta sécurité. » | règle de la formation (AGENTS.md § 4) |
| « Cette mise à jour garde normalement tes fichiers (TODO(vérifier): KB5015684). » | TODO(vérifier) (KB5015684 non lue dans pages/) |
| « Télécharge 22H2 (plusieurs Go, TODO(vérifier)) avec une connexion… » | règle de la formation (règle 13) + TODO(vérifier) (taille) |
| « Ouvre « Démarrer » → « Paramètres » → « Mise à jour & Sécurité »… » | f3 |
| « Si Windows Update propose 22H2, clique sur « Télécharger & installer »… » | f1 + TODO(vérifier) (« et » ou « & ») |
| « S'il ne la propose pas, utilise l'Assistant Mise à jour sur « Télécharger Windows 10 ». » | f2, f4 |
| « Il peut aussi proposer Windows 11. » | f75 |
| « Ne l'accepte pas si tu utilises le partage de connexion de ton téléphone. » | règle de la formation (règle 13) |
| « Le support de Windows 10 a pris fin le 14 octobre 2025. » | f74 |
| « Sans correctifs, ton PC risque davantage de virus. » | f10 |
| « L'ESU (mises à jour de sécurité étendues, sans support technique) couvre 22H2… » | f13, f14, f15 |
| « Il faut un compte administrateur (qui peut installer des programmes) et un compte… » | f17, f18 |
| « Un compte enfant est refusé. » | f19 |
| « Sans inscription ni compte Microsoft, tu suis la formation ; c'est conseillé… » | règle de la formation (relecture 1 point 6) |
| « Aux États-Unis, l'inscription peut être gratuite en synchronisant tes paramètres. » | f24 |
| « Les options varient selon le pays. » | f28 |
| « Windows Update montre celles de ton pays, s'il y en a. » | f21, f22 |
| « Si tu actives cette synchronisation, choisis seulement tes paramètres, pas tes dossiers. » | f60 (+ conseil forfait, relecture 1 point 8) |
| « Ils restent en ligne sur ton compte Microsoft. » | f58, f61 |
| « L'ESU payant coûte 30 USD plus taxes, ou l'équivalent en monnaie locale… » | f26 |
| « Il n'est jamais exigé. » | règle de la formation (AGENTS.md § 4) |
| « Windows 11 est conseillé, jamais exigé. » | règle de la formation (AGENTS.md § 4) |
| « Il est gratuit à partir de Windows 10 22H2 sur un PC compatible. » | f11 |
| « Ce gros téléchargement (plusieurs Go, TODO(vérifier)) demande une connexion… » | règle de la formation (règle 13) + TODO(vérifier) (taille) |
| « Il exige entre autres 64 Go de stockage, un processeur compatible et des sécurités… » | f52, f53, f54, f55 |
| « Vérifie avec « Contrôle d’intégrité du PC », une petite application gratuite… » | f56 + TODO(vérifier) (taille) |
| « La virtualisation (nécessaire pour WSL 2) est souvent déjà activée ; sinon, vois… » | f40, f66, f73 + renvoi interne au module |

## Rédaction v5 — Claude, 30 novembre 2026 (format « leçon fournie »)

Réécriture complète de la v4 (Gemini, télégraphique ; archivée dans `versions/v1/`). Leçon de 1 844 mots ; schéma `assets/pc-pas-pret-schema.svg` (5 cases : les 4 étapes et la vérification).

### Décisions

- **Structure** : problème (Aminata : build 18363, 18 Go) → pourquoi cet ordre (analogie du salon repeint, et sa limite) → 1 sauvegarder → 2 libérer → 3 mettre à jour → 4 rester protégé → 5 refaire la vérification → 2 exemples (Aminata : parcours complet ; Kofi : déjà au-dessus de 19041) → 2 erreurs (Corbeille ; compression) → 2 mini-exercices (remettre un plan dans l'ordre ; classer 4 gestes).
- **Mécanisme ajouté** : pourquoi chaque étape vient à sa place (f83, f85, f15-f16) ; pourquoi la compression casse WSL (f37, f38) ; pourquoi la durée de la mise à jour dépend du build de départ (KB5015684, f80-f82, lue aujourd'hui).
- **TODO levés** : conservation des fichiers lors du passage à 22H2 — la leçon ne l'affirme plus ; la sauvegarde de l'étape 1 couvre le risque. Libellés « & » : la leçon écrit ceux des pages d'aide Microsoft fr-fr et le dit (« Ces libellés sont ceux des pages d'aide de Microsoft en français ») ; l'interface de ce PC est en anglais, je n'ai pas pu les comparer à un Windows 10 fr-FR. Taille de « Contrôle d’intégrité du PC » : 14 348 288 octets (≈ 14 Mo), relevée par `curl -sIL https://aka.ms/GetPCHealthCheckApp` le 30 novembre 2026 (redirection vers `download.microsoft.com/.../WindowsPCHealthCheckSetup.msi`) ; écrite sans renvoi, avec la date du relevé.
- **Ajouts** : « Nettoyage de disque » et l'avertissement sur la version précédente de Windows (f86-f88) ; l'annulation de la compression (f89) ; télécharger l'Assistant uniquement depuis la page Microsoft (point de contrôle sécurité de la fiche).
- **Retirés** : la phrase sur la virtualisation (traitée dans `pc-pret` et la leçon WSL) et ses sources (`microsoft-activer-virtualisation`, `microsoft-wsl-install-manual`, faits f66, f73) ; Rewards (f25) et Windows 11 « 64 Go… » détaillé au-delà de trois exigences.
- **Mini-exercice 1** : la relecture 3 notait que Kofi avait 4 Go et la virtualisation désactivée ; l'énoncé ne contient plus que des données traitées ici.

### Doutes

1. `TODO(vérifier)` restant : taille de la mise à jour vers 22H2 (Windows Update ou Assistant) ; aucune page Microsoft lue ne la donne.
2. f22 (« peut ne pas être disponible dans toutes les régions ») ne s'appuie que sur le titre d'une question de la FAQ : la leçon ne l'utilise plus ; elle dit seulement que les modalités varient selon les régions (f28).
3. Exemple 2 (Kofi) : l'existence d'une option gratuite au Togo n'est pas connue ; l'exemple garde les deux issues.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Microsoft le suggère aussi avant d'installer Windows 10 » | f83 |
| « Windows Update peut t'avertir qu'il manque de place pour installer » | f85 |
| « les options de sécurité demandent un Windows 10 22H2 déjà à jour » | f15, f16 |
| « Les étapes 3 et 4 téléchargent plusieurs gigaoctets » | TODO(vérifier) |
| Connexion qui n'utilise pas le forfait ; emprunter un support ; vérifier que la copie s'ouvre ; garder une autre copie | règle de la formation (AGENTS.md § 4.3 et § 4.6, consigne « Risque pour l'apprenant ») |
| « Les dossiers Vidéos, Musique, Images et Téléchargements contiennent en général les plus lourds » | f33 |
| « le déplacer sur une clé USB ou une carte SD, ou le supprimer » | f34 |
| « vide la Corbeille : tant qu'elle est pleine, l'espace n'est pas libéré » | f35 |
| « Tape « nettoyage de disque »… « Nettoyer les fichiers système » en trouve davantage » | f86, f87 |
| « « version précédente de Windows »… sans retour possible » | f88 |
| « L'aide de Microsoft le propose pour gagner de la place » | f36 |
| « WSL tourne uniquement sur le lecteur système, et ses fichiers de disque virtuel doivent rester non compressés » | f37, f38 |
| « Si `C:` est compressé, ces fichiers le sont aussi » | déduction (f36 + f38), sans renvoi |
| « C'est aussi le minimum pour installer WSL avec sa commande simple » | f62 |
| « Ouvre « Démarrer », puis « Paramètres »… « Rechercher des mises à jour » » | f3 |
| « clique sur « Télécharger & installer », puis redémarre si Windows le demande » | f1 |
| « Si Windows Update ne propose pas 22H2, utilise l'Assistant Mise à jour » | f2 |
| « page officielle « Télécharger Windows 10 », bouton « Mettre à jour » » | f84 |
| « Les versions 2004 à 21H2… ont déjà les fichiers de 22H2. Un petit paquet… un seul redémarrage. Depuis 1909… sans ce gain de temps » | f80, f81, f82 |
| « Microsoft a arrêté le support de Windows 10 le 14 octobre 2025… plus exposé aux virus » | f10 |
| « Windows 11 est gratuit pour un PC sous Windows 10 22H2 qui remplit sa configuration minimale » | f11 |
| « 64 Go de stockage, un module de sécurité appelé TPM 2.0 et un processeur compatible » | f52, f53, f55 |
| « l'application gratuite « Contrôle d’intégrité du PC » » | f56 |
| « Son installateur pèse environ 14 Mo (taille relevée le 30 novembre 2026) » | relevé HTTP (voir Décisions), sans renvoi |
| « sur une connexion limitée, il peut te coûter des frais » | f12 |
| « L'ESU… jusqu'au 12 octobre 2027 » | f13, f14, f23 |
| « Il demande un compte administrateur et la dernière mise à jour installée… compte enfant » | f16, f17, f18, f19 |
| « un lien d'inscription apparaît dans Windows Update » | f21 |
| « Les modalités varient selon les régions » | f28 |
| « Aux États-Unis, l'inscription est gratuite si tu synchronises… 30 USD plus taxes (relevé de novembre 2026) » | f24, f26 |
| « La synchronisation stocke tes données en ligne, sur ton compte Microsoft » | f58 |
| « Ne paie jamais : la formation se suit sans ESU » | règle de la formation |
| « décoche la même case » (erreur 2) | f89 |

### Corrections après la relecture 4 (expert), 30 novembre 2026

Voir `audits/relecture-4-expert.md`. Nouvelle source : `microsoft-connexions-limitees` (f91-f93) ; f94, f95. Plus aucun TODO dans la leçon.
