## Recherche — 2026-11-25

### Décisions
- **Priorité à l'interface graphique (sans terminal).** Comme `pc-pret` est la toute première leçon du module 0.0 et que l'ouverture du terminal n'est enseignée qu'à la leçon 4 (`terminal`), les questions et les sources choisies privilégient les vérifications graphiques (Paramètres Windows, Explorateur de fichiers, À propos de ce Mac, Réglages Système, Paramètres Ubuntu).
- **Couverture des trois systèmes avec priorité à Windows.** La persona Awa (AGENTS.md § 3) travaille sur un PC portable Windows 10 avec 8 Go de RAM et sans GPU, et le programme couvre aussi macOS et Linux. Quatre pages officielles Microsoft couvrent donc Windows (prérequis WSL 2, spécifications de l'appareil, espace disque, erreurs de virtualisation), deux pages Apple couvrent macOS, une page de référence Ubuntu couvre Linux, et la page officielle de VS Code couvre les exigences matérielles et systèmes multi-OS.
- **Sept sources primaires officielles sur huit.** Toutes les pages retenues proviennent de la documentation officielle (Microsoft Learn, Microsoft Support, Apple Support, Visual Studio Code), complétées par le wiki francophone de référence `doc.ubuntu-fr.org/connaitre_son_materiel` afin de couvrir en une seule page l'ensemble des vérifications matérielles et système sous Ubuntu.
- **Vérification systématique des URL exactes.** Chaque URL contenant un identifiant numérique ou un UUID a été vérifiée par une requête dédiée afin d'éviter toute URL tronquée, obsolète ou erronée.

### Écarté
- `https://support.microsoft.com/en-us/windows/enable-virtualization-on-windows-c5584302-6743-4acba-845b-30ff910ce0f1` : écartée car l'UUID affiché dans un premier résumé contenait une anomalie (`4acba` sur 5 caractères) et l'URL complète exacte n'a pas pu être confirmée ; remplacée par `https://learn.microsoft.com/fr-fr/windows/wsl/troubleshooting` (URL canonique vérifiée).
- `https://support.microsoft.com/en-us/windows/free-up-drive-space-in-windows-85529ccb-c6cans-7901-bf20-3011a5d91d0c` : écartée car l'UUID était manifestement invalide (`c6cans`) ; remplacée par l'URL française officielle vérifiée `https://support.microsoft.com/fr-fr/windows/lib%C3%A9rer-de-l-espace-disque-dans-windows-a18fae02-a0fa-8df9-9838-8970f9939de4`.
- `https://support.microsoft.com/en-us/windows/which-version-of-windows-operating-system-am-i-running-628bec99-476a-2c13-5296-9dd081cdd808` : écartée pour respecter la limite de 8 pages, car redondante avec `find-information-about-your-windows-device-f514e763-4a1a-4fea-d131-bb85d9df9618` (qui couvre en plus RAM, processeur et architecture 32/64 bits) et `learn.microsoft.com/fr-fr/windows/wsl/install`.
- `https://support.apple.com/en-us/102867` : écartée après vérification, car cet article porte en réalité sur Apple School Manager et non sur les informations système macOS.
- `https://support.apple.com/fr-fr/guide/mac-help/mchlp1763/mac` : écartée car non retrouvée dans l'index lors de la vérification ; remplacée par `https://support.apple.com/fr-fr/102624` (vérifiée).
- `https://help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr` : écartée au profit de `https://doc.ubuntu-fr.org/connaitre_son_materiel` pour rester à 8 pages, car la page GNOME ne traite que de l'espace disque et pas de la RAM, du processeur ni de la version du système (les anciennes URL GNOME `about-this-computer.html` / `gnome-version.html` ayant été réorganisées).
- Pages de forums, de vidéos ou de sites tiers apparues dans les résultats (`askubuntu.com`, `reddit.com`, `quora.com`, `youtube.com`, `medium.com`, `dell.com`, `guidingtech.com`, `pureinfotech.com`, `simplyused.com`, `winzipsystemtools.com`, `linuxhint.com`, `itarian.com`, `pcworld.com`) : écartées conformément à la règle 3 (priorité absolue aux documentations officielles, exclusion des forums non vérifiés et sites tiers).

### Doutes
- **Vérification du nombre de cœurs CPU et de l'état de virtualisation dans le Gestionnaire des tâches sous Windows :** il faudra vérifier, à la lecture du texte exact de `learn.microsoft.com/fr-fr/windows/wsl/troubleshooting` et `find-information-about-your-windows-device-f514e763-4a1a-4fea-d131-bb85d9df9618`, si ces pages décrivent explicitement comment lire le nombre de cœurs du processeur et l'état « Virtualisation : Activé » dans le Gestionnaire des tâches (onglet Performances > Processeur). Si ce n'est pas le cas, une page Microsoft Support supplémentaire sera nécessaire.
- **Accessibilité technique des pages `support.microsoft.com` et `support.apple.com` :** ces sites utilisent parfois un rendu JavaScript ou des protections anti-robot qui peuvent limiter l'extraction automatique par le pilote ; si une page revient vide ou incomplète, il faudra proposer une alternative (par exemple `learn.microsoft.com` ou `help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr`).
- **Espace disque libre graphique sous Ubuntu :** vérifier à la lecture de `doc.ubuntu-fr.org/connaitre_son_materiel` si elle détaille suffisamment la vérification graphique de l'espace disque *disponible* (et non seulement de la capacité totale) ; sinon, remplacer ou compléter par `https://help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr`.
- **Détail de la RAM et du processeur sur macOS :** vérifier si `https://support.apple.com/fr-fr/109033` mentionne explicitement la lecture de la mémoire vive (RAM) et de la puce/processeur dans « À propos de ce Mac », ou uniquement le nom et le numéro de version de macOS.

## Extraction — 2026-11-25

### Décisions
- **Exclusion de la page en erreur 404 :** `https://support.microsoft.com/windows/find-information-about-your-windows-device-f514e763-4a1a-4fea-d131-bb85d9df9618` n'a pas pu être lue par le pilote (`HTTP Error 404: Not Found`). Elle n'est pas listée dans `sources.yaml` ; les faits `f7` et `f8` tirés de `microsoft-wsl-troubleshooting` couvrent partiellement la question 2 (`Paramètres > Système > À propos`, architecture et numéro de build).
- **Conservation de deux tensions/nuances entre sources Microsoft :**
  1. *Build minimum de Windows pour WSL 2 (`f1` vs `f6`)* : `microsoft-wsl-install` exige Windows 10 version 2004 (build 19041) ou Windows 11 pour la commande simplifiée `wsl --install`, tandis que `microsoft-wsl-troubleshooting` indique le build 18362 minimum pour la commande `wsl --set-version`. Les deux faits sont conservés ; dans la leçon, le seuil de référence pour l'installation en une commande reste Windows 10 version 2004 (build 19041) ou Windows 11.
  2. *Compression du lecteur système sous Windows 10 (`f32` vs `f14`)* : `microsoft-espace-disque` suggère de compresser le lecteur système (`C:`) pour libérer de la place sous Windows 10, alors que `microsoft-wsl-troubleshooting` précise que les fichiers de disque virtuel de WSL 2 doivent rester décompressés et déchiffrés sous peine d'échec. Les deux faits sont gardés pour avertir l'apprenant de ne pas activer la compression sur le lecteur ou le dossier WSL.
- **Croisement VS Code et Apple pour macOS (`f20` + `f34`) :** la page officielle VS Code indique la prise en charge des versions de macOS encore couvertes par les mises à jour de sécurité Apple (en général la dernière et les deux précédentes), et la page Apple du 20 novembre 2026 donne les trois versions les plus récentes à cette date (`macOS 27 Golden Gate`, `macOS Tahoe 26`, `macOS Sequoia 15`).
- **Nettoyage du titre de `microsoft-espace-disque` :** le titre brut relevé dans `pages.yaml` contenait un artefact de bannière de confidentialité (`Vos choix en matière de confidentialité – Icône Désactiver...`) ; le titre propre de la page (`Libérer de l’espace disque dans Windows | Microsoft Support`) a été inscrit dans `sources.yaml`.
- **Fidélité absolue aux citations :** les citations de `microsoft-espace-disque` (`f24`, `f25`) reprennent mot pour mot la traduction automatique fautive de Microsoft (`Pour case activée` pour *To check*) afin de garantir la correspondance exacte avec le texte source ; les affirmations sont rédigées en français correct.
- **Conversion de la date de `vscode-requirements` :** la mention `02/04/2026` sur une page Microsoft en anglais américain a été normalisée en `2026-02-04` (`MM/DD/YYYY`).

### Écarté
- **`https://support.microsoft.com/windows/find-information-about-your-windows-device-f514e763-4a1a-4fea-d131-bb85d9df9618` :** écartée car non lue (`HTTP Error 404`).
- **Stockage iCloud payant dans `apple-stockage-mac`** (forfaits à partir de 0,99 $ USD/mois) : écarté conformément aux règles « coût zéro par défaut » et sans tarif en dollars US ni abonnement (AGENTS.md §§ 4 et 6).
- **Commandes de terminal dans `ubuntu-fr-materiel`** (`lscpu`, `free`, `lshw`, `dmidecode`, `inxi`, `fastfetch`, etc.) et **sections réseau/VPN/Docker/SSH/pare-feu de `microsoft-wsl-troubleshooting`** : écartées car hors périmètre de la leçon `pc-pret` (qui s'effectue avant d'apprendre le terminal et avant d'installer WSL).
- **Outil graphique `Sysinfo` dans `ubuntu-fr-materiel` :** écarté car la page indique elle-même qu'il a disparu des dépôts dès Ubuntu 20.04.
- **Fils d'Ariane corrompus par la traduction automatique dans `microsoft-espace-disque`** (comme `Démarrer>les paramètres>Recommandations de nettoyagedu stockage>système>` ou `Démarrer>Paramètres>Stockagesystème>`) : non retenus comme faits pour éviter d'égarer l'apprenant.

### Doutes
- **Question 2 incomplète (Windows sans terminal — RAM, processeur, version Windows et virtualisation) :** l'échec 404 de `find-information-about-your-windows-device-...` laisse sans source la lecture graphique de la **mémoire vive (RAM installée)**, du **modèle et nombre de cœurs du processeur**, du numéro de **version Windows** (ex. 2004, 22H2) dans `Paramètres > Système > À propos`, ainsi que la vérification graphique de l'état de la **virtualisation** dans le Gestionnaire des tâches (`Performances > Processeur`). *À chercher :* une page Microsoft Support accessible décrivant « À propos » sous Windows 10/11 (par ex. « Quelle version du système d'exploitation Windows j'utilise ») et la page officielle « Activer la virtualisation sur Windows ».
- **Question 5 incomplète (macOS — RAM et processeur/puce) :** `apple-version-macos` (`support.apple.com/fr-fr/109033`) ne mentionne que le nom, le numéro de version et le numéro de build de macOS dans « À propos de ce Mac », sans indiquer comment lire la mémoire vive (RAM) ni la puce/le processeur. *À chercher :* une fiche Apple Support officielle expliquant comment consulter la mémoire et le processeur dans « À propos de ce Mac » ou « Informations système ».
- **Question 6 incomplète et procédure datée (Ubuntu — interface actuelle, espace disque libre et licence) :**
  1. Le chemin graphique cité dans `ubuntu-fr-materiel` (`f43`, `f44` : icône d'engrenage > `Paramètres système` > `Détails` > `Résumé`) correspond à d'anciennes versions d'Ubuntu/Unity (le texte cite Ubuntu 14.04) ; l'intitulé sur Ubuntu Desktop récent (GNOME : `Paramètres > Système > À propos` ou `Paramètres > À propos`) n'est pas confirmé par la page.
  2. La page ne documente pas la vérification graphique de la **capacité et de l'espace disque disponible** sous Ubuntu. *À chercher :* l'aide officielle GNOME en français (`https://help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr`) et la documentation officielle GNOME/Ubuntu sur l'écran « À propos ».
  3. La page est publiée sous licence `CC Attribution-Noncommercial-Share Alike 4.0 International` (clause NonCommercial incompatible avec une réutilisation de texte dans un cours `CC BY-SA 4.0`) : il faudra uniquement s'appuyer sur les faits sans reprendre de formulation.
- **Question 1 — Windows 32 bits et RAM minimale pour WSL 2 :** `vscode-requirements` (`f19`) source explicitement l'exigence Windows 64 bits pour VS Code, mais aucune page Microsoft Learn lue n'énonce directement l'incompatibilité de Windows 32 bits avec WSL 2 ni un seuil minimal de RAM spécifique à WSL 2 (les seuils 4 Go / 8 Go de RAM et 40 Go de disque de la formation proviennent d'`AGENTS.md` § 4 et de `fiche.md`).
- **Ambiguïté mineure de date sur `vscode-requirements` :** la date `02/04/2026` a été lue au format américain `MM/DD/YYYY` (`2026-02-04`), mais sans balise ISO visible dans le texte brut, elle pourrait théoriquement correspondre au 2 avril 2026.


## Plan — 2026-11-25

### Décisions
- **Une seule idée nouvelle centrée sur le diagnostic graphique sans terminal :** toute la leçon porte sur la vérification préalable du PC (système et version/build, architecture 64 bits, matériel de base, espace disque libre sur le lecteur principal). Comme `pc-pret` est la première leçon du module (`notions_prealables: []`) et que le terminal n'apparaît qu'en leçon 4 (`terminal`), l'exemple ne contient aucun code (`langage: aucun`, `executable: false`).
- **Ancrage sur le fil rouge et fidélité stricte aux faits de `sources.yaml` :** le problème de départ et l'exemple suivent Moussa à Bamako sur son PC portable d'occasion Windows 10 avant d'entamer son forfait mobile, en ne citant que les chemins d'interface et critères effectivement prouvés dans `sources.yaml`. Le mini-exercice utilise 300 Mo libres sur `C:` (inférieur aux `< 500 Mo` de VS Code, `f17`) et un build 17763 (inférieur au build 19041, `f1`) pour que toute la correction s'appuie sur des faits sourcés.
- **Priorité à Windows tout en couvrant macOS et Ubuntu :** Windows 10/11 reste le chemin détaillé principal (persona Awa, fil rouge Moussa), complété par macOS et Ubuntu afin de couvrir l'ensemble des lecteurs et d'exploiter toutes les sources validées dans `sources.yaml`.
- **Séparation claire avec les leçons du chapitre 2 :** la mise à jour système (`f16`, `f35`) n'est évoquée qu'en redirection vers la leçon `mettre-a-jour-systeme`, et les détails d'installation ou de dépannage de WSL sont laissés à la leçon `wsl`.
- **Trois termes nouveaux fondateurs (`RAM`, `système d'exploitation`, `processeur`) :** bien que la fiche indique « aucun » pour `pc-pret` (tout en portant un `TODO(vérifier)` sur le vocabulaire des notions ajoutées par l'audit), ces trois termes sont au cœur de l'objectif O1 et respectent la limite de 3 termes nouveaux (`docs/guide-pedagogique.md` § 3.1).

### Écarté
- **Un exemple de code Python ou Bash (`langage: python` / `bash`) :** écarté car ni Python ni le terminal ne sont encore enseignés (`notions_prealables: []`).
- **Les faits `f3`, `f4`, `f6` (`wsl --install`, Ubuntu par défaut, `wsl --set-version` build 18362) et `f10`–`f13` (erreurs `0x80070003` / `0x80370102`, activation de la virtualisation dans le BIOS, conflit VMware/VirtualBox) :** écartés de `pc-pret` car ils concernent des commandes de terminal et le dépannage lors de l'installation de WSL (chapitre 2, leçon `wsl`). Les inclure ici introduirait une seconde idée complexe avant que le terminal soit connu.
- **Le terme `build` dans `termes_nouveaux` :** écarté pour ne pas entrer en conflit avec `build (le)` déjà présent dans `docs/glossaire.md` avec un autre sens (étape qui prépare le code, module 0.2). À la rédaction, « numéro de build » sera simplement expliqué en français courant dans le texte.
- **Faire de la libération d'espace disque une seconde notion complète :** les conseils de nettoyage (`f26`–`f31`, `f38`–`f41`) sont intégrés brièvement comme suite logique du contrôle de l'espace disque et comme pièges (Corbeille non vidée, compression du lecteur `C:`) pour conserver une seule idée nouvelle.

### Doutes
- **Faits manquants dans `sources.yaml` pour couvrir complètement O1 à la rédaction (hérités de l'extraction) :**
  1. *Lecture graphique de la RAM et du processeur sous Windows 10/11* : à la suite de l'erreur 404 sur Microsoft Support lors de l'extraction, `sources.yaml` ne source que `Type de système` et `Build du système d'exploitation` dans `Paramètres > Système > À propos` (`f7`, `f8`), pas les champs exacts affichant la mémoire vive (RAM) ni le processeur. Sans source complémentaire avant la rédaction, il faudra utiliser `TODO(vérifier)` pour ces champs exacts.
  2. *Lecture graphique de la RAM et du processeur/puce sur Mac* : `apple-version-macos` (`f33`) ne documente que le nom, la version et le build de macOS dans `À propos de ce Mac`, pas la RAM ni le processeur.
  3. *Chemin graphique GNOME récent et espace disque libre sous Ubuntu* : `ubuntu-fr-materiel` (`f43`, `f44`) décrit l'ancien chemin Unity (`Paramètres système > Détails`) et ne documente pas la vérification graphique de l'espace disque disponible sous Ubuntu (de plus, sa licence `CC BY-NC-SA 4.0` interdit toute reprise de formulation). Une page officielle GNOME/Ubuntu récente sur « À propos » et la capacité disque serait utile avant la rédaction.
- **Distinction entre seuils de la formation et seuils sourcés :** `sources.yaml` ne contient que les recommandations officielles de VS Code (`1,6 GHz`, `1 Go de RAM`, `< 500 Mo` sur disque, `f17`–`f18`), et non les seuils globaux de la formation (`4 Go` / `8 Go` de RAM, `40 Go` de disque, 4 cœurs issus d'`AGENTS.md` § 4 et de `fiche.md`). À la rédaction, il faudra présenter clairement les seuils de la formation comme des règles du parcours, distinctes des chiffres sourcés d'éditeurs.
- **Frontière entre « vérifier son PC » et « libérer de la place » :** la 5e étape de l'explication traite brièvement la libération d'espace disque. Si cela semble proche d'une deuxième idée ou menace la cible de 300 à 800 mots par notion, on pourra la réduire à un court encadré `<Astuce>` lors de la rédaction.
- **Ajout de `RAM`, `système d'exploitation` et `processeur` dans `docs/glossaire.md` :** ces trois termes ne figurent pas encore dans `docs/glossaire.md` et la fiche indiquait « aucun » terme prévu pour `pc-pret`. À confirmer avant la rédaction : soit on les ajoute à `docs/glossaire.md` en même temps que le cours, soit on laisse `termes_nouveaux` vide pour cette première leçon.


## Rédaction — 2026-11-25

### Décisions
- **Structure concise fidèle à `plan.yaml` et au rythme pédagogique :** la notion suit l'enchaînement problème de départ (Moussa à Bamako et son forfait mobile) → analogie du chauffeur de car → quatre points à vérifier → critères officiels → chemins graphiques par système → réflexes en cas de blocage → `<Attention>` unique sur les quatre pièges → `<Exemple>` de Moussa → `<MiniExercice id="pc-pret-1">` avec `<Solution>`.
- **Aucun bloc de code :** conforme à `plan.yaml` (`langage: aucun`, `executable: false`), car ni le terminal ni Python ne sont encore enseignés (`pc-pret` est la première leçon du module 0.0).
- **Respect strict des contraintes de longueur et de lisibilité :** texte calibré autour de 690 mots (dans la cible 300–800 mots), phrases courtes (20 mots au plus), paragraphes de 5 phrases au plus, tutoiement constant, absence de `<` et `{` hors balises, et utilisation de flèches `→` dans les chemins d'interface pour plus de clarté sur petit écran.
- **Introduction des trois termes nouveaux selon `docs/guide-pedagogique.md` § 3.1 :** chaque terme est introduit après son explication simple : **système d'exploitation** (*operating system*) et **processeur** (*processor*) en catégorie B, **RAM** (en français : mémoire vive) en catégorie A.
- **Traçabilité et reformulation intégrale :** tous les faits vérifiables proviennent de `sources.yaml` avec leurs renvois `[^id]` et les 7 sources formatées en liens Markdown en bas de fichier. Les formulations de toutes les sources, en particulier `ubuntu-fr-materiel` (licence `CC BY-NC-SA 4.0`), ont été entièrement réécrites.

### Écarté
- **Libellés graphiques de la RAM et du processeur sous Windows 10/11 et sur Mac, et vérification graphique du disque libre sous Ubuntu :** écartés du texte car absents de `sources.yaml` (conformément à la règle 1 : ne pas affirmer de fait sans source lue).
- **Seuils matériels globaux de la formation (4 Go / 8 Go de RAM, 40 Go de disque, 4 cœurs) :** non affirmés comme faits externes dans la leçon car absents de `sources.yaml` et non prévus dans l'explication de `plan.yaml` (seuls les prérequis sourcés de WSL 2 et VS Code sont cités).
- **Commandes de terminal et dépannage WSL (`f3`, `f4`, `f6`, `f10`–`f13`) :** laissés au chapitre 2 (`wsl`) comme décidé dans `plan.yaml`, pour garder une seule idée nouvelle.
- **Définition formelle de `build` comme terme de vocabulaire :** évitée pour ne pas contredire l'entrée `build` (module 0.2) de `docs/glossaire.md` ; l'expression « numéro de build » est utilisée en contexte.

### Doutes
- **Couverture partielle de l'objectif O1 faute de sources sur trois points :** sans source dans `sources.yaml` pour lire la RAM et le processeur sous Windows/Mac ni l'espace disque libre sous Ubuntu, un apprenant qui veut vérifier sa mémoire vive sous Windows ou son disque sous Ubuntu ne dispose pas du chemin exact dans cette leçon. Une recherche complémentaire (pages Microsoft Support, Apple Support et aide GNOME) reste souhaitable avant la publication.
- **Chemin Ubuntu potentiellement daté (`Paramètres système → Détails`) :** seul chemin sourcé dans `sources.yaml` (`ubuntu-fr-materiel`), issu d'anciennes versions Unity ; sur Ubuntu Desktop récent (GNOME), l'intitulé réel peut différer et mériterait une source officielle GNOME/Ubuntu à jour.
- **Écart entre seuils VS Code (`1 Go de RAM`, `< 500 Mo`) et besoins réels de la formation (`4 Go` / `8 Go` de RAM, `40 Go` de disque) :** ces chiffres officiels rassurent sur le matériel modeste, mais il faudra rappeler dans le cadre du chapitre 1 ou par une note validée que la suite du parcours demande davantage de RAM et de disque.
- **Cohérence du vocabulaire avec `docs/glossaire.md` et `fiche.md` :** `RAM`, `système d'exploitation` et `processeur` ne figurent pas encore dans `docs/glossaire.md` et `fiche.md` indique « aucun » terme prévu pour `pc-pret` ; à harmoniser lors de la relecture ou de l'assemblage du chapitre.


## Recherche (reprise après relecture 1) — 2026-11-25

### Décisions
- **Correction ciblée des blocages et défauts majeurs de la relecture 1 dans la limite de 8 pages :**
  1. Remplacement de la page Microsoft Support en erreur 404 (`find-information-about-your-windows-device-...`) par la page officielle vérifiée `https://support.microsoft.com/en-us/windows/which-version-of-windows-operating-system-am-i-running-628bec99-476a-2c13-5296-9dd081cdd808` (Paramètres > Système > À propos, `Windows + I`, spécifications Windows et appareil).
  2. Ajout de `https://support.microsoft.com/en-us/windows/enable-virtualization-on-windows-c5578302-6e43-4b4b-a449-8ced115f58e1` pour sourcer la vérification sans terminal de la virtualisation dans le Gestionnaire des tâches (`Performances > Processeur > Virtualisation`) et son activation dans le BIOS/UEFI (défaut majeur #7).
  3. Ajout de `https://learn.microsoft.com/fr-fr/lifecycle/announcements/windows-10-end-of-support` pour disposer d'une source primaire officielle sur la fin de prise en charge de Windows 10 au 14 octobre 2025 et les mises à jour de sécurité étendues ESU (défaut majeur #11).
  4. Remplacement du wiki `doc.ubuntu-fr.org/connaitre_son_materiel` (interface Unity Ubuntu 14.04 périmée, licence `CC BY-NC-SA 4.0`, absence de vérification d'espace disque) par la documentation officielle GNOME en français `https://help.gnome.org/users/gnome-help/stable/disk-capacity.html.fr` (bloquant #1 et mineur #17).
  5. Ajout de `https://support.apple.com/fr-fr/116943` pour sourcer la lecture de la puce Apple Silicon ou du processeur Intel dans `À propos de ce Mac` (bloquant #1).
- **100 % de sources primaires officielles et vérification stricte par identifiant exact :** les 8 pages retenues proviennent exclusivement de documentations officielles (Microsoft Learn, Microsoft Support, Visual Studio Code, Apple Support, GNOME Help). Chaque UUID Microsoft ou identifiant Apple a été vérifié par une recherche entre guillemets avant d'être inscrit.
- **Couverture redondante de chaque question :** les 4 questions (hors règles internes de la formation issues d'`AGENTS.md` et `fiche.md`) disposent chacune de **3 pages candidates** (`repond_a`), au-dessus du minimum requis de 2 pages.

### Écarté
- **URL et identifiants non confirmés ou invalides détectés par vérification entre guillemets :**
  - `c5584302` (`enable-virtualization-on-windows-c5584302-...`), `f3994532-6014-9989-1300-fe391ff14022`, `f399479b-252f-b44c-9745-f09c2125bb27` : identifiants introuvables sur `support.microsoft.com`.
  - `support.apple.com/.../mh35565` (porte en réalité sur les comptes Internet), `mchlr8282928`, `sysprf35536`, `mchlp2597`, `102857` (introuvables sur `support.apple.com`), `HT214952` (code produit tiers hors Apple), `102886` (porte sur la réinitialisation d'un iPhone).
- **`https://doc.ubuntu-fr.org/connaitre_son_materiel` :** écartée car elle décrit l'ancien chemin Unity (Ubuntu 14.04), ne couvre pas l'espace disque disponible et est publiée sous `CC BY-NC-SA 4.0`.
- **Pages officielles vérifiées mais non retenues pour respecter le plafond de 8 pages :**
  - `https://learn.microsoft.com/fr-fr/windows/wsl/install` (déjà lue au tour 1 dans `pages/` ; `wsl/troubleshooting` couvre le build 18362 et la relecture 1 autorise de présenter le build 19041 comme choix de la formation).
  - `https://support.microsoft.com/en-us/windows/update-windows-3c5ae7fc-9fb6-9af1-1984-b5e0412c556a` (chemins Windows Update sous Windows 10 et 11).
  - `https://support.microsoft.com/en-us/windows/keyboard-shortcuts-in-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec` (raccourcis clavier `Win + I`, `Win + E`).
  - `https://support.apple.com/fr-fr/109033` (versions récentes de macOS, déjà lue au tour 1), `https://support.apple.com/fr-fr/102624` (stockage Mac, déjà lue au tour 1) et `https://support.apple.com/fr-fr/108382` (chemin complet de Mise à jour de logiciels sur Mac).
  - `https://help.gnome.org/users/gnome-help/stable/gnome-version.html.fr` (chemin GNOME récent `Paramètres > Système > À propos`).
- **Forums, pages Q&A, vidéos et sites tiers** (`learn.microsoft.com/answers/...`, `reddit.com`, `youtube.com`, `bluestacks.com`, `licengo.com`, `assistouest.fr`, `licencehouse.com`, `windowsdigitals.com`, `geeksforgeeks.org`, `avg.com`, `avast.com`, `laptopspirit.fr`, `betaprofile.dev`, `install.guide`, `wikipedia.org`) : écartés conformément à la règle 3.

### Doutes
- **Champ exact de la RAM et du processeur sous Windows dans `628bec99` :** il faudra vérifier dans le texte exact téléchargé par le pilote si `which-version-of-windows-operating-system-am-i-running-628bec99-476a-2c13-5296-9dd081cdd808` cite explicitement les champs `Installed RAM` et `Processor` sous `Device specifications` (et pas uniquement la version/build et l'architecture 32/64 bits). Si la RAM ou le processeur y manquent, une source Microsoft complémentaire ou un `TODO(vérifier)` sera nécessaire.
- **Éléments laissés hors du plafond de 8 pages si les pages du tour 1 ne sont pas conservées :** le choix de 8 pages pour couvrir trois systèmes d'exploitation a obligé à écarter les pages dédiées aux chemins exacts de `Windows Update` (`3c5ae7fc...`), de `Mise à jour de logiciels` sur Mac (`108382`), du panneau GNOME récent `Paramètres > Système > À propos` (`gnome-version.html.fr`), du stockage et des versions Mac (`102624`, `109033`) ainsi que de la lecture de la RAM sur Mac (aucune page Apple dédiée avec URL exacte vérifiable n'ayant été confirmée). Si le pilote repart de zéro sans conserver `pages/` du tour 1, les points non couverts par les 8 pages lues devront porter un `TODO(vérifier)` explicite lors de la rédaction.
- **Compatibilité de macOS 27 (Golden Gate) réservée aux Mac Apple Silicon :** mentionnée uniquement sur des sources secondaires lors des recherches (`wikipedia.org`, `laptopspirit.fr`, `install.guide`) ; aucune page officielle Apple dédiée à la compatibilité de macOS 27 n'a pu être confirmée avec une URL vérifiable. À garder en `TODO(vérifier)` tant qu'une source primaire Apple n'est pas lue.
- **Extraction automatique des pages `support.microsoft.com` en anglais (`628bec99`, `c5578302`) et `help.gnome.org` :** vérifier au retour du pilote que le texte complet est bien récupéré sans erreur HTTP ni troncature liée au rendu JavaScript.


## Correction 1 — 2026-11-25

### Décisions
- **Diagnostic des 7 bloquants (`source-non-lue-dans-trace`) et de l'alerte `doute-disparu` :** les 8 pages proposées dans `candidats.yaml` ont toutes été téléchargées sans erreur par le pilote (`8/8 page(s) lue(s) par le pilote`). Les 7 bloquants (`microsoft-wsl-install`, `microsoft-wsl-troubleshooting`, `vscode-requirements`, `microsoft-espace-disque`, `apple-version-macos`, `apple-stockage-mac`, `ubuntu-fr-materiel`) portent exclusivement sur les 7 sources de l'ancien `sources.yaml` (cycle v1, avant la relecture 1), resté présent dans le dossier `pc-pret/` lors de la reprise à l'étape `recherche`. De même, l'alerte `doute-disparu` contrôle l'ancien `lecon.mdx` (v1) alors que la tâche `recherche` interdit de modifier la leçon.
- **Vérification du texte réel des 5 nouvelles pages déjà téléchargées dans `pages/` :** la lecture de `d131ec122a9bc671.txt` (`628bec99`), `467d46c562ab162c.txt` (`c5578302`), `ce8912d9bebe67a8.txt`, `30638382a356f0e3.txt` et `e5645210f0739f7e.txt` a confirmé que les 5 pages sont complètes et exploitables, mais a révélé deux imprécisions dans les justifications `pourquoi` de `candidats.yaml` :
  - `628bec99` (`Find information about your Windows device`) documente bien `Right-click Start > Windows Settings > System > About` (édition, version, type de processeur, quantité de RAM installée, 32/64 bits), `System > Storage` et la fin de support de Windows 10 au 14 octobre 2025, mais ne mentionne pas `Windows + I`, `build`, `winver` ni `msinfo32`. Son champ `pourquoi` a été corrigé et `repond_a` mis à jour en `[1, 2, 3]`.
  - `c5578302` (`Enable Virtualization on Windows`) documente l'accès UEFI/BIOS (`Settings > System > Recovery` sous Windows 11, `Update & Security > Recovery` sous Windows 10), les liens fabricants et `Virtual Machine Platform`, mais ne documente pas la vérification dans le Gestionnaire des tâches (`Performances > Processeur > Virtualisation`). Son champ `pourquoi` a été corrigé en conséquence.
- **Ajout des nouvelles requêtes de recherche dans `candidats.yaml` :** les 4 requêtes ciblées effectuées sur `learn.microsoft.com` / `support.microsoft.com` pour tenter de trouver une URL directe documentant la vérification de la virtualisation dans le Gestionnaire des tâches ont été ajoutées à la liste `recherches`.

### Écarté
- **Modifier ou supprimer `sources.yaml` ou `lecon.mdx` (v1) :** écarté car strictement interdit par la règle 6 (« N'écris que dans les fichiers indiqués par la tâche » : seuls `candidats.yaml` et `journal.md` peuvent être écrits à l'étape `recherche`).
- **Réintroduire les anciennes URL v1 (`doc.ubuntu-fr.org/connaitre_son_materiel`, etc.) dans `candidats.yaml` pour tenter de satisfaire les 7 bloquants :** écarté car cela contredirait la relecture 1 (défauts #1, #6, #17 sur `ubuntu-fr-materiel`) et reviendrait à contourner le symptôme au lieu de signaler la vraie cause (présence de l'ancien `sources.yaml` v1 pendant le contrôle de `recherche`).
- **Remplacer `c5578302` par une URL devinée pour le Gestionnaire des tâches :** les 4 recherches `search_web` sur `learn.microsoft.com` et `support.microsoft.com` n'ayant renvoyé que des URL de redirection sans URL canonique vérifiable, aucune URL n'a été inventée.
- **Corriger les 7 alertes `action-refusee` :** elles proviennent des traces cumulées des sessions précédentes, qui ne sont pas modifiables ; aucune action refusée n'a été produite lors de cette correction.

### Doutes
- **Blocage structurel du contrôle de traces sur cette reprise :** tant que le pilote conserve et vérifie l'ancien `sources.yaml` (v1) et l'ancien `lecon.mdx` (v1) pendant l'étape `recherche`, les 7 bloquants `source-non-lue-dans-trace` et l'alerte `doute-disparu` ne peuvent pas disparaître par une modification de `candidats.yaml`. Une intervention côté pilote/mainteneur est nécessaire (nettoyage ou archivage des artefacts v1 avant reprise de `recherche`, ou limitation de la vérification `source-non-lue-dans-trace` aux étapes post-extraction).
- **Vérification sans terminal de la virtualisation dans le Gestionnaire des tâches (`Performances > Processeur > Virtualisation`) :** absente du texte exact de `467d46c562ab162c.txt` (`c5578302`) et aucune URL directe Microsoft Learn/Support confirmée n'a été remontée par `search_web`. À couvrir par `TODO(vérifier)` lors de la rédaction si aucune source primaire dédiée n'est ajoutée d'ici là.
- **Points déjà signalés hors plafond de 8 pages :** si l'extraction v2 ne repart que des 8 pages de `pages.yaml`, les points non couverts par ces 8 pages (chemins exacts de `Windows Update`, de `Mise à jour de logiciels` sur Mac, raccourcis `Win + I` / `Win + E`, panneau GNOME `Paramètres > Système > À propos`, lecture de la RAM sur Mac, restriction Apple Silicon pour macOS 27) devront porter un `TODO(vérifier)` explicite à la rédaction.


## Correction 2 — 2026-11-25

### Décisions
- **Vérification du texte exact des 3 pages restantes déjà présentes dans `pages/` :** lecture complète des passages utiles de `1fb1311d1d11edb0.txt` (`microsoft-wsl-troubleshooting`), `1ae9f9f11dfbedac.txt` (`vscode-requirements`) et `7d7b1b035a12f32f.txt` (`microsoft-espace-disque`). Les 8 pages de `candidats.yaml` sont désormais toutes vérifiées sur leur texte exact téléchargé par le pilote (`8/8`), et leurs champs `pourquoi` et `repond_a` sont confirmés exacts (aucune inexactitude détectée sur ces 3 entrées).
- **Diagnostic précis de la cause racine des 7 bloquants `source-non-lue-dans-trace` :** `outils/production/traces.py` (lignes 154 et 203–217) analyse les seules traces `recherche-*.jsonl`, compare les fichiers ouverts dans ces traces à `pages.yaml` (qui contient les 8 pages v2), puis exige que toutes les URL présentes dans `sources.yaml` apparaissent dans ces lectures. Or `sources.yaml` est un artefact résiduel du cycle v1 (avant la relecture 1) contenant 7 anciennes URL :
  - 3 URL communes avec `candidats.yaml` v2 (`microsoft-wsl-troubleshooting`, `vscode-requirements`, `microsoft-espace-disque`), qui n'avaient été lues qu'en v1 pendant `extraction` et viennent d'être relues et vérifiées dans cette session ;
  - 4 URL absentes de `candidats.yaml` v2 et de `pages.yaml` v2 (`microsoft-wsl-install`, `apple-version-macos`, `apple-stockage-mac`, `ubuntu-fr-materiel`), dont `doc.ubuntu-fr.org/connaitre_son_materiel` explicitement écartée suite à la relecture 1 (défauts #1, #6 et #17 : chemin Unity Ubuntu 14.04 périmé, pas d'espace disque, licence `CC BY-NC-SA 4.0`).
- **Deux recherches supplémentaires ciblées sur `learn.microsoft.com` (anglais et français) pour la virtualisation dans le Gestionnaire des tâches :** ajoutées à la liste `recherches` dans `candidats.yaml`. Les résultats `search_web` ne renvoient que des liens de redirection Vertex AI sans URL canonique vérifiable ; aucune URL n'a donc été devinée ni substituée à `c5578302`.

### Écarté
- **Modifier ou supprimer `sources.yaml` (v1), `lecon.mdx` (v1) ou `outils/production/traces.py` :** écarté, car strictement interdit par la règle absolue 6 (« N'écris que dans les fichiers indiqués par la tâche. Ne modifie jamais un test pour le faire passer, ni un fichier de contrôle »).
- **Réintroduire les 4 anciennes URL de `sources.yaml` v1 (dont `doc.ubuntu-fr.org/connaitre_son_materiel`) dans `candidats.yaml` pour faire disparaître les 4 bloquants restants :** écarté, car cela contournerait le symptôme au lieu de traiter la cause, ferait dépasser le plafond de 8 pages (ou obligerait à retirer les nouvelles sources exigées par la relecture 1) et réintroduirait une source périmée en `CC BY-NC-SA 4.0` explicitement critiquée en relecture 1.
- **Traiter rétroactivement les 8 alertes `action-refusee`, les 3 alertes `doute` et l'alerte `doute-disparu` :** ces alertes proviennent soit des traces cumulées des sessions `recherche` antérieures (non modifiables), soit de la présence de l'ancien `lecon.mdx` v1 que la tâche `recherche` interdit d'éditer. Aucune action refusée n'a été générée lors de cette Correction 2.

### Doutes
- **Blocage structurel confirmé nécessitant une intervention du pilote / mainteneur :** les 4 bloquants `source-non-lue-dans-trace` portant sur `microsoft-wsl-install`, `apple-version-macos`, `apple-stockage-mac` et `ubuntu-fr-materiel` ne peuvent pas disparaître tant que l'ancien `sources.yaml` (v1) reste présent dans `pc-pret/` pendant le contrôle de l'étape `recherche` (ou tant que `traces.py` vérifie `sources.yaml` dès l'étape `recherche`). Une escalade au mainteneur est nécessaire pour archiver/nettoyer les artefacts v1 (`sources.yaml`, `lecon.mdx`) avant reprise du cycle v2 ou ajuster `traces.py`.
- **Vérification de la virtualisation dans le Gestionnaire des tâches (`Performances > Processeur > Virtualisation`) :** toujours sans URL canonique Microsoft vérifiée (les liens retournés par `search_web` sont des redirections opaques) ; à marquer `TODO(vérifier)` lors de la rédaction si aucune source primaire n'est ajoutée d'ici là.
- **Points hors plafond de 8 pages :** les mêmes réserves qu'en Correction 1 s'appliquent pour l'étape suivante (chemins exacts de `Windows Update`, de `Mise à jour de logiciels` sur Mac, raccourcis `Win + I` / `Win + E`, panneau GNOME `Paramètres > Système > À propos`, lecture de la RAM sur Mac, restriction Apple Silicon pour macOS 27).


## Extraction (reprise après relecture 1) — 2026-11-25

### Décisions
- **Extraction complète des 8 pages lues de `pages.yaml` (47 faits `f1`–`f47`) :** les 8 fichiers du dossier `pages/` ont été ouverts et lus intégralement avant toute rédaction de `sources.yaml`. Chaque citation est recopiée caractère par caractère (y compris apostrophes typographiques `’` et espaces insécables) afin de correspondre exactement au texte extrait par le pilote.
- **Conservation explicite de la contradiction sur la compression du lecteur système (`f39` vs `f9`–`f10`) :** `microsoft-espace-disque` (`f39`) propose de compresser le lecteur du système d'exploitation sous Windows 10 pour gagner de la place lors des mises à jour, alors que `microsoft-wsl-troubleshooting` (`f9`, `f10`) indique que les fichiers de disque dur virtuel de WSL 2 doivent rester décompressés et déchiffrés sous peine d'échec. Les deux faits sont conservés séparément afin que la leçon avertisse l'apprenant sans déformer la page Microsoft sur l'espace disque (relecture 1 #5).
- **Couverture directe des bloquants et majeurs de la relecture 1 déjà présents dans les 8 pages :**
  - Lecture graphique sous Windows 10/11 du processeur, de la RAM installée, de l'architecture 32/64 bits, de l'édition/version et du stockage (`microsoft-infos-appareil-windows`, `f21`–`f25`).
  - Fin de support de Windows 10 au 14 octobre 2025, absence de mises à jour gratuites via Windows Update et mention du programme ESU (`microsoft-fin-support-windows10` `f17`–`f19`, `microsoft-infos-appareil-windows` `f20`), croisées avec l'exigence de Windows client 64 bits pris en charge pour VS Code (`vscode-requirements`, `f13`).
  - Erreur WSL 2 `0x80370102`, activation de la virtualisation dans le BIOS/UEFI et case « Plateforme de machine virtuelle » (`microsoft-wsl-troubleshooting` `f6`–`f8`, `microsoft-activer-virtualisation` `f26`–`f31`).
  - Distinction puce Apple Silicon / processeur Intel dans `À propos de ce Mac` (`apple-puce-mac`, `f40`–`f42`) et vérification graphique de l'espace disque libre sous Ubuntu/GNOME (`gnome-espace-disque`, `f43`–`f47`, sous licence `CC BY-SA 3.0 Unported`).
  - Fidélité aux formulations prudentes des sources : lecteur système « en général C: » (`f5`), « peut ralentir… ou des problèmes » (`f32`), « en général la dernière version et les deux précédentes » pour macOS (`f14`), et seuils VS Code distingués des règles de la formation (`f11`–`f12`, `f15`–`f16`).
- **Ajout d'une question 5 (`questions_sans_source: [5]`) et de 7 pages officielles vérifiées dans `candidats.yaml` :** pour combler les points de la relecture 1 que le plafond initial de 8 pages en phase `recherche` avait laissés de côté (build 19041 pour `wsl --install`, chemins exacts de `Windows Update` sous Windows 10/11, raccourcis `Win + I` / `Win + E`, stockage et versions macOS, chemin complet « Mise à jour de logiciels » sur Mac, et panneau GNOME récent `Paramètres > Système > À propos`), 7 URL officielles vérifiées ont été ajoutées à `candidats.yaml` pour lecture par le pilote au tour suivant.
- **Nettoyage des titres et fidélité des citations :** les artefacts de bannière de confidentialité ont été retirés des titres de `microsoft-infos-appareil-windows`, `microsoft-activer-virtualisation` et `microsoft-espace-disque` ; les citations `f33` et `f34` conservent mot pour mot la traduction automatique de Microsoft (`Pour case activée`) tandis que les affirmations sont formulées en français correct. La date `02/04/2026` de `vscode-requirements` a été normalisée en `2026-02-04`.

### Écarté
- **Chemin Windows Update fautif dans `microsoft-wsl-troubleshooting` (ligne 844 : `Paramètres, Mises à jour, puis en cliquant sur « Rechercher les mises à jour »`) :** écarté car la relecture 1 (#6) a montré que cet intitulé n'existe ni sous Windows 10 ni sous Windows 11 ; remplacé par la demande de lecture de `support.microsoft.com/en-us/windows/update-windows-3c5ae7fc-9fb6-9af1-1984-b5e0412c556a` (question 5).
- **Sections avancées de `microsoft-wsl-troubleshooting`** (réseau NAT/miroir, VPN, pare-feu d'entreprise, OpenSSH, Docker Desktop, vidage mémoire, commandes PowerShell/Bash) : écartées car hors périmètre de la leçon `pc-pret` (préalable au terminal et à l'installation de WSL).
- **Fils d'Ariane corrompus par traduction automatique dans `microsoft-espace-disque`** (`Démarrer>les paramètres>Recommandations de nettoyagedu stockage>système>`, `Démarrer>Paramètres>Stockagesystème>`) et recommandations OneDrive cloud : écartés pour ne pas égarer l'apprenant ni encourager une dépendance cloud coûteuse en forfait mobile.
- **URL non vérifiée avec UUID invalide apparue dans un résumé web (`3cf5aec1-a9ef-fe9fc192-257p-4af9-9acb-1f2cdf0ffb7ad`) :** écartée immédiatement car l'identifiant contenait un caractère non hexadécimal (`p`).

### Doutes
- **Question 5 en attente de lecture par le pilote (`questions_sans_source: [5]`) :** les 7 pages officielles ajoutées dans `candidats.yaml` (`wsl/install`, `update-windows-3c5ae7fc...`, `keyboard-shortcuts-in-windows-dcc61a57...`, `support.apple.com/fr-fr/102624`, `108382`, `109033`, `help.gnome.org/users/gnome-help/stable/gnome-version.html.fr`) doivent être téléchargées par le pilote puis extraites au tour suivant.
- **Vérification sans terminal de la virtualisation dans le Gestionnaire des tâches (`Gestionnaire des tâches > Performances > Processeur > Virtualisation`, sous-point de la question 2 et relecture 1 #7) :** absente des 8 pages lues (`microsoft-activer-virtualisation` ne couvre que l'accès UEFI/BIOS et `Virtual Machine Platform`), et les recherches `search_web` sur `learn.microsoft.com` et `support.microsoft.com` ne retournent que des redirections Vertex AI sans URL canonique vérifiable. À garder en `TODO(vérifier)` lors de la rédaction si aucune source primaire directe n'est fournie.
- **Lecture graphique de la RAM sur Mac et sous Ubuntu/GNOME récent :** `apple-puce-mac` couvre `Puce` / `Processeur` dans `À propos de ce Mac` mais pas explicitement la ligne `Mémoire` (RAM) ; il faudra vérifier dans `gnome-version.html.fr` (une fois lu par le pilote) si la page GNOME mentionne explicitement la RAM et le processeur en plus de la version. À défaut de mention explicite dans une source primaire lue, prévoir un `TODO(vérifier)` à la rédaction.
- **Restriction éventuelle de macOS 27 aux seuls Mac Apple Silicon (relecture 1 #12) :** aucune page officielle Apple dédiée à la liste de compatibilité matérielle de macOS 27 n'a été confirmée par URL directe ; à vérifier dans `support.apple.com/fr-fr/109033` une fois relu ou à signaler en `TODO(vérifier)`.
- **Ambiguïté mineure de date sur `vscode-requirements` :** `02/04/2026` a été lu comme le 4 février 2026 (format américain `MM/DD/YYYY`), mais pourrait théoriquement désigner le 2 avril 2026 en l'absence de date ISO dans le texte brut.


## Correction 1 (extraction) — 2026-11-25

### Décisions
- **Correction du bloquant `nombre-candidats` (15 pages → 12 pages) :** l'ajout de 7 pages au tour précédent avait fait dépasser la limite autorisée de 12 pages dans `candidats.yaml`. Les 7 nouvelles pages ayant toutes été téléchargées par le pilote et lues intégralement dans leur texte exact, les 12 pages les plus complémentaires et non redondantes ont été retenues dans `candidats.yaml` et `sources.yaml` (100 % de sources primaires officielles : Microsoft Learn, Microsoft Support, Visual Studio Code, Apple Support, Projet de documentation GNOME).
- **Correction du bloquant `question-sans-fait` (question 5) :** extraction complète des faits sourcés depuis les 6 nouvelles pages retenues (`microsoft-wsl-install`, `microsoft-windows-update`, `microsoft-raccourcis-windows`, `apple-stockage-mac`, `apple-maj-macos`, `gnome-version-systeme`), portant la base à 57 faits (`f1`–`f57`) et passant `questions_sans_source` à `[]`. Toutes les 5 questions sont désormais couvertes par plusieurs faits sourcés :
  - Seuil `wsl --install` (Windows 10 version 2004 / build 19041 ou Windows 11, renvoi à l'installation manuelle pour les versions antérieures) distingué du build 18362 pour `wsl --set-version` (`f11`–`f13` vs `f1`).
  - Chemins officiels de `Windows Update` sous Windows 11 (`Démarrer > Paramètres > Windows Update`) et Windows 10 (`Démarrer > Paramètres > Mise à jour et sécurité > Windows Update`) (`f26`–`f28`).
  - Raccourcis clavier officiels Windows : `Windows + I`, `Windows + E`, `Windows + Pause`, `Ctrl + Maj + Échap`, `Windows + X` (`f29`–`f33`).
  - Stockage Mac (`Réglages Système > Général > Stockage` sous macOS Ventura 13+, ou `À propos de ce Mac > Stockage`), vidage de Corbeille et disque externe (`f45`–`f47`).
  - Chemin complet `Mise à jour de logiciels` sur Mac (`menu Apple > Réglages Système > Général > Mise à jour logicielle`) et ordre des trois dernières versions majeures (`macOS 27 Golden Gate`, `macOS Tahoe 26`, `macOS Sequoia 15`) (`f48`–`f50`).
  - Panneau GNOME récent `Activités > Paramètres ▸ Système > À propos > Informations sur le système` (`f56`–`f57`).
- **Traitement des alertes du rapport (`action-refusee` et 2 alertes `doute`) :** ces alertes proviennent des traces cumulées des tours précédents (`extraction-1` / `extraction-2`), qui ne sont pas modifiables. Aucune lecture en échec n'a été générée lors de ce tour ; les zones réellement non couvertes par les 12 sources primaires sont listées ci-dessous pour être marquées `TODO(vérifier)` lors de la rédaction.

### Écarté
- **3 pages redondantes retirées de `candidats.yaml` (et non listées dans `sources.yaml`) pour respecter strictement le plafond de 12 pages sans perdre de point critique de la relecture 1 :**
  1. `https://support.microsoft.com/en-us/windows/enable-virtualization-on-windows-c5578302-6e43-4b4b-a449-8ced115f58e1` : redondante avec `microsoft-wsl-troubleshooting` pour l'erreur `0x80370102`, `Plateforme de machine virtuelle` et l'activation de la virtualisation dans le BIOS (`f6`–`f8`), alors qu'elle ne couvrait pas la lecture dans le Gestionnaire des tâches ; l'accès détaillé à l'UEFI relève plutôt de la leçon d'installation `wsl` au chapitre 2.
  2. `https://learn.microsoft.com/fr-fr/lifecycle/announcements/windows-10-end-of-support` : redondante avec `microsoft-infos-appareil-windows` (`f20`) et `microsoft-windows-update` (`f28`), qui sourcent déjà la fin du support gratuit et des correctifs de sécurité de Windows 10 au 14 octobre 2025 ainsi que la recommandation de migrer vers Windows 11.
  3. `https://support.apple.com/fr-fr/109033` : redondante avec `apple-puce-mac` (`menu Apple > À propos de ce Mac`, `f42`–`f43`) et `apple-maj-macos` (liste ordonnée des versions majeures récentes de macOS et gestion des mises à jour, `f48`–`f50`).
- **Stockage payant iCloud dans `apple-stockage-mac`** (`0,99 $ USD/mois`) et **options Windows Insiders / installation hors connexion dans `microsoft-wsl-install`** : écartés (règle coût zéro par défaut et hors périmètre de `pc-pret`).

### Doutes
- **Vérification sans terminal de l'état de virtualisation dans le Gestionnaire des tâches (`Performances > Processeur > Virtualisation`, relecture 1 #7) :** le raccourci `Ctrl + Maj + Échap` ouvrant le Gestionnaire des tâches est sourcé (`f32`), ainsi que l'erreur `0x80370102` et l'activation BIOS (`f6`–`f8`), mais aucune des 12 sources primaires lues ne nomme l'onglet `Performances > Processeur > Virtualisation`. À signaler explicitement par `TODO(vérifier)` lors de la rédaction.
- **Lecture graphique de la RAM (et du processeur sous GNOME / version exacte dans `À propos de ce Mac`) :**
  - Windows : processeur, RAM, 32/64 bits, édition, version et build sont tous sourcés (`f3`, `f4`, `f21`–`f23`).
  - Mac : `Puce` / `Processeur` (`f42`–`f43`), stockage (`f45`) et `Mise à jour de logiciels` (`f48`–`f50`) sont sourcés, mais la ligne `Mémoire` (RAM) dans `À propos de ce Mac` n'est pas citée dans les 12 sources retenues (et le retrait de `109033` laisse sans citation directe la lecture du numéro de version macOS dans `À propos de ce Mac`). À marquer `TODO(vérifier)` si mentionné à la rédaction.
  - Linux (GNOME) : le chemin `Paramètres ▸ Système > À propos > Informations sur le système` (`f56`–`f57`) et l'espace disque libre (`f51`–`f55`) sont sourcés, mais la page GNOME ne détaille pas explicitement les libellés `Mémoire` et `Processeur` affichés dans cette fenêtre. À marquer `TODO(vérifier)` si détaillé à la rédaction.
- **Mention des mises à jour de sécurité étendues (ESU) de Windows 10 et restriction éventuelle de macOS 27 aux Mac Apple Silicon (relecture 1 #11 et #12) :** la fin de support gratuit de Windows 10 au 14 octobre 2025 est sourcée (`f20`, `f28`), mais le programme ESU (retiré avec `windows-10-end-of-support` pour respecter la limite de 12 pages) et l'éventuelle exclusion des Mac Intel pour macOS 27 ne figurent dans aucune des 12 pages retenues : ne pas les affirmer sans `TODO(vérifier)` à la rédaction.


## Plan (reprise après relecture 1) — 2026-11-25

### Décisions
- **Intégration systématique de tous les points de la relecture 1 :**
  - *Bloquants #1 et #2* : ajout d'un encadré « Ce que demande la formation » dès la première étape avec les règles du parcours issues d'`AGENTS.md` § 4 et de `fiche.md` (sans renvoi externe, règle 7), distinguées explicitement du minimum de VS Code seul (`f14`, `f15`) ; couverture graphique complète de la RAM, du processeur, du système 32/64 bits et de l'espace disque sous Windows (`f3`, `f4`, `f21`–`f24`, `f29`, `f30`, `f35`, `f36`), macOS (`f42`, `f43`, `f45`) et Linux/GNOME (`f51`, `f53`, `f56`, `f57`) ; mini-exercice en deux volets faisant relever ces 4 valeurs sur le propre PC d'Awa puis diagnostiquer deux PC d'occasion avec les seuils de la formation (`40 Go` sur `C:`, `8 Go` de RAM, `4 cœurs 64 bits`).
  - *Majeurs #3 à #13* : distinction fidèle entre `build 19041` (`wsl --install`, `f11`, `f13`) et `build 18362` (`wsl --set-version`, `f1`) ; conservation de « en général `C:` » (`f5`) et « en général la dernière et les deux précédentes » pour macOS (`f17`) ; articulation honnête entre la proposition de compression de `C:` dans l'aide Windows 10 (`f41`) et l'obligation de garder les disques virtuels WSL 2 décompressés (`f9`) ; chemins exacts et à jour pour Windows Update Windows 10/11 (`f26`, `f27`), macOS (`f48`, `f50`) et GNOME (`f56`, `f57`) ; ajout du blocage virtualisation/BIOS (`0x80370102`, `f6`–`f8`, `f32`) ; prise en compte de la fin de prise en charge gratuite de Windows 10 au 14 octobre 2025 (`f20`) face à l'exigence VS Code (`f16`) ; précision que `Ubuntu 20.04 / Debian 10` (`f18`) est le seuil de VS Code seul et non celui de la formation (Python 3.11+) ; définition prévue dès la première apparition de tous les termes techniques employés, en préférant « numéro de version (build) » pour ne pas entrer en conflit avec `build` dans `docs/glossaire.md`.
- **Une seule idée nouvelle, sans code ni terminal :** toute la leçon reste centrée sur le diagnostic préalable du PC sans terminal (`notions_prealables: []`, `langage: aucun`, `executable: false`). Aucun numéro de build non sourcé n'est inventé dans l'exemple ni dans le mini-exercice (seuls `18362` issu de `f1` et `19041` issu de `f11` sont utilisés).
- **Transparence immédiate des trous de sources par `TODO(vérifier)` dès le plan :** tous les sous-points non couverts par les 12 sources de `sources.yaml` (chemin exact dans le Gestionnaire des tâches, lignes RAM/version sur Mac et GNOME, ESU Windows 10, restriction éventuelle macOS 27 aux Mac Apple Silicon, procédure de réinstallation 32→64 bits) sont explicitement prévus comme `TODO(vérifier)` pour que la rédaction ne cache aucun doute (règle 5).
- **Conservation de 3 termes nouveaux (`RAM`, `système d'exploitation`, `processeur`) :** au cœur de l'objectif O1 et respectant le plafond de 3 termes nouveaux (`docs/guide-pedagogique.md` § 3.1).

### Écarté
- **9 faits redondants ou hors périmètre de `sources.yaml` (`f10`, `f19`, `f25`, `f28`, `f31`, `f33`, `f44`, `f52`, `f54`) :**
  - `f10` (propriétés avancées du dossier `LocalState` WSL) : relève du dépannage post-installation (chapitre 2, leçon `wsl`) ; `f9` et `f41` suffisent ici.
  - `f19` (RHEL 8, Fedora 36), `f25` (Paramètres de stockage avancés), `f31` (`Windows + Pause`), `f33` (`Windows + X`), `f44` (transition Apple fin 2020), `f52` (Analyseur d'utilisation des disques) et `f54` (application Utilisation) : écartés pour ne pas surcharger une leçon d'entrée destinée à une débutante, les chemins principaux (`f21`, `f24`, `f29`, `f30`, `f35`, `f36`, `f51`, `f53`) étant plus directs et suffisants.
  - `f28` : doublon exact de `f20` (fin de support Windows 10 au 14 octobre 2025).
- **Invention d'un numéro de build Windows 11 dans l'exemple de Moussa :** écartée pour respecter la règle 4 ; l'exemple mentionne « Windows 11 64 bits » sans inventer de build non sourcé.
- **Ajout de `build`, `SLAT`, `WSL`, `terminal` ou `VS Code` dans `termes_nouveaux` :** écarté pour respecter la limite de 3 termes nouveaux par notion et éviter le conflit avec `build` (module 0.2) dans `docs/glossaire.md` ; ces notions sont expliquées brièvement en français courant dans le texte.

### Doutes
- **Points à marquer `TODO(vérifier)` lors de la rédaction faute de source directe dans `sources.yaml` :**
  1. Chemin exact `Performances > Processeur > Virtualisation` dans le Gestionnaire des tâches Windows (seul le raccourci `Ctrl + Maj + Échap` `f32`, l'erreur `0x80370102` et l'activation BIOS `f6`–`f8` sont sourcés).
  2. Libellés exacts affichant la RAM (et le numéro de version macOS) dans `À propos de ce Mac`, ainsi que la RAM et le processeur dans `Informations sur le système` sous GNOME (`f42`, `f43`, `f56`, `f57` ne les nomment pas explicitement).
  3. Situation pratique de Windows 10 en novembre 2026 : programme de mises à jour de sécurité prolongées (ESU) et fonctionnement effectif de VS Code sur Windows 10 hors support gratuit (`f16` et `f20` donnent le cadre officiel, sans trancher sur ESU).
  4. Support de sécurité exact des trois dernières versions de macOS listées en septembre 2026 (`f49`) et compatibilité éventuelle des Mac Intel avec macOS 27 Golden Gate.
  5. Procédure de réinstallation pour passer d'un Windows 32 bits à 64 bits sur un processeur 64 bits (demandée dans la correction du mini-exercice par la relecture 1 #10, mais sans source dédiée dans `sources.yaml`).
  6. Tailles exactes de téléchargement des outils (`1,5 Go` sous Windows, `400 Mo` sous Linux/macOS), déjà marquées `TODO(vérifier)` dans la fiche du module.
- **Équilibre entre exhaustivité et longueur cible (300–800 mots par notion) :** l'intégration de tous les points de la relecture 1 (règles de la formation, 3 OS, virtualisation, mises à jour, espace disque et compression de `C:`) reste cohérente avec une seule idée nouvelle (le bilan préalable du PC), mais demandera une rédaction très synthétique (tableaux ou listes courtes pour macOS et Linux) pour ne pas dépasser la cible de longueur du guide pédagogique.
- **Cohérence avec `docs/glossaire.md` et `fiche.md` :** `RAM`, `système d'exploitation` et `processeur` ne sont pas encore dans `docs/glossaire.md` et la fiche indiquait « aucun » terme prévu pour `pc-pret` ; ils devront être ajoutés au glossaire au moment de la publication du cours.


## Rédaction (reprise après relecture 1) — 2026-11-25

### Décisions
- **Correction intégrale des bloquants et majeurs de la relecture 1 :**
  - Encadré `<Note>` « Ce que demande la formation » placé dès le début avec les règles du parcours issues d'`AGENTS.md` § 4 et de `fiche.md` sans renvoi externe (règle 7), suivi immédiatement de la distinction explicite avec le minimum de VS Code seul (`vscode-requirements`).
  - Couverture sans terminal des quatre points (processeur, RAM, système 32 ou 64 bits / numéro de version, espace disque libre) regroupée par plateforme (Windows 10/11 en priorité, macOS, Linux / GNOME) afin d'éviter toute redondance et de rester dans la cible de 300 à 800 mots tout en gardant chaque phrase à 20 mots au plus.
  - Intégration fidèle de tous les seuils et nuances des sources : `19041` pour `wsl --install` vs `18362` pour WSL 2 en installation manuelle, lecteur système « en général `C:` », fin de support gratuit de Windows 10 au 14 octobre 2025, prudence sur macOS (« en général les trois dernières versions »), distinction Linux VS Code (`Ubuntu Desktop 20.04` / `Debian 10`) vs formation (`Python 3.11+`), blocage virtualisation BIOS (`0x80370102`, `Plateforme de machine virtuelle`, `Ctrl + Maj + Échap`), chemins exacts des mises à jour (Windows 11, Windows 10, macOS) et articulation honnête sur la compression de `C:` (proposée par l'aide Windows 10 mais incompatible avec les disques virtuels WSL 2).
  - Définition en français simple à leur première apparition de chaque terme technique rencontré, avec les trois termes nouveaux prévus par `plan.yaml` (**processeur**, **RAM**, **système d'exploitation**) mis en forme selon `docs/guide-pedagogique.md` § 3.1 et l'expression « numéro de version (build) » pour éviter la collision avec `build` dans `docs/glossaire.md`.
- **Exemple et mini-exercice recalibrés sur les exigences de la formation :** `<Exemple>` suit Moussa à Bamako (`Windows + I`, `Windows + E`, 62 Go sur `C:` comparés aux 40 Go requis) sans aucun renvoi de source ; `<MiniExercice id="pc-pret-1">` fait relever les quatre points sur le propre PC de l'apprenant puis diagnostiquer deux PC d'occasion avec une `<Solution>` distinguant ce qui se corrige par libération d'espace, par mise à jour gratuite (`18362` / Windows 10) et par réinstallation (`32` vers `64 bits`).
- **Transparence totale sur les zones sans source primaire :** les 6 points signalés en doute lors du plan sont tous portés explicitement en `TODO(vérifier):` dans `lecon.mdx` (tailles exactes de téléchargement, ESU et VS Code sur Windows 10 en novembre 2026, lignes RAM/version sur Mac, support de sécurité exact et compatibilité Mac Intel de macOS 27, libellés RAM/processeur sous GNOME, chemin exact dans le Gestionnaire des tâches, procédure de réinstallation 32 vers 64 bits).
- **Sobriété des renvois et lisibilité mobile :** 12 sources primaires officielles de `sources.yaml` citées en liens Markdown en bas de fichier, sans répéter un même renvoi dans un même paragraphe et sans tableau large susceptible de déborder sur écran 360 px.

### Écarté
- **Tableaux multi-colonnes pour comparer les chemins Windows / macOS / Linux ou les PC 1 et PC 2 :** écartés au profit de paragraphes courts et de listes à puces pour éviter tout débordement horizontal sur téléphone (360 × 740, `docs/format-contenu.md` § 8).
- **Blocs de code Python ou commandes de terminal exécutables :** écartés conformément à `plan.yaml` (`langage: aucun`, `executable: false`), le terminal n'étant enseigné qu'en leçon 4 (`terminal`).
- **Affirmer de mémoire les libellés d'interface non présents dans les 12 sources lues** (chemin exact `Performances → Processeur → Virtualisation`, lignes RAM/version sous macOS et GNOME, programme ESU, compatibilité Mac Intel de macOS 27, procédure de réinstallation 32→64 bits) : écarté conformément aux règles 1 et 5, au profit de `TODO(vérifier):`.

### Doutes
- **Points marqués `TODO(vérifier):` dans `lecon.mdx` à confirmer sur sources primaires avant publication :**
  1. Tailles exactes des téléchargements (`1,5 Go` sous Windows, `400 Mo` sous Linux ou macOS).
  2. Statut pratique du programme ESU et du fonctionnement de VS Code sur Windows 10 en novembre 2026.
  3. Chemin exact `Performances → Processeur → Virtualisation` dans le Gestionnaire des tâches Windows.
  4. Libellés exacts affichant la RAM et le numéro de version dans `À propos de ce Mac`, ainsi que la RAM et le processeur dans `Informations sur le système` sous GNOME.
  5. Support de sécurité exact des trois versions macOS listées en septembre 2026 et compatibilité des Mac Intel avec macOS 27 Golden Gate.
  6. Procédure exacte de réinstallation pour passer de Windows 32 bits à 64 bits sur un processeur 64 bits.
- **Harmonie avec `docs/glossaire.md` et `fiche.md` :** `processeur`, `RAM` et `système d'exploitation` devront être ajoutés à `docs/glossaire.md` (hors périmètre d'écriture de cette tâche) lors de l'assemblage ou de la relecture du module.


## Extraction (reprise après relecture 2) — 2026-11-25

### Décisions
- **Lecture complète des 19 fichiers de `pages/` et extraction des 16 sources déjà en français (plus `vscode-requirements` en anglais) :** les 7 nouvelles pages ajoutées par le pilote depuis la relecture 2 (`microsoft-windows-32-64-faq`, `microsoft-windows10-esu`, `microsoft-fin-support-windows10`, `apple-reglages-a-propos-mac`, `apple-compatibilite-macos27`, `gnome-materiel-systeme`, `microsoft-activer-virtualisation`) ainsi que les 12 pages précédentes ont toutes été ouvertes et lues intégralement. 62 faits (`f1`–`f62`) ont été extraits avec citations recopiées caractère par caractère (espaces insécables et apostrophes typographiques conservées).
- **Couverture directe des bloquants et majeurs de la relecture 2 désormais sourcés sur des pages `fr-fr` officielles :**
  - Réinstallation 32 vers 64 bits qui reformate tout le disque dur (`f16`), Windows 11 uniquement en 64 bits (`f17`), distinction système d'exploitation vs processeur sur la ligne « Type du système » sous « Spécifications de l’appareil » (`f18`–`f20`), et processeurs modernes compatibles 64 bits (`f21`) depuis `microsoft-windows-32-64-faq`.
  - Programme ESU Windows 10 jusqu'au 12 octobre 2027 pour Windows 10 version 22H2, compte Microsoft requis, inscription sans frais supplémentaires si connecté avec un compte Microsoft, chemin `Paramètres > Mise à jour & Sécurité > Windows Update` (`f22`–`f26`), ainsi que maintien en fonctionnement de Windows 10 et gratuité de la mise à niveau vers Windows 11 si éligible (`f27`–`f29`).
  - Virtualisation déjà activée sur de nombreux PC Windows, équivalence UEFI/BIOS, case « Plateforme de machine virtuelle » (`f30`–`f33`).
  - Mac : `menu Apple > Réglages Système > Général > Informations` affichant `Puce (Puce Apple) ou Processeur (Intel)`, `Mémoire` et `macOS` (`f41`–`f44`), et compatibilité de `macOS 27 Golden Gate` réservée aux Mac équipés d'une puce Apple (`f47`–`f48`), ce qui confirme qu'un Mac Intel reste sur une version antérieure (`macOS Tahoe 26`, `f53`).
  - Linux / GNOME : `Paramètres ▸ Système > À propos` affichant `Modèle du matériel`, `Processeur` et `Mémoire` (`f54`–`f56`).
  - Précision sur la compression de `C:` (`f7`, `f8`, `f40`) : la source `microsoft-wsl-troubleshooting` vise bien les cases « Compresser le contenu pour économiser de l’espace disque » et « Chiffrer le contenu pour sécuriser les données » du dossier `LocalState` de WSL, en tension avec la suggestion de compression du lecteur système de `microsoft-espace-disque` (`f40`).
- **Conformité stricte à la règle 8 et au point #12 de la relecture 2 (libellés d'interface en français) :** au lieu d'extraire et traduire les 3 pages Microsoft Support encore en `en-us` (`628bec99`, `3c5ae7fc`, `dcc61a57`), leurs 3 équivalents officiels `fr-fr` ont été vérifiés par `search_web` et placés dans `candidats.yaml` (en remplacement des 3 URL `en-us`, conservant un total de 19 candidats) avec une question 6 dédiée dans `questions_sans_source: [6]` afin que le pilote les lise au tour suivant. Cela permettra de citer exactement en français « Spécifications Windows », « Rechercher des mises à jour Windows » et les libellés de raccourcis clavier sans traduction personnelle.
- **Signalement d'une divergence mineure entre deux pages Microsoft en français :** `microsoft-windows-32-64-faq` (`f19`, `f20`) utilise le libellé d'interface exact « Type du système », alors que `microsoft-wsl-troubleshooting` (`f3`) écrit « Type de système ». Les deux faits sont conservés avec leurs citations exactes ; conformément à la relecture 2 (#12), c'est « Type du système » qui sera utilisé dans la leçon.

### Écarté
- **Extraction des 3 pages `en-us` de Microsoft Support (`628bec99`, `3c5ae7fc`, `dcc61a57`) dans `sources.yaml` :** écartée pour respecter la règle 8 (ne jamais traduire soi-même des libellés d'interface depuis une page anglaise lorsqu'une page `fr-fr` existe) et remplacée par la demande de lecture de leurs 3 versions `fr-fr` vérifiées (question 6).
- **Option payante ESU (30 $ USD pour compte local sans connexion Microsoft) dans `microsoft-windows10-esu` :** non extraite comme fait recommandé conformément à AGENTS.md §§ 4 et 6 et à la relecture 2 (#5 : l'option payante ne doit jamais être présentée comme nécessaire).
- **URL non confirmée pour « Découvrir le nombre de cœurs d’un processeur sur un appareil Windows » :** la page `microsoft-windows-32-64-faq` mentionne bien cet article dans son menu latéral (ligne 137), mais la recherche web a proposé un UUID (`84d49a31-b841-4b10-a292-1b1548e24c52`) qui s'est révélé introuvable lors de la vérification entre guillemets, et les autres résultats ne renvoient que des redirections Vertex AI opaques. Conformément à la règle 4, aucune URL non vérifiée n'a été ajoutée.
- **Chemin Windows Update fautif de `microsoft-wsl-troubleshooting` (ligne 844) et mention « Linux (gratuit) » :** non extraits (chemin inexistant ; gratuité de Linux non sourcée dans les pages lues, à retirer plutôt qu'affirmer sans source).

### Doutes
- **Question 6 en attente de lecture par le pilote (`questions_sans_source: [6]`) :** les 3 pages `fr-fr` officielles de Microsoft Support ajoutées dans `candidats.yaml` (`quelle-version-du-syst%C3%A8me-d-exploitation-windows-mon-ordinateur-ex%C3%A9cute-t-il-628bec99-476a-2c13-5296-9dd081cdd808`, `mettez-%C3%A0-jour-windows-3c5ae7fc-9fb6-9af1-1984-b5e0412c556a`, `raccourcis-clavier-dans-windows-dcc61a57-8ff0-cffe-9796-cb9706c75eec`) doivent être téléchargées par le pilote afin d'extraire les libellés français exacts de « Spécifications Windows », « Rechercher des mises à jour Windows », RAM/Processeur dans À propos et des raccourcis clavier.
- **Chemin exact du Gestionnaire des tâches pour lire le nombre de cœurs et l'état de la virtualisation (`Gestionnaire des tâches > Performances > Processeur > Cœurs / Virtualisation`) :** aucune URL canonique vérifiable n'a pu être obtenue pour l'article Microsoft Support « Découvrir le nombre de cœurs d’un processeur sur un appareil Windows » ni pour la lecture de la virtualisation dans le Gestionnaire des tâches. À conserver en `TODO(vérifier)` lors du plan et de la rédaction (relecture 2, bloquant #3).
- **Points également sans source primaire (confirmés par la relecture 2) :** position officielle de VS Code sur Windows 10 sous ESU, tailles exactes des téléchargements des outils et poids exact d'une mise à jour Windows. À garder en `TODO(vérifier)` courts lors de la rédaction.
- **Exigence 64 bits spécifique à WSL :** `vscode-requirements` (`f13`) source explicitement l'exigence Windows 64 bits pour VS Code et `AGENTS.md` § 4 la fixe comme règle de la formation, mais aucune des deux pages WSL lues (`wsl/install`, `wsl/troubleshooting`) ne formule explicitement que WSL exige un Windows 64 bits.



## Correction 1 — 2026-11-25

### Décisions
- **Correction du bloquant `question-sans-fait` (question 6) :** la cause du blocage était l'attente de téléchargement par le pilote des 3 pages `fr-fr` officielles de Microsoft Support ajoutées dans `candidats.yaml` au tour précédent (`b0f045b18b5992b7.txt`, `6d26c499cc14a43d.txt`, `7fbc5a2367273317.txt`). Ces 3 fichiers ont été lus intégralement dans leur texte exact, les 3 sources (`microsoft-infos-appareil-windows`, `microsoft-windows-update`, `microsoft-raccourcis-windows`) et 11 faits vérifiés (`f63`–`f73`) ont été ajoutés dans `sources.yaml`, et `questions_sans_source` est passé à `[]`. Toutes les 6 questions sont désormais couvertes par des faits sourcés.
- **Vérification de l'ensemble des 19 pages lues de `pages.yaml` :** en complément des 3 nouvelles pages `fr-fr`, les 16 fichiers précédemment extraits ont été rouverts et vérifiés dans cette session afin de garantir une traçabilité complète de toutes les sources listées dans `sources.yaml`.
- **Traitement de l'alerte `doute` du rapport :** cette alerte provenait du compte rendu du tour précédent signalant la question 6 en attente de lecture par le pilote ; ce point est désormais résolu.
- **Fidélité stricte aux citations et signalement des variantes Microsoft :**
  - Les artefacts de traduction ou de concaténation HTML présents dans les pages Microsoft (`case activée` dans `f65`, `DémarrerParamètresWindows Update>` dans `f67`, `àMise à jourdes paramètres & Sécurité Windows Update>` dans `f68`) ont été recopiés mot pour mot dans les champs `citation`, tandis que les champs `affirmation` sont rédigés en français correct (le chemin Windows 10 propre `Paramètres > Mise à jour & Sécurité > Windows Update` étant par ailleurs sourcé dans `f25`).
  - La variation officielle entre la section Windows 11 (`Rechercher des mises à jour Windows`, `f67`) et la section Windows 10 (`Rechercher les mises à jour Windows`, `f68`) sur la même page `microsoft-windows-update` est conservée explicitement pour éviter toute invention lors de la rédaction.
- **Ce qui n'a pas été changé (avec raison) :** les 16 sources existantes, les 62 faits `f1`–`f62` et `candidats.yaml` (19/19 pages lues sans erreur) n'ont pas été modifiés car ils avaient déjà passé tous les contrôles de validité et de citations sans défaut.

### Écarté
- **Fils d'Ariane corrompus dans `microsoft-infos-appareil-windows` (ligne 142 : `Paramètres >de stockage avancésStockage utilisé sur d’autres lecteurs`) et raccourci `Touche Windows +Pause` dans `microsoft-raccourcis-windows` (ligne 616 : `pageÀ propos dusystème>`, comportement différent entre Windows 10 et Windows 11) :** écartés comme faits pour ne pas embrouiller l'apprenant alors que `Touche Windows + I` et `Paramètres Windows > Système > À propos` / `Stockage` sont directs et communs aux deux versions.
- **Note redondante de fin de support de Windows 10 (ligne 80 de `microsoft-infos-appareil-windows` et ligne 96 de `microsoft-windows-update`) :** non dupliquée en nouveaux faits car déjà sourcée en détail par `f22`–`f29`.

### Doutes
- **Points déjà confirmés sans source primaire par la relecture 2 (à conserver en `TODO(vérifier)` lors du plan et de la rédaction) :**
  1. Chemin exact dans le Gestionnaire des tâches Windows pour lire le nombre de cœurs du processeur et l'état de la virtualisation (`Performances > Processeur > Cœurs / Virtualisation`) — seul le raccourci `Ctrl + Maj + Échap` ouvrant le Gestionnaire des tâches est sourcé (`f72`).
  2. Position officielle de Visual Studio Code concernant Windows 10 sous programme ESU.
  3. Tailles exactes des téléchargements des outils et poids exact d'une mise à jour Windows.
- **Exigence 64 bits spécifique à WSL :** sourcée pour VS Code (`f13`), pour Windows 11 (`f17`) et fixée comme règle de la formation (`AGENTS.md` § 4), mais non formulée explicitement dans les deux pages Microsoft Learn WSL lues (`wsl/install` et `wsl/troubleshooting`).


## Plan (reprise après relecture 2) — 2026-11-25

### Décisions
- **Application stricte des décisions du mainteneur (règles de la formation sans renvoi `[^…]`) :**
  - Windows 10 64 bits (build 19041 ou plus) est présenté comme pleinement accepté (comme Windows 11, macOS et Linux) ; passer à Windows 11 est conseillé, jamais exigé.
  - Seuils matériels alignés sur `AGENTS.md` § 4 et la relecture 2 : 4 cœurs conseillés / 2 cœurs acceptés (étapes 0 et 1 sans problème, entraînements plus lents ensuite avec Colab ou Kaggle en option) ; 8 Go de RAM pour la formation (4 Go suffisent pour les étapes 0 et 1 ; sous Windows, compter 8 Go dès maintenant car WSL et VS Code tournent ensemble ; aucune mention que 4 Go suffiraient « sous Linux » pour toute la formation) ; aucune carte graphique nécessaire ; 40 Go de disque libre.
  - Virtualisation limitée ici à la seule vérification (renvoi à la leçon `wsl` du chapitre 2 pour l'activation dans le BIOS/UEFI, sans donner la procédure ici).
  - Allègement du périmètre pour revenir dans la cible 300–800 mots : suppression du sigle SLAT, conservation d'un seul seuil Windows (build 19041, `f10`) et suppression du détail d'installation manuelle de WSL.
- **Correction de tous les bloquants, majeurs et mineurs de la relecture 2 à partir des 19 sources officielles de `sources.yaml` (`fr-fr` pour tous les libellés d'interface) :**
  - *Bloquants #1 et #2* : réinstallation 32 vers 64 bits présentée avec son risque de reformatage complet du disque et sauvegarde préalable obligatoire (`f16`) ; précision que Windows 11 n'existe qu'en 64 bits (`f17`) et que Windows Update ne fait pas passer de 32 à 64 bits ; ordre des corrections du PC 2 inversé (sauvegarde puis réinstallation 64 bits d'abord, qui règle aussi le build et l'espace disque).
  - *Bloquant #3* : retrait de la lecture des cœurs dans `Paramètres → Système → À propos` (`f65`) tant dans l'explication que dans l'exemple de Moussa ; passage par le Gestionnaire des tâches (`Ctrl + Maj + Échap`, `f72`) avec `TODO(vérifier)` explicite sur le chemin exact `Performances → Processeur` (cœurs et virtualisation).
  - *Majeurs #5 à #11* : Windows 10 ESU jusqu'au 12 octobre 2027 pour Windows 10 22H2 (`f22`–`f25`, compte Microsoft requis, sans présenter d'option payante comme nécessaire) + `TODO(vérifier)` court sur VS Code sous ESU ; explication 32 vs 64 bits sur « Type du système » (`f19`, `f20`, `f21`) ; lecture des 5 premiers chiffres de « Build du système d’exploitation » (`f2`, `f3`, `f10`) et non « 22H2 » ; retrait du mot « déchiffrés » au profit du simple interdit de compresser `C:` (`f7`, `f40`) ; formulation ouverte sur les processeurs compatibles depuis la 1re génération d'Intel Core vs très vieux Core 2 Duo (`f1`, `f21`) ; mise à jour Windows conseillée uniquement si le build est sous 19041 et en wifi (`f67`–`f69`, `TODO(vérifier)` sur le poids) ; ajout d'un court tableau « si… alors… » dans la `<Solution>` du mini-exercice pour aider Awa à juger son propre PC.
  - *Mineurs #12 à #16* : libellés d'interface issus des pages `fr-fr` (« Type du système », « Spécifications Windows », « Spécifications de l’appareil », « Rechercher des mises à jour Windows », Mac « Informations » / « Puce » / « Mémoire » / « macOS » `f41`–`f46`, GNOME « Processeur » / « Mémoire » `f54`–`f60`), paragraphe Windows structuré en liste numérotée, définitions courtes en place (WSL développé une fois, machine virtuelle, BIOS/UEFI, cœurs, GHz), retrait de « Linux (gratuit) », conclusion utile pour Mac (un Mac Intel s'arrête à macOS Tahoe 26, `f47`, `f48`, `f53`) et renvoi vers `installer-python` si Ubuntu est trop ancien pour Python 3.11+.
- **Une seule idée nouvelle sans code ni terminal :** l'ensemble reste centré sur le diagnostic préalable du PC (`notions_prealables: []`, `langage: aucun`, `executable: false`), avec trois termes nouveaux seulement (`processeur`, `RAM`, `système d'exploitation`).

### Écarté
- **9 faits redondants ou hors périmètre de `sources.yaml` (`f4`, `f5`, `f8`, `f26`, `f33`, `f34`, `f63`, `f66`, `f73`) :**
  - `f4`, `f5`, `f8`, `f33` : dépannage post-installation de WSL (`0x80370102`, réglages BIOS détaillés, cases du dossier `LocalState`, case « Plateforme de machine virtuelle ») — renvoyés à la leçon `wsl` du chapitre 2 conformément à la décision du mainteneur.
  - `f26`, `f34`, `f63`, `f66`, `f73` : chemins alternatifs (`clic droit Démarrer`, `Paramètres > Système > Stockage`, `Win + X`) et précisions secondaires non indispensables, écartés pour alléger la leçon vers la cible de 300 à 800 mots et éviter de multiplier les chemins parallèles dans la partie Windows (relecture 2, mineur #14).
- **Mention « Linux (gratuit) », sigle SLAT, mot « déchiffrés » et second seuil Windows (build 18362 / installation manuelle WSL) :** écartés conformément aux décisions du mainteneur et à la relecture 2.
- **Invention d'un numéro de build pour le PC 2 dans le mini-exercice :** écartée ; l'énoncé indique « build inférieur à 19041 » pour n'utiliser que le seuil sourcé (`f10`).

### Doutes
- **Points sans source primaire confirmés à porter explicitement en `TODO(vérifier)` lors de la rédaction :**
  1. Chemin exact dans le Gestionnaire des tâches Windows pour lire le nombre de cœurs du processeur et l'état de la virtualisation (`Performances → Processeur`) — seul le raccourci `Ctrl + Maj + Échap` (`f72`) est sourcé.
  2. Position officielle de VS Code sur Windows 10 sous programme ESU (`f13` indique les versions prises en charge de Windows client 64 bits sans mentionner ESU).
  3. Tailles exactes des téléchargements des outils (`1,5 Go` sous Windows, `400 Mo` sous Linux ou macOS) et poids exact d'une mise à jour majeure de Windows.
- **Exigence 64 bits de WSL :** sourcée pour VS Code (`f13`), pour Windows 11 (`f17`) et fixée comme règle de la formation (`AGENTS.md` § 4), mais non formulée explicitement dans `microsoft-wsl-install` ni `microsoft-wsl-troubleshooting`. À la rédaction, rattacher l'exigence 64 bits à la formation et à VS Code (sans affirmer une citation WSL absente de `sources.yaml`).
- **Tenue dans la cible 300–800 mots à la rédaction :** la leçon doit couvrir 3 systèmes, les règles de la formation, le cas Windows 10 ESU, le piège 32/64 bits, l'exemple de Moussa et le mini-exercice avec le tableau « si… alors… ». Il faudra rédiger de façon très serrée (phrases courtes, encadré compact, parties Mac et Linux en 2–3 phrases chacune) pour rester sous 800 mots sans perdre d'information essentielle.
- **Synchronisation avec `docs/glossaire.md` et `fiche.md` :** les 3 termes nouveaux (`processeur`, `RAM`, `système d'exploitation`) ne figurent pas encore dans `docs/glossaire.md` et `fiche.md` indiquait « aucun » terme prévu pour `pc-pret` ; ils devront être ajoutés au glossaire lors de l'assemblage/relecture du module.



## Rédaction (reprise après relecture 2) — 2026-11-25

### Décisions
- **Respect strict des décisions du mainteneur et allègement dans la cible 300–800 mots :** la notion a été calibrée autour de 760 mots (phrases de 19 mots au plus, paragraphes de 5 phrases au plus). Les règles de la formation figurent dans un encadré `<Note>` sans renvoi externe (règle 7) : Windows 10 64 bits (build 19041 ou plus) pleinement accepté, Windows 11 conseillé et jamais exigé ; 4 cœurs conseillés / 2 acceptés (étapes 0 et 1 sans souci, entraînements plus lents ensuite avec Colab ou Kaggle en option) ; 8 Go de RAM pour la formation (4 Go aux étapes 0 et 1 ; 8 Go sous Windows dès maintenant car WSL et VS Code tournent ensemble) ; 40 Go libres et aucune carte graphique nécessaire. Le sigle SLAT, le build 18362 et le détail de l'installation manuelle de WSL ont été retirés.
- **Correction de tous les bloquants, majeurs et mineurs de la relecture 2 :**
  - *Bloquants #1 et #2* : réinstallation Windows 32 vers 64 bits présentée avec reformatage complet du disque et sauvegarde préalable obligatoire (`microsoft-windows-32-64-faq`) ; Windows 11 précisé uniquement 64 bits et Windows Update incapable de convertir un 32 bits ; ordre des corrections du PC 2 remis dans le bon sens (sauvegarde, puis réinstallation 64 bits, sans libérer 22 Go avant).
  - *Bloquant #3* : retrait de la lecture des cœurs dans **Système → À propos** (y compris dans l'exemple de Moussa) ; passage par le Gestionnaire des tâches (`Ctrl + Maj + Échap`) avec `TODO(vérifier)` sur le chemin `Performances → Processeur`.
  - *Majeurs #5 à #11* : Windows 10 ESU jusqu'au 12 octobre 2027 sur 22H2 via **Paramètres → Mise à jour & Sécurité → Windows Update** avec compte Microsoft requis et sans frais si l'on reste connecté (sans présenter d'option payante), accompagné d'un `TODO(vérifier)` sur VS Code sous ESU ; distinction système vs processeur sur **Type du système** ; lecture des 5 premiers chiffres de **Build du système d’exploitation** (pas « 22H2 ») ; retrait du mot « déchiffrés » (uniquement ne jamais compresser `C:`) ; formulation ouverte sur les processeurs dès la 1re génération Intel Core vs vieux Core 2 Duo ; mise à jour Windows conseillée uniquement sous le build 19041 et en wifi (`TODO(vérifier)` sur le poids) ; tableau à deux colonnes « Si ton PC a… / Alors… » ajouté dans `<Solution>` pour aider Awa à juger son propre PC sans déborder sur mobile.
  - *Mineurs #12 à #16* : libellés d'interface issus exclusivement des sources `fr-fr` / `fr` de `sources.yaml`, partie Windows structurée en liste numérotée 1-2-3, définitions courtes en place (WSL développé une fois, machine virtuelle, BIOS/UEFI, cœurs, cadence GHz, « à lui seul »), retrait de « Linux (gratuit) », conclusion utile pour Mac Intel (arrêt à macOS Tahoe 26 car macOS 27 exige une puce Apple) et renvoi à `installer-python` si Ubuntu est trop ancien pour Python 3.11+.
- **Structure pédagogique et traçabilité complète :** enchaînement problème de départ (Moussa à Bamako, forfait mobile) → analogie Bamako-Ségou → 3 termes nouveaux (**processeur**, **RAM**, **système d'exploitation**) → `<Note>` → vérifications graphiques par OS → actions si un point bloque + `<Attention>` unique → `<Exemple>` de Moussa → `<MiniExercice id="pc-pret-1">` + `<Solution>`. Les 19 sources de `sources.yaml` sont citées en liens Markdown en bas de page, sans répéter un même renvoi dans un même paragraphe et sans recopier de phrase source.

### Écarté
- **Procédure d'activation de la virtualisation dans le BIOS/UEFI et dépannage détaillé de WSL (`0x80370102`, cases `LocalState`) :** écartés et renvoyés à la leçon `wsl` du chapitre 2 conformément à la décision du mainteneur.
- **Chemins secondaires redondants sous Windows (clic droit Démarrer, `Stockage`, `Windows + X`) et blocs de code exécutables :** écartés pour rester sous les 800 mots et respecter `plan.yaml` (`langage: aucun`, `executable: false`).
- **Option payante ESU Windows 10 et mention « Linux (gratuit) » :** écartées (règles coût zéro par défaut et absence de source).

### Doutes
- **Points marqués `TODO(vérifier)` dans `lecon.mdx` faute de source primaire dans `sources.yaml` :**
  1. Tailles exactes des téléchargements de la formation (`1,5 Go` sous Windows, `400 Mo` sous Linux ou macOS).
  2. Chemin exact dans le Gestionnaire des tâches Windows (`Performances → Processeur`) pour lire le nombre de cœurs et l'état de la virtualisation.
  3. Position officielle de VS Code sur Windows 10 sous programme ESU.
  4. Poids exact d'une mise à jour majeure de Windows.
- **Glossaire :** `processeur`, `RAM` et `système d'exploitation` devront être ajoutés à `docs/glossaire.md` (hors fichiers autorisés pour cette tâche) lors de l'assemblage ou de la relecture du module.


## Extraction (reprise après relecture 3) — 2026-11-25

### Décisions
- **Lecture intégrale des 20 fichiers de `pages/` et reconstruction complète de `sources.yaml` (58 faits `f1`–`f58`) :** l'ensemble des 20 pages listées dans `pages.yaml` a été ouvert et lu dans cette session, y compris la nouvelle FAQ ASUS en français (`893d610afeb65fbb.txt`) ajoutée par le pilote depuis la relecture 3. Toutes les citations sont copiées caractère par caractère (espaces insécables, espaces fines insécables, apostrophes typographiques et sauts de ligne conservés via des blocs YAML `|-`).
- **Évaluation exacte de la FAQ ASUS (`asus-gestionnaire-taches`, `https://www.asus.com/fr/support/faq/1043921/`) :**
  - La page confirme deux libellés précis utiles à la leçon `pc-pret` (relecture 3, point 2) : l'ouverture du Gestionnaire des tâches par clic droit sur la barre des tâches (`[Gestionnaire des tâches]`, `f27`) et le bouton `[Plus de détails]` lorsque la fenêtre s'ouvre en vue réduite (`f28`).
  - Elle ne couvre **pas** l'onglet `Performances`, la rubrique `Processeur`, la ligne `Cœurs`, la distinction avec `Processeurs logiques` ni `Virtualisation : Activé` (la FAQ porte uniquement sur l'onglet `Processus` et le tri des colonnes `CPU` et `Mémoire`). Ces éléments ne lui sont donc pas attribués et restent à signaler par `TODO(vérifier)` lors du plan et de la rédaction.
- **Préparation de la découpe `pc-pret` / `pc-pas-pret` tout en couvrant les 6 questions de `candidats.yaml` :** tous les faits nécessaires au périmètre resserré de `pc-pret` (vérification sans terminal des 4 points sur Windows, Mac et Linux : `f1`, `f3`, `f4`, `f6`, `f8`–`f22`, `f24`–`f30`, `f33`–`f34`, `f44`–`f50`, `f53`–`f58`) sont extraits en priorité, tandis que les faits répondant aux autres sous-points des 6 questions de `candidats.yaml` (mises à jour, ESU, compression de `C:`, réinstallation 32→64 bits) sont également extraits pour ne laisser aucune question sans fait (`questions_sans_source: []`) — ils seront écartés de `pc-pret` au profit de `pc-pas-pret` lors du plan.
- **Conservation explicite des divergences et tensions entre sources :**
  1. *Build minimum WSL (`f2` vs `f9`)* : `microsoft-wsl-troubleshooting` indique le build `18362` pour `wsl --set-version`, tandis que `microsoft-wsl-install` exige Windows 10 version 2004 (`build 19041`) ou Windows 11 pour `wsl --install`.
  2. *Compression du lecteur système sous Windows 10 (`f36` vs `f7`)* : `microsoft-espace-disque` suggère de compresser le lecteur système pour les mises à jour Windows 10, tandis que `microsoft-wsl-troubleshooting` indique que les fichiers de disque virtuel WSL 2 doivent rester décompressés.
  3. *Libellé « Type du système » vs « Type de système » (`f20`–`f21` vs `f3`)* : `microsoft-windows-32-64-faq` utilise « Type du système », alors que `microsoft-wsl-troubleshooting` écrit « Type de système ».
- **Signalement explicite des traductions automatiques abîmées dans les pages Microsoft `fr-fr` (relecture 3, point 7) :** plusieurs pages Microsoft en français contiennent des artefacts de traduction automatique ou de concaténation HTML (`case activée` pour *check* dans `f17`, `f33`, `f34` ; `À propos de` au lieu de `À propos` dans `f3`, `f20`, `f21` ; `Mise à jour & Sécurité` / `àMise à jourdes paramètres & Sécurité` dans `f38`, `f43` ; `DémarrerParamètresWindows Update>` dans `f37`). Les citations restent strictement mot pour mot, mais ces libellés abîmés ne font pas foi comme libellés d'interface réels (seuls les libellés propres confirmés ailleurs, comme `À propos`, `Spécifications Windows`, `Spécifications de l’appareil`, `Type du système`, `Explorateur de fichiers`, `Ce PC`, `Périphériques et lecteurs`, sont fiables ; tout libellé douteux devra porter `TODO(vérifier): libellé exact` à la rédaction).

### Écarté
- **Attribuer `Performances → Processeur`, `Cœurs`, `Processeurs logiques` ou `Virtualisation : Activé` à `asus-gestionnaire-taches` :** écarté après lecture intégrale de `893d610afeb65fbb.txt`, qui ne traite que de l'onglet `Processus` et de la fermeture d'applications (`Fin de tâche`).
- **Raccourci `Touche Windows +Pause` dans `microsoft-raccourcis-windows` :** écarté des faits car son comportement diffère entre Windows 11 (ligne 616, texte HTML corrompu `pageÀ propos dusystème>`) et Windows 10 (ligne 1516, `Propriétés système`), ce qui risquerait de mélanger Windows 10 et Windows 11 (relecture 3, point 7).
- **Option payante Windows 10 ESU (30 $ USD, ligne 152 de `microsoft-windows10-esu`) et stockage payant iCloud (0,99 $ USD/mois, ligne 85 de `apple-stockage-mac`) :** écartés conformément à `AGENTS.md` §§ 4 et 6 (coût zéro par défaut).
- **Chemins corrompus et sections avancées hors périmètre** (`Paramètres >de stockage avancésStockage utilisé sur d’autres lecteurs`, dépannage réseau/VPN/Docker/OpenSSH de `microsoft-wsl-troubleshooting`, programme Windows Insiders) : écartés.

### Doutes
- **Libellés du Gestionnaire des tâches Windows non couverts par la FAQ ASUS (`Performances → Processeur`, `Cœurs`, `Processeurs logiques`, `Virtualisation : Activé`) :** la FAQ ASUS `1043921` ne confirme que `[Gestionnaire des tâches]` et `[Plus de détails]`. Conformément à la relecture 3 (point 2), les libellés `Performances → Processeur`, `Cœurs`, `Processeurs logiques` et `Virtualisation : Activé` devront porter `TODO(vérifier)` lors du plan et de la rédaction faute de source primaire lue les confirmant.
- **Chaîne exacte affichée sur la ligne « Type du système » (`Système d'exploitation 64 bits, processeur x64`) :** `microsoft-windows-32-64-faq` (`f20`, `f21`) prouve les libellés `Spécifications de l’appareil` et `Type du système` ainsi que la présence conjointe du type de système d'exploitation et du type de processeur, et `microsoft-wsl-troubleshooting` (`f4`) emploie `Windows x64` comme équivalent de `Windows 64 bits`, mais aucune des 20 pages lues ne reproduit mot pour mot la chaîne d'exemple « Système d'exploitation 64 bits, processeur x64 ». À noter ou marquer `TODO(vérifier)` si citée comme texte exact à l'écran.
- **Libellés d'interface sur versions antérieures de macOS et de GNOME :**
  - *Mac avant macOS Ventura 13* : `apple-stockage-mac` (`f50`) et `apple-puce-mac` (`f48`–`f49`) confirment `menu Apple  > À propos de ce Mac` (avec `Puce` / `Processeur` et `Stockage`), mais aucune des pages Apple lues ne cite l'ancien libellé `Préférences Système` ni explicitement les lignes `Mémoire` et version de `macOS` dans l'ancienne fenêtre `À propos de ce Mac` (elles sont confirmées dans `Réglages Système > Général > Informations` depuis Ventura 13, `f44`–`f47`).
  - *Linux (GNOME ancien)* : `gnome-materiel-systeme` (`f55`) et `gnome-version-systeme` (`f56`) documentent uniquement le chemin récent `Paramètres ▸ Système > À propos`. Aucune source lue ne documente l'ancien chemin où `À propos` apparaissait directement dans `Paramètres` (sans `Système`), ni la lecture graphique du nombre de cœurs ou de l'architecture 64 bits sous GNOME : à marquer `TODO(vérifier)` si mentionné dans la leçon (relecture 3, point 9).
- **Ambiguïté mineure de format de date sur `vscode-requirements` :** `02/04/2026` (ligne 985) a été normalisée en `2026-02-04` (format américain `MM/DD/YYYY`), mais pourrait correspondre au 2 avril 2026 en l'absence de date ISO dans le texte brut.
- **Tailles exactes de téléchargement du module 0.0 (`1,5 Go` sous Windows, `400 Mo` sous Linux/macOS) :** proviennent de la fiche du module avec un `TODO(vérifier)` à conserver à la rédaction (relecture 3, point 6).


## Plan (reprise après relecture 3) — 2026-11-25

### Décisions
- **Application stricte de la coupe en deux décidée par le mainteneur (`pc-pret` / `pc-pas-pret`) :** `plan.yaml` recentre entièrement `pc-pret` sur une seule idée nouvelle : relever sans terminal les quatre points (processeur et cœurs, RAM, système, espace disque libre) sur Windows, Mac et Linux, puis les comparer aux exigences de la formation pour rendre un verdict (prêt ou pas prêt). Toutes les actions correctives (mises à jour Windows, sécurité Windows 10 et ESU, migration Windows 11, réinstallation 32 vers 64 bits, libération d'espace et compression de `C:`, vieux Mac, Ubuntu trop ancien, activation de la virtualisation) sont retirées au profit de la phrase de renvoi finale vers la leçon suivante « Si ton PC n'est pas prêt » (et du renvoi vers « Installer WSL » au chapitre 2 si la virtualisation est désactivée).
- **Alignement complet sur les règles de la formation (`AGENTS.md` § 4, sans renvoi externe) et les 13 points de la relecture 3 :**
  - Exigences de la formation formulées sans ambiguïté : Windows 10 64 bits build 19041 ou plus prêt (22H2 build 19045 à jour conseillé pour la sécurité, détails dans `pc-pas-pret`), Windows 11 conseillé jamais exigé ; 4 cœurs conseillés / 2 acceptés (« ensuite, les entraînements seront plus lents (Colab ou Kaggle en option) ») ; 8 Go de RAM pour la formation, 4 Go suffisants aux étapes 0 et 1 sur tout système, Windows compris (en fermant les autres programmes) ; aucune carte graphique nécessaire ; 40 Go libres.
  - Précisions techniques intégrées : processeurs dès la 1re génération d'Intel Core ou AMD équivalent (pas un très vieux Core 2 Duo, `f1`, `f22`) ; `x64` = 64 bits (`f4`) ; lecteur système « en général `C:`, où WSL s'installe par défaut » (`f6`) ; téléchargements annoncés explicitement « pour ce module » (`1,5 Go` Windows, `400 Mo` Linux/macOS avec `TODO(vérifier)` sur les tailles exactes) ; Gestionnaire des tâches (`Ctrl + Maj + Échap`, `f26`) avec clic sur « Plus de détails » sous Windows 10 (`f28`, sourcé par `asus-gestionnaire-taches`) et virtualisation expliquée en une demi-phrase (`f8`, `f29`, `f30`).
  - Exemple de Moussa recalibré avec les vraies valeurs lues et la séparation explicite entre « Spécifications de l’appareil » (`Type du système`, RAM, processeur — `f17`, `f20`, `f21`) et « Spécifications Windows » (version 22H2, `Build du système d’exploitation` 19045 — `f3`, `f16`), plus `Cœurs : 2`, `Virtualisation : Activé` et `62 Go` libres sur `C:`.
  - Chemins Mac (Ventura 13+ et avant Ventura, `f44`–`f50`, `f53`) et Linux GNOME (`f55`–`f58`) gardés courts et distincts, sans mélanger Windows 10 et Windows 11.
  - Mini-exercice recentré sur le verdict uniquement : relever son propre PC + court tableau « Si ton PC a… / Alors… » (verdict et renvoi, sans action longue) + diagnostic prêt / pas prêt de deux PC Windows 10.
  - Vocabulaire : 3 termes nouveaux en gras (`processeur`, `RAM`, `système d'exploitation`) ; redéfinition de « terminal » et définition de « cœur » prévues en mots simples dans le texte.
- **Traçabilité exacte de `faits_utilises` :** les 35 faits retenus (`f1`, `f3`, `f4`, `f6`, `f8`, `f9`, `f13`–`f17`, `f19`–`f22`, `f24`–`f26`, `f28`–`f30`, `f33`–`f34`, `f44`–`f50`, `f53`, `f55`–`f58`) proviennent exclusivement de `sources.yaml` ; tout élément sans source primaire confirmée dans `sources.yaml` est explicitement marqué `TODO(vérifier)` dès le plan.

### Écarté
- **23 faits de `sources.yaml` hors périmètre de `pc-pret` après la découpe :**
  - `f5`, `f31`, `f32` (`0x80370102`, BIOS/UEFI, `Plateforme de machine virtuelle`) : renvoyés à `pc-pas-pret` / « Installer WSL » (chapitre 2).
  - `f7`, `f35`, `f36`, `f51` (disques virtuels WSL décompressés, vidage Corbeille Windows/Mac, compression du lecteur système) : renvoyés à `pc-pas-pret`.
  - `f23` (réinstallation Windows 32 vers 64 bits avec reformatage) : renvoyé à `pc-pas-pret`.
  - `f37`–`f43` (Windows Update, fin de support Windows 10, migration Windows 11, programme ESU) : renvoyés à `pc-pas-pret`.
  - `f52`, `f54` (mises à jour macOS, compatibilité macOS 27 / Mac Intel) : renvoyés à `pc-pas-pret`.
  - `f2` (build `18362` pour `wsl --set-version`) : écarté pour garder un seul seuil Windows (`19041`, `f9`).
  - `f10`, `f11`, `f12` (exigences isolées de VS Code pour disque, RAM, fréquence et Windows) : écartés pour ne comparer le PC qu'aux exigences de la formation et rester largement dans la cible de 300 à 800 mots.
  - `f18`, `f27` (chemins redondants : `Paramètres > Système > Stockage`, clic droit barre des tâches) : écartés pour garder un seul chemin clair par point sous Windows.
- **Libellés abîmés des pages Microsoft `fr-fr` (`case activée`, `À propos de`, `Mise à jour & Sécurité`) :** écartés comme libellés d'interface valides conformément au point 7 de la relecture 3.
- **Tout bloc de code exécutable (`langage: aucun`, `executable: false`) :** écarté car le terminal et Python ne sont pas encore enseignés (`notions_prealables: []`).

### Doutes
- **Points sans source primaire complète dans `sources.yaml`, à porter explicitement en `TODO(vérifier)` lors de la rédaction :**
  1. Libellés exacts du Gestionnaire des tâches Windows non couverts par `asus-gestionnaire-taches` (`Performances → Processeur`, `Cœurs`, `Processeurs logiques`, `Virtualisation : Activé`) — seule la présence du bouton « Plus de détails » (`f28`) et le raccourci `Ctrl + Maj + Échap` (`f26`) sont sourcés.
  2. Chaîne exacte affichée sur la ligne « Type du système » (`Système d'exploitation 64 bits, processeur x64`) : `f20`–`f21` confirment la présence des deux informations sur la ligne « Type du système » et `f4` confirme que `x64` veut dire 64 bits, mais la chaîne mot pour mot n'est pas citée dans les 20 pages lues.
  3. Libellés sur anciennes versions : « Préférences Système » et lignes Mémoire / version dans l'ancien « À propos de ce Mac » avant macOS Ventura 13 (`f48`–`f50` ne couvrent que `Puce`, `Processeur` et `Stockage`) ; accès direct à « À propos » dans Paramètres sur les anciennes versions de GNOME (`f55`–`f56` ne couvrent que `Paramètres ▸ Système > À propos`).
  4. Tailles exactes des téléchargements du module 0.0 (`1,5 Go` sous Windows, `400 Mo` sous Linux ou macOS), déjà marquées `TODO(vérifier)` dans la fiche du module.
- **Vérification graphique du nombre de cœurs sur Mac et sous Linux (GNOME), et de l'architecture 64 bits sous Linux (GNOME) :** aucune des sources lues ne documente comment lire le nombre de cœurs dans « Informations » (Mac) ni dans « À propos » (GNOME), ni l'architecture 64 bits sous GNOME. Si l'on en parle à la rédaction, il faudra soit rester sur ce que ces pages prouvent (`Puce` / `Processeur`, `Mémoire`, version, stockage), soit ajouter un `TODO(vérifier)`.
- **Synchronisation avec `docs/glossaire.md` et `fiche.md` :** `processeur`, `RAM` et `système d'exploitation` ne figurent pas encore dans `docs/glossaire.md` et la fiche indiquait « aucun » terme prévu pour `pc-pret` ; ils devront être ajoutés au glossaire lors de l'assemblage ou de la relecture du module (fichier hors périmètre d'écriture de cette tâche).


## Rédaction (reprise après relecture 3) — 2026-11-25

### Décisions
- **Application stricte de la découpe `pc-pret` / `pc-pas-pret` et de la cible 300–800 mots :** la leçon couvre uniquement le relevé graphique (sans terminal) des quatre points (processeur et cœurs, RAM, système, espace disque libre) sous Windows 10/11, Mac et Linux (GNOME), puis leur comparaison aux exigences de la formation pour rendre un verdict (prêt ou pas prêt), suivie de la phrase de renvoi vers la leçon suivante « Si ton PC n'est pas prêt ». Le corps de la notion (hors balises MDX et définitions de notes de bas de page) a été compté manuellement à environ **755 mots** (environ **775** en comptant séparément les élisions), dans la cible 300–800 mots, avec des phrases complètes d'au plus 20 mots et des paragraphes de 5 phrases au plus.
- **Règles de la formation isolées sans renvoi externe (règle 7) :** un encadré `<Note>` rassemble les exigences issues d'`AGENTS.md` § 4 sans renvoi `[^…]` (processeur 64 bits, 4 cœurs conseillés / 2 acceptés avec Colab ou Kaggle en option ensuite, 8 Go de RAM et 4 Go suffisants aux étapes 0 et 1 sur tout système Windows compris en fermant les autres programmes, 40 Go libres, aucune carte graphique, Windows 10 64 bits build 19041 ou plus prêt, Windows 10 22H2 build 19045 à jour conseillé pour la sécurité, Windows 11 conseillé jamais exigé, macOS ou Linux 64 bits récent).
- **Correction point par point des 13 remarques de la relecture 3 :**
  - *Téléchargements* : rattachés explicitement « pour ce module » (`1,5 Go` Windows, `400 Mo` Linux/macOS) avec `TODO(vérifier): tailles exactes`.
  - *Termes et définitions* : exactement 3 termes nouveaux en gras introduits après leur explication (**processeur**, **RAM**, **système d'exploitation**) ; « terminal » et « cœur » définis en mots simples, « virtualisation » expliquée en une demi-phrase avec renvoi vers « Installer WSL » (chapitre 2) si elle est désactivée.
  - *Windows 10/11* : raccourcis `Touche Windows + I`, `Ctrl + Maj + Échap`, `Touche Windows + E` (`microsoft-raccourcis-windows`) ; clic sur « Plus de détails » sous Windows 10 (`asus-gestionnaire-taches`) ; séparation explicite entre « Spécifications de l’appareil » (dont l'exemple « Système d'exploitation 64 bits, processeur x64 » marqué `TODO(vérifier): libellé exact`, avec `x64` = 64 bits) et « Spécifications Windows » (version et 5 premiers chiffres de « Build du système d’exploitation ») ; processeurs depuis la 1re génération Intel Core ou AMD équivalent (pas un très vieux Core 2 Duo) ; lecteur système « en général `C:`, où WSL s'installe par défaut ».
  - *Mac et Linux* : distinction macOS Ventura 13+ (« Réglages Système » → « Général » → « Informations » et « Stockage ») vs avant Ventura 13 (« À propos de ce Mac » et `TODO(vérifier)` sur « Préférences Système », mémoire et version), avec les trois versions de septembre 2026 (`apple-maj-macos`) ; GNOME « Activités » → « Paramètres » → « Système » → « À propos » (et `TODO(vérifier)` pour GNOME ancien), « Informations sur le système », « Moniteur système » → « Systèmes de fichiers ».
  - *Exemple de Moussa et mini-exercice* : vraies valeurs lues par Moussa avec séparation des deux rubriques Windows ; mini-exercice recentré sur le verdict seul (relevé personnel, tableau court « Si ton PC a… / Alors… » sans action longue, diagnostic prêt / pas prêt de deux PC Windows 10).
- **Traçabilité exacte des 16 sources citées :** seules les 16 sources de `sources.yaml` effectivement utilisées dans `lecon.mdx` figurent en notes de bas de page en liens Markdown ; aucun renvoi n'est répété dans un même paragraphe et aucun libellé abîmé des traductions Microsoft (`case activée`, `À propos de`, `Mise à jour & Sécurité`) n'a été repris.

### Écarté
- **Toutes les actions de remédiation désormais déplacées dans `pc-pas-pret` :** mises à jour Windows Update, fin de support et programme ESU de Windows 10, passage à Windows 11, réinstallation Windows 32 vers 64 bits, nettoyage du disque / Corbeille / compression de `C:`, compatibilité macOS 27 / Mac Intel, Ubuntu trop ancien et procédure BIOS/UEFI pour activer la virtualisation (ainsi que les 4 sources de `sources.yaml` qui ne portaient que sur ces points : `microsoft-windows-update`, `microsoft-fin-support-windows10`, `microsoft-windows10-esu`, `apple-compatibilite-macos27`).
- **Blocs de code exécutables :** aucun code Python ou terminal, conformément à `plan.yaml` (`langage: aucun`, `executable: false`).
- **Encadré `<Attention>` séparé :** les pièges essentiels (« Processeurs logiques » vs « Cœurs », « Plus de détails », séparation système/processeur sur « Type du système », rubrique séparée « Spécifications Windows », lecteur système `C:`) sont intégrés directement aux étapes pour garder la leçon sous les 800 mots.

### Doutes
- **Points marqués `TODO(vérifier)` dans `lecon.mdx` faute de source primaire complète dans `sources.yaml` :**
  1. Tailles exactes des téléchargements du module 0.0 (`1,5 Go` sous Windows, `400 Mo` sous Linux ou macOS).
  2. Chaîne exacte affichée sur la ligne « Type du système » (`Système d'exploitation 64 bits, processeur x64`).
  3. Libellés exacts dans le Gestionnaire des tâches Windows non couverts par `asus-gestionnaire-taches` (`Performances → Processeur`, `Cœurs`, `Processeurs logiques`, `Virtualisation : Activé`).
  4. Libellés exacts sur Mac avant macOS Ventura 13 (`Préférences Système`, lignes mémoire et version dans « À propos de ce Mac »).
  5. Chemin direct « À propos » dans « Paramètres » sur les anciennes versions de GNOME.
- **Vérification du nombre de cœurs sur Mac et sous Linux (GNOME) et de l'architecture 64 bits sous Linux :** aucune source lue ne documente l'affichage graphique du nombre de cœurs sur Mac ou GNOME ni de l'architecture 64 bits sous GNOME ; la leçon reste donc strictement sur les champs prouvés par les documentations Apple et GNOME lues.
- **Synchronisation avec `docs/glossaire.md` et `fiche.md` :** `processeur`, `RAM` et `système d'exploitation` devront être ajoutés au glossaire (hors fichiers autorisés pour cette tâche) lors de l'assemblage ou de la relecture du module.


## Correction relecture-1 — 2026-11-26

### Décisions
- **Libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR (relecture 4, point 1) :**
  - Remplacement de « Performances » par « Performance » (au singulier) et levée des `TODO(vérifier)` sur les libellés Windows 10 : « Plus de détails », « Performance », « Processeur », « Cœurs : », « Processeurs logiques : », « Virtualisation : » (« Activé », « Désactivé », « Non capable »), « Spécifications de l’appareil », « Mémoire RAM installée », « Type du système », « Système d’exploitation 64 bits, processeur x64 », « Système d’exploitation 32 bits, processeur x64 », « Spécifications Windows », « Build du système d’exploitation », « Ce PC », « Périphériques et lecteurs » (libellé vérifié par le pilote sur Windows 10 22H2 fr-FR). Ces libellés restent explicitement rattachés à Windows 10 sans affirmer qu'ils sont identiques sous Windows 11.
- **Virtualisation : trois valeurs et renvoi corrigé (point 2) :**
  - Ajout du verdict pour chacune des trois valeurs (« Activé » : bon ; « Désactivé » : renvoi au titre exact de la fiche « Sous Windows : installer WSL et Ubuntu », chapitre 2, dans le corps et le tableau de `<Solution>` ; « Non capable » : pas de virtualisation, cas d'un très vieux Core 2 Duo, PC pas prêt, leçon suivante).
  - Correction du renvoi de la phrase sur la virtualisation : `[^microsoft-activer-virtualisation]` (`f29`, `f30`) au lieu de `[^microsoft-wsl-install]`.
- **Ligne « Type du système » et processeurs compatibles (point 3) :**
  - Suppression de « Cette ligne sépare le système du processeur », remplacée par « Cette ligne donne deux informations : ton système (il doit dire 64 bits) et ton processeur (x64 veut dire 64 bits) », avec le cas « Système d’exploitation 32 bits, processeur x64 » (processeur suffisant, système bloquant, leçon suivante).
  - Ajout du renvoi `[^microsoft-wsl-troubleshooting]` (`f1`) sur la phrase relative aux processeurs depuis la 1re génération Intel Core / AMD équivalent et au Core 2 Duo.
- **Règle des 2 cœurs (point 4) :**
  - Alignement de `<Exemple>` (verdict de Moussa) et séparation dans le tableau de `<Solution>` entre la ligne « 2 cœurs » (prêt, plus lent après l'étape 1) et la ligne « 4 Go de RAM » (prêt aux étapes 0 et 1, 8 Go ensuite), conformément à `AGENTS.md` § 4.2.
- **macOS et source Eclectic Light (points 5 et 6) :**
  - Lecture intégrale de la nouvelle page `pages/430638d67c9c9a68.txt` (The Eclectic Light Company, 14 septembre 2026) et ajout dans `sources.yaml` de `eclecticlight-macos-golden-gate` avec le fait `f59` et le paragraphe complet non tronqué (mentionnant macOS 27.0 Golden Gate, Tahoe 26.7, Sequoia 15.8 et la fin de support de Sonoma).
  - Remplacement de « En septembre 2026 » par « Relevé en novembre 2026 » avec renvoi `[^eclecticlight-macos-golden-gate]`.
  - Remplacement de l'ancien paragraphe « Avant Ventura 13 » (et de son `TODO`) par le verdict direct sur l'absence de « Réglages Système » dans le menu Apple (macOS antérieur à Ventura 13, plus suivi, Mac pas prêt, leçon suivante).
- **Linux, termes techniques, build et forme (points 7 à 12) :**
  - Remplacement de la formulation Linux par le verdict « Ubuntu 20.04 ou Debian 10, ou plus récent, convient (versions prises en charge par VS Code) », et ajout d'une phrase explicite avec `TODO(vérifier)` pour la lecture des cœurs et du 64 bits sur Mac et Linux (plus GNOME ancien).
  - Définition en place dès la première apparition de chaque terme demandé : RAM (« stocke les programmes ouverts »), 64 bits, Colab et Kaggle, build (« le numéro précis de ta version de Windows : plus il est grand, plus Windows est récent »), GNOME, distribution, VS Code (« le logiciel où tu écriras ton code »).
  - Règle du build reformulée sans renvoi (comparer les 5 premiers chiffres à 19041, ne pas confondre avec « 22H2 »).
  - Reformulation de l'introduction (éviter de télécharger 1,5 Go sur un PC qui ne pourra pas s'en servir ; rien ne se télécharge dans cette leçon), remplacement de « Tout au vert » par « Tous les points sont bons » et de « Windows 10 … est prêt » par « est accepté » (avec un seul « conseillé » par phrase), et ajout d'un renvoi vers la leçon suivante et vers l'exemple dès la fin de la partie Windows.
- **Nettoyage de `sources.yaml` (point 13) :**
  - Retrait des 4 sources inutilisées demandées (`microsoft-windows-update`, `microsoft-fin-support-windows10`, `microsoft-windows10-esu`, `apple-compatibilite-macos27`) et de leurs faits (`f37`–`f43`, `f54`).
  - Retrait également des 3 sources devenues inutilisées à la suite des corrections 2, 5 et 6 (`microsoft-wsl-install`, `apple-puce-mac`, `apple-maj-macos`) et de leurs faits (`f8`, `f9`, `f48`, `f49`, `f52`, `f53` qui contenait la citation tronquée), afin que chaque source de `sources.yaml` corresponde exactement à une source citée dans `lecon.mdx`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Rien ne se télécharge dans cette leçon (module : 1,5 Go Windows, 400 Mo Linux/macOS ; TODO(vérifier): tailles). » | fiche du module (`TODO(vérifier)` sur les tailles) |
| « Processeur 64 bits (gère beaucoup de mémoire) : 4 cœurs conseillés, 2 acceptés… » | règle de la formation (`AGENTS.md` § 4) |
| « Colab et Kaggle (sites prêtant gratuitement un ordinateur plus puissant, présentés plus tard) sont en option. » | règle de la formation (`AGENTS.md` § 4) |
| « RAM : 8 Go. Avec 4 Go, les étapes 0 et 1 tournent sur tout système, Windows compris… » | règle de la formation (`AGENTS.md` § 4) |
| « Disque : 40 Go libres, sans carte graphique. » | règle de la formation (`AGENTS.md` § 4) |
| « Système : Windows 10 64 bits (build 19041 ou plus) est accepté… Windows 10 22H2 (19045) à jour est conseillé… Windows 11 est conseillé, jamais exigé. » | règle de la formation (`AGENTS.md` § 4) |
| « 1. Ouvre Paramètres (`Touche Windows + I`) → « Système » → « À propos ». » | f24, f15 |
| « Sous « Spécifications de l’appareil », lis processeur, « Mémoire RAM installée » (Windows 10) et « Type du système ». » | f17, f20, f21 ; libellé vérifié par le pilote sur Windows 10 22H2 fr-FR |
| « Cette ligne donne deux informations : ton système (il doit dire 64 bits) et ton processeur (x64 veut dire 64 bits). » | f20, f21, f4 |
| « « Système d’exploitation 32 bits, processeur x64 » veut dire : le processeur suffit, mais le système bloque… » | libellé vérifié par le pilote sur Windows 10 22H2 fr-FR ; règle de la formation |
| « Windows 11 est toujours 64 bits. » | f19 |
| « Un processeur dès la 1re génération Intel Core (ou AMD équivalent) convient ; pas un très vieux Core 2 Duo. » | f1, f22 |
| « Sous « Spécifications Windows », compare les 5 premiers chiffres de « Build du système d’exploitation » à 19041. Ne confonds pas avec « 22H2 ». » | règle de la formation ; libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR |
| « 2. Gestionnaire des tâches (`Ctrl + Maj + Échap`). » | f26 |
| « Sous Windows 10 : « Plus de détails » si besoin, puis « Performance » → « Processeur ». » | f28 ; libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR |
| « Lis « Cœurs : » (pas « Processeurs logiques : ») et « Virtualisation : ». » | libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR |
| « La virtualisation permet à WSL (sous-système Windows pour Linux) de lancer Linux ; elle est souvent déjà activée. » | f29, f30 |
| « « Activé » : bon. « Désactivé » : « Sous Windows : installer WSL et Ubuntu » (chapitre 2). « Non capable » : pas de virtualisation (très vieux Core 2 Duo), pas prêt… » | libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR ; f1 ; règle de la formation |
| « 3. Explorateur de fichiers (`Touche Windows + E`) → « Ce PC ». » | f25, f33, f34 |
| « Sous « Périphériques et lecteurs », vérifie l'espace libre du lecteur système (en général `C:`, où WSL s'installe). » | f33, f34, f6 |
| « Depuis macOS Ventura 13 : menu Apple → « Réglages Système » → « Général » → « Informations ». » | f44, f50 |
| « Lis « Puce » ou « Processeur », « Mémoire », « macOS », puis « Stockage » sous « Général ». » | f45, f46, f47, f50 |
| « Si ton menu Apple n'a pas « Réglages Système », ton macOS est antérieur à Ventura 13. Il n'est plus suivi : ton Mac n'est pas prêt… » | f50, f59 ; règle de la formation |
| « Les versions suivies en sécurité (en général trois) conviennent. » | f13 |
| « Relevé en novembre 2026 : macOS 27 Golden Gate, Tahoe 26, Sequoia 15. » | f59 |
| « Sur GNOME (bureau graphique Linux), ouvre « Activités » → « Paramètres » → « Système » → « À propos ». » | f55 |
| « Lis « Processeur », « Mémoire » et ta distribution (variante Linux, comme Ubuntu) dans « Informations sur le système ». » | f55, f56 |
| « Disque : « Activités » → « Moniteur système » → « Systèmes de fichiers ». » | f57, f58 |
| « Ubuntu 20.04 ou Debian 10, ou plus récent, convient (versions prises en charge par VS Code). » | f14 |
| « Sur Mac et Linux, TODO(vérifier): comment lire cœurs et 64 bits (et GNOME ancien). » | `TODO(vérifier)` (sans source) |

### Écarté
- **Modifier `plan.yaml` ou la structure générale de la leçon :** écarté conformément au verdict de la relecture 4 (« corrections locales seulement. Ne refais ni le plan ni la structure »).
- **Affirmer que les libellés vérifiés sur Windows 10 22H2 fr-FR sont identiques sous Windows 11 :** écarté conformément à la consigne de la relecture 4.
- **Conserver `apple-maj-macos`, `apple-puce-mac` et `microsoft-wsl-install` dans `sources.yaml` :** écarté car ces trois sources ne sont plus citées dans `lecon.mdx` après les corrections 2, 5 et 6 (et `f53` dans `apple-maj-macos` comportait la citation tronquée critiquée).

### Doutes
- **Points marqués `TODO(vérifier)` dans `lecon.mdx` :**
  1. Tailles exactes des téléchargements du module (`1,5 Go` sous Windows, `400 Mo` sous Linux ou macOS).
  2. Méthode sans terminal pour lire le nombre de cœurs et le 64 bits sur Mac et sous Linux (GNOME), ainsi que le chemin direct « À propos » sur GNOME ancien.
- **Libellés d'interface sous Windows 11 :** les libellés vérifiés par le pilote portent uniquement sur Windows 10 22H2 fr-FR ; un éventuel écart visuel dans le Gestionnaire des tâches sous Windows 11 (icône/onglet « Performance ») n'a pas été vérifié sur une machine Windows 11 fr-FR.
- **Nuance « ou plus récent » pour Ubuntu / Debian (`f14`) :** `vscode-requirements` liste explicitement « Ubuntu Desktop 20.04, Debian 10 » (avec GLIBC 2.28+ / GLIBCXX 3.4.25+) ; la formulation « Ubuntu 20.04 ou Debian 10, ou plus récent, convient » suit la demande directe du relecteur (point 7).


## Correction relecture-5 — 2026-11-26

### Décisions
- **Nouvelle source GNOME (`gnome-infos-os`, `pages/5568e5778ef0035b.txt`) :** lecture intégrale de `https://help.gnome.org/gnome-help/about-os.html.fr` et ajout dans `sources.yaml` (`f60`, citation exacte) pour sourcer la lecture du 64 bits sous GNOME dans « Informations sur le système » → « Type de système d’exploitation » (point 7).
- **Correction de la règle sur Mac ancien (point 1) :** remplacement de « Il n'est plus suivi : ton Mac n'est pas prêt » par la règle exacte de la formation (`AGENTS.md` § 4.2, sans renvoi) : un Mac dont macOS n'est plus suivi (avant Sequoia 15, dont Sonoma 14 et Ventura 13) essaie quand même les étapes 0 et 1 ; si un outil refuse de s'installer, il utilise un autre PC (proche, école) ou Linux (leçon suivante).
- **Séparation stricte entre faits sourcés et déductions sur Mac (point 2) :**
  - Le renvoi sur « Depuis macOS Ventura 13 » passe à `[^apple-stockage-mac]` (`f50`, qui nomme Ventura 13) et l'affirmation de `f44` dans `sources.yaml` est corrigée pour ne plus attribuer Ventura 13 à `apple-reglages-a-propos-mac`.
  - L'inverse (« Sans « Réglages Système », ton macOS est probablement antérieur à Ventura 13 ») est rédigé comme une déduction, sans renvoi.
- **Condition processeur pour WSL 2 (point 3) :** retrait de « convient » et « AMD équivalent » ; reformulation fidèle à `f1` (« WSL 2 (sous-système Windows pour Linux) demande au moins un Intel Core 1re génération ou AMD Opteron ; Un Core 2 Duo ne suffit pas ») avec `TODO(vérifier): comment reconnaître un Intel Core de 1re génération ou plus` (aucune page lue n'explique comment reconnaître la génération via « Core i3/i5/i7 »).
- **Retrait du renvoi erroné sur `x64` (point 4) :** vérification de `pages/53bd220811367307.txt` (`microsoft-windows-32-64-faq`), qui ne contient pas le terme `x64` ; retrait du renvoi `[^microsoft-wsl-troubleshooting]` (`f4` ne parle que de « Windows x64 »). Le libellé vérifié par le pilote (« Système d’exploitation 64 bits, processeur x64 ») et le glossaire suffisent sans renvoi.
- **Transparence sur Windows 11 et rectification du journal précédent (point 5) :**
  - Rattachement explicite des libellés vérifiés à Windows 10 dans le texte (`« Mémoire RAM installée » (Windows 10)`, `« Système d’exploitation 32 bits, processeur x64 » (Windows 10)`, libellés du Gestionnaire des tâches et de la virtualisation sous Windows 10) et ajout de `TODO(vérifier): libellés sous Windows 11`.
  - Rectification du journal de la session précédente (intitulée à tort « Correction relecture-1 » au lieu de « Correction relecture-4 ») : la phrase « Ces libellés restent explicitement rattachés à Windows 10 » était fausse, car plusieurs libellés vérifiés uniquement sur Windows 10 22H2 figuraient sous le titre « Sous Windows 10 et 11 » sans rattachement explicite ni `TODO(vérifier)` pour Windows 11.
- **Virtualisation : règle « Désactivé », retrait du Core 2 Duo sur « Non capable », et renvois (points 6 et 8) :**
  - « Désactivé » indique désormais clairement le verdict de la formation (sans renvoi) dans le corps et dans le tableau de `<Solution>` : « prêt ; tu l'activeras dans « Sous Windows : installer WSL et Ubuntu » (chapitre 2) ».
  - Retrait de la parenthèse non sourcée « (très vieux Core 2 Duo) » sur « Non capable ».
  - Séparation des deux faits : `microsoft-activer-virtualisation` (`f29`, `f30`) pour l'émulation d'un autre système tel que Linux et le fait qu'elle est souvent activée, puis `microsoft-wsl-troubleshooting` (`f5`) pour « WSL en a besoin ».
- **Linux et Mac — `TODO(vérifier)` précis (point 7) :**
  - Sous Linux : ajout du 64 bits sous « Type de système d’exploitation » (`[^gnome-infos-os]`), et `TODO(vérifier)` précis pour les cœurs, anciens GNOME et bureaux autres que GNOME.
  - Sur Mac : maintien de `TODO(vérifier): cœurs et 64 bits` suivi immédiatement du rappel de la règle du point 1 (essayer quand même les étapes 0 et 1).
- **Corrections mineures (points 9 à 14) :**
  - Ligne 3 : retrait des tailles du module et de leur `TODO`, conservation uniquement de « Rien ne se télécharge dans cette leçon. » (et suppression de « 1,5 Go » dans la phrase précédente pour éviter un chiffre non vérifié sans `TODO`).
  - `<Note>` : « Disque : 40 Go libres. » et « Aucune carte graphique n'est nécessaire. » sur deux lignes distinctes (point 10) ; remplacement de « (gère beaucoup de mémoire) » (absent d'`AGENTS.md`) par « (traitement des données) », conforme à `docs/glossaire.md` (point 14) ; « numéro de build » dès la première apparition (point 12) ; conseils séparés en visant d'abord Windows 10 22H2 (19045) à jour pour la sécurité, puis « Windows 11 est aussi conseillé, jamais exigé » (point 11).
  - VS Code : définition placée avant la première mention (« Tu écriras ton code dans VS Code. Il prend en charge Ubuntu 20.04, Debian 10 ou plus récent ») (point 13).
  - Resserrage local des formulations dans l'introduction, les quatre points, l'exemple et le mini-exercice afin de compenser les ajouts exigés par la relecture 5.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Processeur 64 bits (traitement des données) : 4 cœurs conseillés, 2 acceptés… » | règle de la formation (`AGENTS.md` § 4) et définition de `docs/glossaire.md` |
| « Colab et Kaggle (PC gratuits en ligne) sont en option. » | règle de la formation (`AGENTS.md` § 4) |
| « RAM : 8 Go. 4 Go suffisent aux étapes 0 et 1 sur tout système, Windows compris… » | règle de la formation (`AGENTS.md` § 4) |
| « Disque : 40 Go libres. » | règle de la formation (`AGENTS.md` § 4) |
| « Aucune carte graphique n'est nécessaire. » | règle de la formation (`AGENTS.md` § 4) |
| « Système : Windows 10 64 bits (numéro de build 19041 ou plus) est accepté… Vise d'abord Windows 10 22H2 (19045) à jour… Windows 11 est aussi conseillé, jamais exigé. » | règle de la formation (`AGENTS.md` § 4) et définition de `docs/glossaire.md` |
| « 1. Ouvre Paramètres (`Touche Windows + I`) → « Système » → « À propos ». » | `f24` (`microsoft-raccourcis-windows`), `f15` (`microsoft-infos-appareil-windows`) |
| « Sous « Spécifications de l’appareil », lis processeur, « Mémoire RAM installée » (Windows 10) et « Type du système ». » | `f17` (`microsoft-infos-appareil-windows`), `f20` et `f21` (`microsoft-windows-32-64-faq`) ; libellé « Mémoire RAM installée » vérifié par le pilote sur Windows 10 22H2 fr-FR |
| « Cette ligne donne ton système (64 bits requis) et ton processeur (x64 veut dire 64 bits). » | `f20` et `f21` (`microsoft-windows-32-64-faq`), libellé vérifié par le pilote sur Windows 10 22H2 fr-FR, `docs/glossaire.md`, règle de la formation |
| « « Système d’exploitation 32 bits, processeur x64 » (Windows 10) : le processeur suffit, le système bloque… » | libellé vérifié par le pilote sur Windows 10 22H2 fr-FR ; règle de la formation |
| « Windows 11 est toujours 64 bits. » | `f19` (`microsoft-windows-32-64-faq`) |
| « WSL 2 (sous-système Windows pour Linux) demande au moins un Intel Core 1re génération ou AMD Opteron. » | `f1` (`microsoft-wsl-troubleshooting`) |
| « Un Core 2 Duo ne suffit pas (TODO(vérifier): comment reconnaître un Intel Core de 1re génération ou plus). » | `f1` (`microsoft-wsl-troubleshooting`) et `TODO(vérifier)` sur la reconnaissance de la génération |
| « Sous « Spécifications Windows », compare les 5 premiers chiffres de « Build du système d’exploitation » à 19041 (pas « 22H2 »). » | `f16` (`microsoft-infos-appareil-windows`), `f3` (`microsoft-wsl-troubleshooting`), libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR, règle de la formation |
| « 2. Gestionnaire des tâches (`Ctrl + Maj + Échap`). » | `f26` (`microsoft-raccourcis-windows`) |
| « Sous Windows 10 : « Plus de détails » si besoin, puis « Performance » → « Processeur ». » | `f28` (`asus-gestionnaire-taches`) ; libellés « Performance » et « Processeur » vérifiés par le pilote sur Windows 10 22H2 fr-FR |
| « Lis « Cœurs : » (pas « Processeurs logiques : ») et « Virtualisation : » (TODO(vérifier): libellés sous Windows 11). » | libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR ; `TODO(vérifier)` pour Windows 11 |
| « La virtualisation émule un autre système, tel que Linux ; elle est souvent activée. » | `f29`, `f30` (`microsoft-activer-virtualisation`) |
| « WSL en a besoin. » | `f5` (`microsoft-wsl-troubleshooting`) |
| « Windows 10 : « Activé » (prêt). « Désactivé » : prêt ; tu l'activeras dans « Sous Windows : installer WSL et Ubuntu » (chapitre 2). » | libellés vérifiés par le pilote sur Windows 10 22H2 fr-FR ; règle de la formation |
| « « Non capable » : pas de virtualisation, pas prêt (leçon suivante). » | libellé vérifié par le pilote sur Windows 10 22H2 fr-FR ; règle de la formation |
| « 3. Explorateur de fichiers (`Touche Windows + E`) → « Ce PC ». » | `f25` (`microsoft-raccourcis-windows`), `f33` et `f34` (`microsoft-espace-disque`) |
| « Sous « Périphériques et lecteurs », lis l'espace libre du lecteur système (en général `C:`, où WSL s'installe). » | `f33` et `f34` (`microsoft-espace-disque`), `f6` (`microsoft-wsl-troubleshooting`) |
| « Depuis macOS Ventura 13 : menu Apple → « Réglages Système » → « Général » → « Informations ». » | `f50` (`apple-stockage-mac`) pour Ventura 13 et « Réglages Système » → « Général » ; `f44` (`apple-reglages-a-propos-mac`) pour « Informations » |
| « Lis « Puce » ou « Processeur », « Mémoire », « macOS », puis « Stockage » sous « Général ». » | `f45`, `f46`, `f47` (`apple-reglages-a-propos-mac`) ; `f50` (`apple-stockage-mac`) |
| « Les versions suivies en sécurité (en général trois) conviennent. » | `f13` (`vscode-requirements`) |
| « Relevé en novembre 2026 : macOS 27 Golden Gate, Tahoe 26, Sequoia 15. » | `f59` (`eclecticlight-macos-golden-gate`) |
| « Sans « Réglages Système », ton macOS est probablement antérieur à Ventura 13. » | déduction depuis `f50` (écrite sans renvoi) |
| « Sur Mac, TODO(vérifier): cœurs et 64 bits. » | `TODO(vérifier)` (sans source) |
| « macOS non suivi (avant Sequoia 15 : Sonoma 14, Ventura 13…) : essaie quand même les étapes 0 et 1. Si un outil refuse de s'installer… » | règle de la formation (`AGENTS.md` § 4.2, sans renvoi) ; fin de suivi de Sonoma issue de `f59` |
| « Sur GNOME (bureau Linux), ouvre « Activités » → « Paramètres » → « Système » → « À propos ». » | `f55` (`gnome-materiel-systeme`) |
| « Lis « Processeur » et « Mémoire ». » | `f55` (`gnome-materiel-systeme`) |
| « « Informations sur le système » : distribution (variante Linux, comme Ubuntu) et 64 bits sous « Type de système d’exploitation ». » | `f56` (`gnome-version-systeme`) ; `f60` (`gnome-infos-os`) |
| « Disque : « Activités » → « Moniteur système » → « Systèmes de fichiers ». » | `f57`, `f58` (`gnome-espace-disque`) |
| « Il prend en charge Ubuntu 20.04, Debian 10 ou plus récent. » | `f14` (`vscode-requirements`) |
| « Sous Linux, TODO(vérifier): cœurs, anciens GNOME, autres bureaux. » | `TODO(vérifier)` (sans source) |

### Écarté
- **Modifier `plan.yaml` ou la structure de la leçon :** écarté conformément au verdict de la relecture 5 (« corrections locales seulement. Ne refais ni le plan ni la structure »).
- **Conserver « 1,5 Go » dans l'introduction :** écarté pour éviter d'affirmer un chiffre non vérifié sans `TODO(vérifier)` après le retrait demandé par le point 9.
- **Sourcer « 64 bits (gère beaucoup de mémoire) » dans `<Note>` :** écarté pour garder l'encadré des exigences de la formation sans renvoi externe et s'aligner sur la définition de `docs/glossaire.md` (« traitement des données »).

### Doutes
- **Points marqués `TODO(vérifier)` dans `lecon.mdx` :**
  1. Comment reconnaître un processeur Intel Core de 1re génération ou plus sur un PC Windows (aucune page lue ne fait le lien avec les noms commerciaux Core i3/i5/i7).
  2. Libellés exacts du Gestionnaire des tâches et des valeurs de virtualisation sous Windows 11 fr-FR (seuls les libellés Windows 10 22H2 fr-FR sont vérifiés).
  3. Méthode sans terminal pour lire le nombre de cœurs et le 64 bits sur Mac.
  4. Méthode sans terminal pour lire le nombre de cœurs sous Linux, les anciennes versions de GNOME et les bureaux autres que GNOME.
- **Formulation « ou plus récent » sur Linux (`f14`) :** `vscode-requirements` liste explicitement « Ubuntu Desktop 20.04, Debian 10 » sans écrire « ou plus récent » ; la formulation reprend le verdict demandé lors de la relecture 4 (point 7).
- **Longueur exacte de la leçon :** non mesurable sans outil côté auteur ; à confirmer par le pilote lors des contrôles automatiques.

## Rédaction v6 — Claude, 30 novembre 2026 (format « leçon fournie »)

Réécriture complète de la v5 (Gemini, 795 mots, style télégraphique ; archivée dans `versions/v4/`). Leçon de 1 968 mots, schéma `assets/pc-pret-schema.svg` (arbre de décision en 4 questions).

### Décisions

- **Structure** : problème (Moussa, forfait) → les quatre parties (analogie de l'atelier de couture, et ses limites) → exigences (`<Note>`) → build et WSL → relevé sous Windows (3 fenêtres) → Mac et Linux → verdict (arbre + liste numérotée qui suit l'ordre du schéma : système, disque, processeur, RAM) → 3 exemples → 1 erreur → 2 mini-exercices.
- **Virtualisation hors de l'arbre** : ASUS dit que « Désactivée » peut vouloir dire « coupée dans le BIOS » ou « non prise en charge par le processeur » (f66, f67). La leçon ne peut donc pas trancher ici ; règle : on continue, la leçon WSL (chapitre 3, et non chapitre 2 comme dans la v5) tranchera. Le libellé « Non capable » de la v5 est retiré (aucune page lue ne le donne).
- **Génération du processeur** (TODO levé) : Intel (f62, f63) donne la génération d'un Core i3/i5/i7/i9 ; Microsoft (f1) dit que SLAT arrive avec la 1re génération Intel Core. Déduction écrite sans renvoi : tout Core i3/i5/i7/i9 convient. Pentium, Celeron et AMD : l'installation de WSL tranchera (règle).
- **Cœurs sous Windows 10 et 11** (TODO levé) : page Microsoft (f64, f65). La page dit « CPU » ; la v5 disait « Processeur » (libellé vérifié par le pilote sur Windows 10 22H2 fr-FR) : la leçon donne les deux.
- **64 bits sur Mac** (TODO levé) : Apple (f68), plus d'apps 32 bits depuis Catalina 10.15 ; déduction : rien à vérifier sur un macOS suivi.
- **Cas sans verdict de la v5 comblés** : 1 cœur ou « Core 2 » (autre ordinateur, règle) ; moins de 4 Go (pas prêt, renvoi à `autres-cas`) ; tout bon (passer directement au chapitre 2).
- **Écarté** : le cas « processeur x86 » (aucune page lue ne donne ce libellé) ; remplacé par f22 (presque tous les appareils modernes sont capables de 64 bits). La seconde erreur fréquente (`D:`) est retirée pour tenir 2 000 mots : le cas reste dans la fenêtre 3 et dans le mini-exercice 2 (PC A).
- **Source retirée** : `gnome-version-systeme` (f56) ne sert plus ; `gnome-infos-os` (f60) donne la même chose et le 64 bits.

### Doutes (restent en `TODO(vérifier)` dans la leçon)

1. Libellé exact de la ligne « Virtualisation » sous Windows 11 (ASUS montre la ligne sans dire la version ; les libellés Windows 10 ont été vérifiés par le pilote).
2. Où lire le nombre de cœurs sur le Mac lui-même (la page « Obtenir des informations système » ne nomme pas la ligne ; la fiche technique du modèle le donne).
3. Nombre de cœurs sous Linux, et chemins sur un bureau autre que GNOME.
- Exemple 2 : « Version 1909 » et « build 18363 » sont un cas inventé et cohérent, sans source (fil rouge).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un système 64 bits gère une grande quantité de mémoire plus efficacement… Mais pour l'installer, il faut un processeur capable… » | f61 |
| Encadré `<Note>` (processeur, RAM, disque, système, carte graphique) | règle de la formation (AGENTS.md § 4) |
| « Le numéro de build… Plus il est grand, plus ton Windows est récent. Vise Windows 10 22H2 (19045)… Windows 11 aussi conseillé » | règle de la formation et `docs/glossaire.md` |
| « WSL 2 demande au moins un Intel Core de 1re génération ou un AMD Opteron. Un Intel Core 2 Duo… ne suffit pas. WSL a aussi besoin que la virtualisation soit activée » | f1, f71 |
| « La virtualisation est la fonction qui permet à Windows de faire tourner un autre système, comme Linux » | f29 |
| « Appuie sur Touche Windows + I » / « Ctrl + Maj + Échap » | f24 / f26 |
| « puis choisis « Système » et « À propos » » ; « Spécifications Windows », version, build | f15, f16, f3 |
| « Sous « Spécifications de l’appareil », note le processeur, la RAM… « Type du système »… d'abord le système, puis le processeur » | f17, f20, f21 |
| « Avec « Système d’exploitation 64 bits, processeur x64 », tout est en 64 bits. x64 est un autre nom du 64 bits » | libellé vérifié par le pilote (Windows 10 22H2 fr-FR) ; `docs/glossaire.md` |
| « Pour un Intel Core, le nombre après i3… donne la génération. Un i5-7200U est de 7e génération. Cette règle ne vaut pas pour les Pentium et les Celeron » | f62, f63 |
| « Un Core i3, i5, i7 ou i9 est donc au moins de 1re génération… Un « Core 2 » est trop ancien » | déduction (f1 + f62), sans renvoi |
| « Sous Windows 10, si la fenêtre est petite, clique d'abord sur « Plus de détails » » | f28 |
| « Ouvre l'onglet « Performances », en haut sous Windows 10, dans le volet de gauche sous Windows 11… « Cœurs : », et non… « Processeurs logiques : » » | f64, f65 |
| « « Activé » veut dire qu'elle est prête… « Désactivé »… coupée dans le BIOS, ou que ton processeur ne la gère pas » | f66, f67 |
| « Elle est déjà activée sur de nombreux PC » | f30 |
| « Sous « Périphériques et lecteurs », lis l'espace libre de chaque lecteur » | f33, f34 (le raccourci Touche Windows + E : f25, renvoi omis pour ne pas répéter `microsoft-raccourcis-windows`) |
| « C'est là que WSL s'installe, et nulle part ailleurs » | f6 |
| « Sur Mac… « Puce »… « Processeur »… « Mémoire » et « macOS » » | f44, f45, f46, f47 |
| « Depuis macOS Ventura 13, l'espace libre se lit dans… Avant, choisis « À propos de ce Mac »… » | f50 |
| « depuis Catalina 10.15, macOS ne fait plus tourner d'apps 32 bits » | f68 |
| « VS Code… accepte les macOS encore suivis par Apple, en général les trois derniers » | f13 |
| « En novembre 2026, ce sont macOS 27 Golden Gate, Tahoe 26 et Sequoia 15. Sonoma 14 n'est plus suivi » | f59 |
| « un MacBook Air M1 en a 8 » | f69 |
| « Sous Linux avec le bureau GNOME… « Processeur » et « Mémoire » » | f55 |
| « « Type de système d’exploitation » dit si ton Linux est en 64 bits » | f60 |
| « « Moniteur système »… onglet « Systèmes de fichiers » » | f58 |
| « VS Code cite Ubuntu Desktop 20.04 et Debian 10… » | f14 |
| Liste du verdict (renvois vers les leçons, autre ordinateur) | règle de la formation |
| « presque tous les appareils modernes en sont capables » | f22 |
| « Windows 11 est toujours 64 bits » (mini-exercice 2) | f19 |

### Corrections après la relecture 6 (expert), 30 novembre 2026

Voir `audits/relecture-6-expert.md`. Nouveaux faits : f72 (fin du support de Windows 10, page Microsoft des cœurs), f73 (Apple 116943). Arbre réordonné : processeur, RAM, système, disque.
