## Recherche — 2026-11-26

### Décisions
- Réutilisation prioritaire des 7 pages officielles Microsoft déjà lues et vérifiées dans `../passer-64-bits/pages/` et listées par le cadrage (`software-download/windows10`, `d8369486-3e33-7d9c-dccc-859e2b022fc7`, `activer-windows-c39005d4-...`, `obtenir-de-l-aide-sur-les-erreurs-d-activation-de-windows-09d8fb64-...`, `windows-32-bits-et-64-bits-forum-aux-questions-c6ca9541-...`, `sauvegarde-et-restauration-avec-l-historique-des-fichiers-7bf065bf-...`, `options-de-r%C3%A9cup%C3%A9ration-dans-windows-31ce2444-...`), car elles couvrent déjà les libellés d'interface en français et les faits clés repris après la coupe de `passer-64-bits`.
- Ajout de 5 pages officielles Microsoft complémentaires (12 candidats au total, dans la limite de 3 à 12 pages), toutes vérifiées par des requêtes ciblées avant sélection :
  - `learn.microsoft.com/fr-fr/windows-hardware/manufacture/desktop/secure-boot` et `disabling-secure-boot` pour la définition officielle du démarrage sécurisé et les conditions de sa réactivation (point 1 du cadrage).
  - `learn.microsoft.com/fr-fr/windows-server/storage/disk-management/overview-of-disk-management` pour documenter en français les notions de partition et d'espace non alloué (point 2 du cadrage).
  - `support.microsoft.com/fr-fr/windows/r%C3%A9soudre-les-probl%C3%A8mes-de-connexion-wi-fi-dans-windows-9424a1f7-6a3b-65a6-4d78-7f07eee84d2c` pour le dépannage du Wi-Fi et du pilote réseau après une installation propre (point 3 du cadrage).
  - `support.microsoft.com/en-us/windows/move-your-files-to-a-new-windows-pc-using-an-external-storage-device-dd139b2e-bc73-4431-8e6e-c96e10dffdf5` pour documenter la restauration par copie manuelle depuis un support de stockage externe (point 4 du cadrage), en complément de l'Historique des fichiers.
- Chaque question de recherche (1 à 5) est couverte par au moins deux pages candidates officielles dans `repond_a`.
- Les règles propres à la formation (brancher le chargeur, faire l'activation et Windows Update hors forfait sans utiliser le partage de connexion du téléphone, réinstaller les logiciels depuis leur site officiel, garder 40 Go libres, refaire les vérifications de `pc-pret` et `pc-pas-pret`) ne figurent pas dans `questions`, conformément à la règle 7.

### Écarté
- Pages tierces, guides non officiels, vidéos et forums vus dans les résultats (`youtube.com`, `reddit.com`, `lecrabeinfo.net`, `pureinfotech.com`, `ninjaone.com`, `winzipsystemtools.com`, `blackview.hk`, `ituonline.com`, `startupdefense.io`, `ssls.com`, `oppshop.fr`, `reviversoft.com`, `scribd.com`, `techtarget.com`, `wikihow.com`, `developpez.com`, `cscc.edu`, `technologylocker.com.au`, `zendesk.com`, `anct.gouv.fr`, `acer.com`) : écartés au profit des sources primaires officielles Microsoft.
- URLs Microsoft Support dont le GUID n'a pas été confirmé lors des recherches de vérification (`db5cb517-73d8-4f10-918d-f5e27a942a78`, `39f37cbb-d372-5ab9-c6d5-866412f864fa`, `c14d8966-d30d-9b59-a292-628d085df5dc`, `e374df44-cdf6-0d19-d2d7-b82b9978aa5a`, `ec8adf4e-22d8-4f8e-b3ae-f3f787fefd90`, `d7168190-5588-4689-93c6-53d962f5148b`, ainsi que la version `fr-fr` non indexée de `dd139b2e-bc73-4431-8e6e-c96e10dffdf5`) : écartées pour éviter des liens cassés (404) ou non vérifiés.
- `https://support.microsoft.com/fr-fr/windows/mettez-%C3%A0-jour-windows-3c5ae7fc-9fb6-9af1-1984-b5e0412c556a` (déjà lue dans `pc-pas-pret`) et `https://support.microsoft.com/en-us/windows/update-drivers-through-device-manager-in-windows-ec62f46c-ff14-c91d-eead-d7126dc1f7b6` : écartées à ce stade pour rester dans le plafond de 12 pages candidates, car `software-download/windows10` documente déjà la procédure Windows Update (`Rechercher des mises à jour`) et la consultation du site du fabricant ; elles pourront être ajoutées à l'extraction si besoin.
- `https://learn.microsoft.com/fr-fr/windows-hardware/manufacture/desktop/hard-drives-and-partitions` : orientée déploiement OEM/fabrication (`diskpart`, disques 4Kn, scripts UEFI/GPT) ; `overview-of-disk-management` a été préférée pour définir simplement une partition et l'espace non alloué.
- `https://support.microsoft.com/fr-fr/windows/sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338` : déjà vérifiée dans `passer-64-bits` comme centrée sur l'application cloud Sauvegarde Windows / OneDrive, donc non retenue pour une restauration locale hors forfait.

### Doutes
- **Différences d'écrans entre Windows 11 et Windows 10 lors de l'installation propre** : `d8369486-3e33-7d9c-dccc-859e2b022fc7` décrit les libellés d'installation propre de Windows 11 (`Installer Windows 11`, `Sélectionner un emplacement pour installer Windows 11`), tandis que `software-download/windows10` mentionne `Installer Windows` sans détailler l'écran d'installation personnalisée ni la suppression des partitions sous Windows 10. Aucune page officielle Microsoft Support en français décrivant spécifiquement les anciens écrans Windows 10 (« Personnalisé : installer uniquement Windows (avancé) ») n'a été trouvée ; il faudra vérifier à l'extraction et conserver un `TODO(vérifier): libellés exacts sous Windows 10` si aucune page lue ne les donne.
- **Intitulé de la clé USB dans le menu de démarrage** : varie selon le constructeur du PC et de la clé USB ; à vérifier si l'une des pages lues en dit davantage, sinon laisser un `TODO(vérifier)` ou formuler sans inventer de libellé.
- **Réactivation du démarrage sécurisé et définition grand public** : il reste à vérifier, une fois `secure-boot` et `disabling-secure-boot` lues par le pilote, si Microsoft y recommande explicitement de réactiver le démarrage sécurisé après une désactivation temporaire (la recherche suggère que réactiver le démarrage sécurisé peut parfois demander de restaurer les paramètres d'usine selon le matériel ; sinon `TODO(vérifier)`).
- **Définition simple d'une partition dans `overview-of-disk-management`** : vérifier à la lecture si cette page Microsoft Learn contient une phrase exploitable pour définir « partition » au niveau B1, ou si une page complémentaire sera nécessaire.
- **Page de transfert de fichiers en anglais (`dd139b2e-bc73-4431-8e6e-c96e10dffdf5`)** : le GUID n'a été confirmé qu'en `en-us`, pas en `fr-fr`. À la rédaction, ne pas traduire les libellés d'interface anglais non confirmés par une page `fr-fr` (règle 8), et décrire la copie manuelle en termes simples ou avec `TODO(vérifier)` si un libellé précis manque.

## Extraction — 2026-11-26

### Décisions
- Lecture intégrale des 11 pages effectivement récupérées dans `pages.yaml` et extraction de 51 faits (`f1` à `f51`) couvrant les 5 questions de `candidats.yaml` (`questions_sans_source: []`), y compris le branchement préalable de la clé USB (`f49`), la saisie directe d'une clé de produit pendant la réinstallation (`f50`) et le menu « Restaurer les versions précédentes » de l'Historique des fichiers (`f51`).
- Pour `ms-erreurs-activation` et `ms-activer-windows`, toutes les citations retenues proviennent de la section **Windows 10** de chaque page (et non de la section Windows 11), afin de correspondre exactement au cas de la leçon (passage de Windows 10 32 bits à Windows 10 64 bits).
- La page `https://learn.microsoft.com/fr-fr/windows-hardware/manufacture/desktop/secure-boot` ayant renvoyé une erreur 404 dans `pages.yaml`, elle n'est pas listée dans `sources.yaml`. Son rôle est couvert par `ms-demarrage-securise` (`disabling-secure-boot`), qui contient la définition du démarrage sécurisé (`f4`), les précautions BIOS (`f5`, `f8`) et les étapes de réactivation (`f6`, `f7`).
- Pour `ms-reinstaller-support`, le fait `f10` consigne explicitement que la procédure pas à pas décrit les écrans de Windows 11, afin que la rédaction signale honnêtement les différences possibles sous Windows 10.
- Chaque citation est recopiée mot pour mot sur une seule ligne depuis le fichier `.txt` correspondant (en conservant les espaces insécables, apostrophes typographiques et formulations originales de Microsoft, y compris certaines traductions imparfaites de Microsoft Support).

### Écarté
- `https://learn.microsoft.com/fr-fr/windows-hardware/manufacture/desktop/secure-boot` : non lue (HTTP 404 dans `pages.yaml`), donc exclue de `sources.yaml` ; pas de nouvelle recherche nécessaire puisque `ms-demarrage-securise` répond déjà à la question 1.
- Section « Mise à niveau sur place » (`setup.exe` depuis Windows) de `ms-reinstaller-support` et `ms-telecharger-w10` : non applicable au passage de Windows 32 bits à 64 bits, qui exige une installation propre avec reformatage.
- Étapes avancées de dépannage réseau de `ms-depannage-wifi` (`netsh`, `ipconfig`, `ping`, réinitialisation réseau, proxy, DNS) : hors périmètre de cette leçon (le terminal n'est enseigné qu'à la leçon `terminal`). Seules les pistes utiles juste après réinstallation (pilote réseau sur clé USB depuis un autre PC, câble Ethernet, vérification dans le Gestionnaire de périphériques) ont été extraites.
- Codes d'erreur d'activation hors cadrage dans `ms-erreurs-activation` (licences en volume KMS, changement de carte mère, Windows Insider) : écartés pour garder la leçon ciblée sur la réinstallation 32 → 64 bits.

### Doutes
- **Libellés exacts des écrans d'installation propre sous Windows 10** : `ms-reinstaller-support` décrit les écrans de Windows 11 (« Installer Windows 11 », « Sélectionner un emplacement pour installer Windows 11 », « Prêt pour l’installation »), et `ms-telecharger-w10` ne détaille pas l'écran « Personnalisé : installer uniquement Windows (avancé) » ni l'écran de suppression des partitions sous Windows 10. Conformément au cadrage, la rédaction devra signaler que les écrans de Windows 10 peuvent différer et indiquer `TODO(vérifier): libellés exacts sous Windows 10`.
- **Intitulé de la clé USB dans le menu de démarrage** : aucune page lue ne précise comment la clé USB est nommée dans le menu de démarrage (cela dépend du fabricant du PC et de la clé). La rédaction ne devra pas inventer de libellé d'interface.
- **Chaîne exacte affichée dans « Type du système »** : `ms-faq-32-64` confirme les libellés « Paramètres > Système > À propos de », « Spécifications de l’appareil » et « Type du système », mais ne cite pas littéralement le texte « Système d’exploitation 64 bits, processeur x64 » mentionné dans le cadrage. À la rédaction, vérifier si cette formulation exacte est déjà établie dans `pc-pret` ou garder `TODO(vérifier): libellé exact` si elle n'est pas prouvée par une source lue.
- **Définition grand public de « partition »** : `ms-gestion-disques` montre concrètement que le Disque 0 comporte plusieurs partitions (C: pour Windows, EFI, récupération) sans formuler une définition de dictionnaire. Cela suffit pour expliquer simplement ce que sont les partitions du Disque 0, sans inventer de détail technique supplémentaire.
- **Libellés français de la copie manuelle (`ms-transferer-externe`)** : la page officielle lue est en anglais (`en-us`). À la rédaction, ne pas traduire ses libellés d'interface anglais (`Copy to`, `Choose location...`) en faux libellés français (règle 8) : décrire la copie en termes généraux ou utiliser `TODO(vérifier): libellé exact` si un bouton précis est nommé.
- **Restauration par l'Historique des fichiers après une réinstallation propre** : `ms-historique-fichiers` documente les libellés « Restaurer » et « Restaurer sur... » via « Versions précédentes » dans l'Explorateur de fichiers, mais ne détaille pas la reconnexion préalable d'une ancienne sauvegarde Historique des fichiers sur un Windows fraîchement réinstallé. À la rédaction, rester strictement dans ce que dit la source ou signaler ce point en `TODO(vérifier)`.

## Plan — 2026-11-26

### Décisions
- **Continuité exacte avec `passer-64-bits`** : la leçon démarre exactement là où `passer-64-bits` s'arrête (clé USB 64 bits de 16 Go prête, édition Windows 10 Famille et langue Français notées, sauvegarde et pilote réseau copiés et testés sur un disque externe débranché) et reprend Moussa et Mariam à Bamako pour l'exemple, avec un nouveau personnage (Salif à Ouagadougou) pour le mini-exercice.
- **Découpage en quatre étapes chronologiques** qui couvrent les six exigences du cadrage tout en restant dans la cible de 800 mots à la rédaction : (1) démarrer sur la clé USB (chargeur, menu BIOS/UEFI, arrêt complet, démarrage sécurisé et réactivation), (2) suivre les écrans d'installation sans toucher à un autre disque que le Disque 0, (3) vérifier le 64 bits, rétablir le réseau si besoin, activer Windows et lancer Windows Update / pilotes hors forfait, (4) restaurer ses fichiers, réinstaller les logiciels depuis leurs sites officiels et refaire les contrôles de `pc-pret` et `pc-pas-pret`.
- **Encadrés `<Erreur>` préparés dans `pieges`** : séparation nette entre mauvaise édition installée (`0xC004F212`, `f34`–`f37`) et activation refusée (`0x803F7001`, ou réseau/pare-feu `0xC004FC03` et `0x8007267C`, `f40`–`f43`), conformément au cadrage et aux faits Windows 10 de `sources.yaml`.
- **Libellés fidèles aux sources** : pour l'arrêt complet (`f3`), reprise du libellé exact de `ms-telecharger-w10` (« bouton d'alimentation » dans le menu Démarrer ou sur l'écran de connexion, puis « Arrêter ») plutôt que « Marche/Arrêt » qui ne figure pas dans les citations extraites. Pour les écrans d'installation (`f10`), indication explicite que la page détaillée Microsoft décrit Windows 11 et que les libellés sous Windows 10 (y compris l'écran d'installation personnalisée) portent `TODO(vérifier): libellés exacts sous Windows 10`.
- **`termes_nouveaux: []`** : la fiche indique « Termes prévus par la fiche : aucun » et les termes « partition » et « démarrage sécurisé » ne figurent pas dans `docs/glossaire.md`. Ils seront définis en français simple dès leur première apparition dans le texte, conformément à `AGENTS.md` § 5 et au cadrage, sans être déclarés comme nouveaux termes du glossaire.
- **`notions_prealables: [pc-pret, pc-pas-pret, passer-64-bits]`** : uniquement des notions figurant dans la liste « Déjà enseigné », chacune réellement mobilisée dans la leçon.

### Écarté
- **Faits `f38` et `f39` (code `0xC004F210`)** : écartés du plan car redondants avec `0xC004F212` (`f35`–`f37`), déjà demandé par le cadrage pour le cas de la mauvaise édition ; éviter d'accumuler les codes d'erreur facilite la lisibilité B1 et le respect de la limite de 800 mots.
- **Fait `f8` (restauration à l'état d'usine pour réactiver le démarrage sécurisé)** : écarté du plan pour ne pas alourdir la section sur le démarrage sécurisé ni inquiéter inutilement l'apprenant ; `f6` et `f7` couvrent déjà la réactivation et le retour arrière si le PC ne démarre pas.
- **Exemple en code (`langage: aucun`, `executable: false`)** : le terminal n'a pas encore été enseigné (il arrive à la leçon `terminal`) ; un exemple narratif structuré pas à pas est cohérent avec `pc-pret`, `pc-pas-pret` et `passer-64-bits`.

### Doutes
- **Une idée nouvelle ou deux temps dans la même leçon ?** : la leçon rassemble deux temps complémentaires (l'installation propre depuis la clé USB, puis la remise en état après installation : 64 bits, réseau, activation, pilotes, restauration). C'est un choix assumé par le cadrage suite à la coupe de `passer-64-bits` en deux ; il faudra veiller à la rédaction à rester très concis (800 mots au plus) et en phrases complètes B1 sans tomber dans le style télégraphique.
- **Libellés exacts des écrans d'installation sous Windows 10** : `f10` confirme que `ms-reinstaller-support` documente les écrans de Windows 11 ; les écrans d'installation personnalisée et de suppression des partitions sous Windows 10 ne sont pas prouvés par une page lue, d'où le maintien obligatoire du `TODO(vérifier): libellés exacts sous Windows 10`.
- **Libellé exact « Système d’exploitation 64 bits, processeur x64 »** : `ms-faq-32-64` (`f24`, `f25`) confirme « Paramètres > Système > À propos de », « Spécifications de l’appareil » et « Type du système », mais ne cite pas littéralement cette chaîne. Elle figure déjà dans `pc-pret/lecon.mdx` ; à la rédaction, ne pas placer de renvoi `[^ms-faq-32-64]` sur la chaîne littérale elle-même (règle 14).
- **Libellés français de la copie manuelle et reconnexion de l'Historique des fichiers** : `ms-transferer-externe` (`f46`–`f48`) étant en anglais, la rédaction décrira la copie manuelle dans l'Explorateur de fichiers sans traduire ses boutons (`Copy to`, `Choose location...`). De même, `ms-historique-fichiers` (`f44`, `f45`, `f51`) ne détaille pas la reconnexion préalable d'un disque d'Historique des fichiers sur un Windows fraîchement réinstallé ; la rédaction devra s'en tenir à ce que la source prouve ou signaler ce point en `TODO(vérifier)`.
- **Taille exacte des téléchargements post-installation (Windows Update et pilotes)** : aucune source lue ne fournit de taille chiffrée ; maintenir un `TODO(vérifier)` à la rédaction conformément à la règle 13.

## Rédaction — 2026-11-26

### Décisions
- **Structure en 4 étapes chronologiques** fidèle à `plan.yaml` et au cadrage : (1) démarrer sur la clé USB, (2) suivre les écrans d'installation avec un seul encadré `<Attention>` sur le Disque 0 / Disque 1, (3) vérifier le 64 bits, le réseau, l'activation, Windows Update et les pilotes hors forfait, (4) restaurer ses fichiers et refaire les contrôles finaux. Suivent les deux encadrés `<Erreur>` demandés par le cadrage (`0xC004F212` et `0x803F7001` / erreurs réseau), l'`<Exemple>` (Moussa et Mariam à Bamako, continuité exacte de `passer-64-bits`) et le `<MiniExercice>` (Salif à Ouagadougou).
- **Séparation stricte des sources et des règles de la formation (règles 7 et 14)** : aucun renvoi `[^id]` sur les règles de la formation (chargeur, connexion hors forfait, coût zéro, logiciels depuis leurs sites officiels, 40 Go libres, contrôles finaux), ni sur les déductions ou rappels d'autres leçons (`« Système d’exploitation 64 bits, processeur x64 »` placé après le renvoi `[^ms-faq-32-64]`, `(son nom varie selon le fabricant)` placé après `[^ms-telecharger-w10]`, `(en 64 bits)` placé après `[^ms-telecharger-w10]`). Aucun renvoi répété dans un même paragraphe.
- **Libellés d'interface (règle 8)** : reprise exacte des libellés français présents dans `sources.yaml` ; aucun bouton anglais de `ms-transferer-externe` (`Copy to`, `Choose location...`) traduit.
- **Doutes rendus visibles dans la leçon (règle 5)** : trois `TODO(vérifier)` explicitement présents dans le texte : libellés exacts des écrans sous Windows 10, taille des téléchargements post-installation (Windows Update), reconnexion d'un disque d'Historique des fichiers après réinstallation propre.
- **Accessibilité pour Awa** : les identifiants internes (`pc-pret`, `pc-pas-pret`) ne sont pas montrés tels quels à la lectrice (« les vérifications de la première leçon et la mise à jour 22H2 »), et les termes techniques nouveaux dans la leçon (`BIOS/UEFI`, `microprogramme`, `démarrage sécurisé`, `partitions`) sont expliqués dès leur première apparition.

### Écarté
- **Analogie de la pièce repeinte** prévue dans `plan.yaml` : écartée pour respecter la contrainte de concision (plafond de 800 mots) sans sacrifier de phrases complètes ni de faits indispensables du cadrage ; le déroulé concret de Moussa et Mariam suffit à introduire le besoin.
- **Détail du menu complet « Démarrer → Paramètres → Mise à jour & Sécurité » répété trois fois** : donné en entier à la première mention dans l'étape 3, puis abrégé en « Windows Update → Rechercher des mises à jour » et « Activation → Dépanner » dans les encadrés `<Erreur>` pour garder des phrases courtes et lisibles.

### Doutes
- **Longueur exacte** : la leçon couvre beaucoup d'étapes denses (installation, réseau, activation, pilotes, restauration, deux encadrés `<Erreur>`, exemple et mini-exercice) ; je ne peux pas mesurer le nombre exact de mots ni la longueur de chaque phrase, et le pilote vérifiera si le texte reste sous le plafond de 800 mots et 20 mots par phrase. Si le sujet reste trop dense après contrôle, il faudra envisager de séparer l'installation propre et la remise en état après installation.
- **Libellés exacts sous Windows 10** : `ms-reinstaller-support` décrit Windows 11 (`f10`), d'où le `TODO(vérifier): libellés exacts sous Windows 10` maintenu dans la leçon.
- **Taille des mises à jour Windows Update après réinstallation** : non sourcée dans les pages lues, d'où le `TODO(vérifier)` maintenu dans la leçon.
- **Reconnexion d'un disque d'Historique des fichiers après une installation propre** : non détaillée par `ms-historique-fichiers`, d'où le `TODO(vérifier): reconnexion du disque` maintenu dans la leçon.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Branche le chargeur pour éviter une coupure. » | règle de la formation |
| « Branche la clé USB, puis redémarre le PC. » | f49 (`ms-telecharger-w10`) |
| « Appuie dès l'allumage sur une touche comme F2, F12, Suppr ou Échap (en général). » | f1 (`ms-telecharger-w10`) |
| « Ouvre le menu de démarrage (ou le BIOS/UEFI, logiciel interne) et choisis ta clé » | f1 (`ms-telecharger-w10`) ; « son nom varie selon le fabricant » : déduction |
| « Si l'ancien Windows repart, clique sur le bouton d'alimentation… » | f3 (`ms-telecharger-w10`) |
| « Si la clé manque, vois le fabricant pour désactiver temporairement le démarrage sécurisé… » | f2 (`ms-telecharger-w10`) |
| « Il n'autorise qu'un microprogramme (logiciel interne) approuvé par le fabricant. » | f4 (`ms-demarrage-securise`) |
| « Modifie le BIOS prudemment : un mauvais réglage peut bloquer le démarrage. » | f5 (`ms-demarrage-securise`) |
| « Remets-le ensuite sur Activé (en général onglet Sécurité, Démarrage ou Authentification). » | f6 (`ms-demarrage-securise`) |
| « Si le PC ne démarre plus, désactive-le à nouveau. » | f7 (`ms-demarrage-securise`) |
| « L'installation propre efface données, réglages et applications. » | f11 (`ms-reinstaller-support`) |
| « Sur « Installer Windows », choisis langue, heure et clavier, puis Suivant. » | f9 (`ms-telecharger-w10`) |
| « « Clé de produit » peut ne pas s'afficher si une clé est dans le microprogramme. » | f13 (`ms-reinstaller-support`) |
| « Sinon, saisis ta clé ou clique sur Je n’ai pas de clé de produit (licence numérique). » | f50, f26 (`ms-activer-windows`) |
| « Dans « Sélectionner une image », choisis ton édition, puis Suivant et Accepter (contrat de licence). » | f12, f14 (`ms-reinstaller-support`) |
| « La page Microsoft décrit Windows 11 ; les écrans Windows 10 peuvent différer… » | f10 (`ms-reinstaller-support`) + `TODO(vérifier): libellés exacts sous Windows 10` |
| « Un disque se divise en partitions (par exemple sur le Disque 0 : C: et deux petites partitions système). » | f15 (`ms-gestion-disques`) |
| « Supprime une par une les partitions du Disque 0 (hors espace non alloué) avec Supprimer la partition. » | f16 (`ms-reinstaller-support`) |
| « Ne modifie et ne supprime jamais les partitions d'un autre disque comme Disque 1. » | f17, f18 (`ms-reinstaller-support`) |
| « Choisis Espace non alloué du disque 0, Suivant, puis Installer. » | f19, f20 (`ms-reinstaller-support`) |
| « Cela dure en général 30 minutes à 2 heures… » | f22 (`ms-options-recuperation`) |
| « …n'éteins jamais le PC pendant les redémarrages. » | f21 (`ms-telecharger-w10`) |
| « Suis l'Assistant Configuration Windows et connecte ton compte Microsoft si ta licence y est liée. » | f23 (`ms-reinstaller-support`), f26 (`ms-activer-windows`) |
| « Ouvre Démarrer → Paramètres → Système → À propos de. » | f24 (`ms-faq-32-64`) |
| « Sous « Spécifications de l’appareil », Type du système indique 64 bits… » | f25 (`ms-faq-32-64`) ; chaîne « Système d’exploitation 64 bits, processeur x64 » déjà établie dans `pc-pret` (hors renvoi) |
| « Un support générique peut manquer des pilotes. » | f30 (`ms-options-recuperation`) |
| « Sans Wi-Fi (ou carte absente du Gestionnaire de périphériques), essaie un câble Ethernet si possible, ou ton pilote sauvegardé. » | f33, f32 (`ms-depannage-wifi`) ; pilote sauvegardé préparé dans `passer-64-bits` |
| « Sinon, télécharge-le sur un autre PC (marque, modèle) via clé USB. » | f31 (`ms-depannage-wifi`) |
| « Activation et Windows Update (taille : TODO(vérifier)) pèsent lourd. Utilise une connexion qui n'utilise pas ton forfait… » | règle de la formation (règle 13) + `TODO(vérifier)` sur la taille |
| « Avec une licence numérique et ton compte connecté, Windows 10 s'active en ligne. » | f26 (`ms-activer-windows`) |
| « Vérifie dans Paramètres → Mise à jour & sécurité → Activation, ou entre ta clé via Modifier la clé de produit. » | f27, f28 (`ms-activer-windows`) |
| « Lance Windows Update → Rechercher des mises à jour, puis vérifie les pilotes du fabricant (en 64 bits). » | f29 (`ms-telecharger-w10`) ; mention « en 64 bits » : déduction (hors renvoi) |
| « Rebranche ta sauvegarde (disque externe, clé USB ou carte SD). » | f46 (`ms-transferer-externe`) |
| « Copie tes fichiers vers Documents, Musique, Images, Vidéos ou ailleurs, puis vérifie la copie. » | f47, f48 (`ms-transferer-externe`) |
| « Avec l'Historique des fichiers (TODO(vérifier): reconnexion du disque), fais un clic droit puis choisis Restaurer les versions précédentes. » | f51 (`ms-historique-fichiers`) + `TODO(vérifier)` sur la reconnexion du disque |
| « Restaurer remplace définitivement le fichier présent ; développe Restaurer puis choisis Restaurer sur... pour l'éviter. » | f45, f44 (`ms-historique-fichiers`) |
| « Réinstalle tes logiciels depuis leur site officiel. » | règle de la formation (point de contrôle sécurité de la fiche) |
| « Garde 40 Go libres sur C:, refais les vérifications de la première leçon et la mise à jour 22H2. » | règle de la formation (`AGENTS.md` § 4, `pc-pret`, `pc-pas-pret`) |
| « Symptôme : Windows refuse l'activation avec 0xC004F212. » | f35 (`ms-erreurs-activation`) |
| « Cause : l'édition (Famille ou Professionnel) diffère de ta licence. » | f34 (`ms-activer-windows`), f36 (`ms-erreurs-activation`) |
| « Correction : ouvre Activation → Dépanner pour repérer ta licence et réinstaller la bonne édition. » | f37 (`ms-erreurs-activation`) |
| « Symptôme : 0x803F7001, 0xC004FC03 ou 0x8007267C. » | f40, f42, f43 (`ms-erreurs-activation`) |
| « Cause : aucune licence valide trouvée (0x803F7001), ou souci d'Internet, de pare-feu ou de serveur. » | f40, f42, f43 (`ms-erreurs-activation`) |
| « Correction : connecte ton compte Microsoft, sans rien payer, ou entre ta clé de 25 caractères (Modifier la clé de produit). Sinon, vérifie Internet et ton pare-feu. » | f26 (`ms-activer-windows`), règle de la formation (coût zéro), f41, f42, f43 (`ms-erreurs-activation`) |


## Correction 1 — 2026-11-26

### Défauts traités et choix retenus
- **`longueur-notion` (bloquant : 819 mots pour un plafond de 800 mots)** :
  - *Cause* : la leçon couvre l'ensemble des étapes post-préparation (démarrage clé USB, écrans d'installation, 64 bits, réseau, activation, pilotes, restauration, deux encadrés `<Erreur>`, exemple et mini-exercice), avec quelques répétitions entre l'explication, l'exemple et le mini-exercice ainsi que des tournures allongeables.
  - *Changement* : resserrement de formulations redondantes dans l'introduction, les quatre étapes, les encadrés `<Erreur>`, l'`<Exemple>` et le `<MiniExercice>`, tout en conservant des phrases complètes de niveau B1, tous les faits du cadrage (y compris la mention explicite de l'installation personnalisée sous Windows 10 avec le `TODO(vérifier)`) et toutes les nuances des sources. Correction au passage de la tournure « manquer des pilotes » en « manquer de pilotes » et suppression du point d'interrogation elliptique « Déjà installé (`0xC004F212`) ? » dans la solution du mini-exercice. Le pilote mesurera la nouvelle longueur.
- **`phrases-longues` (alerte : 2 phrases de plus de 20 mots)** :
  - *Cause 1* : la phrase sur le menu de démarrage combinait la définition du BIOS/UEFI et la remarque entre parenthèses sur le nom variable de la clé USB.
  - *Changement 1* : séparation en deux phrases courtes (« Ouvre le menu de démarrage (BIOS/UEFI, logiciel interne) et choisis-la[^ms-telecharger-w10]. Son nom varie selon le fabricant. »), ce qui sépare aussi proprement le fait sourcé (`f1`) de la déduction.
  - *Cause 2* : dans le paragraphe sur l'Historique des fichiers, l'incise `TODO(vérifier)` allongeait la première phrase et l'enchaînement avec une phrase suivante commençant par du gras (`**Restaurer**`) fusionnait le découpage en une seule phrase longue.
  - *Changement 2* : réécriture en trois phrases courtes et claires : une première phrase dédiée au doute sur la reconnexion du disque (`TODO(vérifier)`), une deuxième pour le clic droit et « Restaurer les versions précédentes », et une troisième commençant par « L'option **Restaurer**… ».
  - *Prévention* : raccourcissement ou découpage des autres phrases proches de la limite (arrêt complet, écrans Windows 10, vérification finale 40 Go / 22H2, correction de l'erreur `0x803F7001`).
- **`todo-verifier` (alerte : 3 `TODO(vérifier)`) — conservés volontairement** :
  - *Raison* : chacun correspond à un point non prouvé par les pages officielles lues et exigé par les règles 5, 8 et 13 ainsi que le cadrage : (1) `libellés exacts sous Windows 10` car `ms-reinstaller-support` décrit les écrans de Windows 11 (`f10`) ; (2) `taille` des mises à jour post-installation (Windows Update), non chiffrée dans les pages lues (règle 13) ; (3) `reconnexion` d'un disque d'Historique des fichiers après réinstallation propre, non détaillée par `ms-historique-fichiers`. Les retirer sans source masquerait un doute.
- **`doute` (alertes de trace sur le message de fin)** — non modifié dans le fond :
  - *Raison* : ces alertes signalent les incertitudes explicitement déclarées en `TODO(vérifier)` dans la leçon et dans le journal, conformément à la règle 5 et à la consigne de fin de tâche.

### Décisions
- Ajout explicite de la mention de l'« installation personnalisée » dans la phrase sur les différences possibles sous Windows 10 (avec `TODO(vérifier): libellés exacts sous Windows 10`), pour coller exactement au point 2 du cadrage sans inventer de libellé non sourcé.
- Vérification de non-régression par rapport à `../passer-64-bits/audits/relecture-1-relecteurs.md` et `relecture-2-relecteurs.md` : aucune formulation télégraphique réintroduite, chaque `TODO(vérifier)` reste explicite, la distinction Disque 0 / Disque 1 et la connexion hors forfait restent complètes.

### Écarté
- Couper la notion en deux dès maintenant : le dépassement initial était modéré (819 mots), et le resserrement des redondances permet de garder toute la procédure en une seule leçon cohérente sans sacrifier de fait ni de clarté. Si le contrôle montrait encore un dépassement ou si une relecture trouvait la leçon trop dense, la coupe entre « installation propre » et « remise en état après installation » serait à soumettre au mainteneur.

### Doutes
- **Mesure exacte après correction** : je ne peux pas mesurer le nombre de mots ni la longueur exacte de chaque phrase ; le pilote vérifiera la conformité au plafond de 800 mots et de 20 mots par phrase.
- **Trois `TODO(vérifier)` maintenus** : libellés exacts des écrans d'installation (dont l'installation personnalisée) sous Windows 10, taille des mises à jour post-installation Windows Update, et étapes de reconnexion d'un disque d'Historique des fichiers après une installation propre.

### Table des affirmations (mise à jour)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Branche le chargeur contre les coupures. » | règle de la formation |
| « Branche la clé USB, puis redémarre. » | f49 (`ms-telecharger-w10`) |
| « Appuie dès l'allumage sur une touche comme F2, F12, Suppr ou Échap (en général). » | f1 (`ms-telecharger-w10`) |
| « Ouvre le menu de démarrage (BIOS/UEFI, logiciel interne) et choisis-la. » | f1 (`ms-telecharger-w10`) |
| « Son nom varie selon le fabricant. » | déduction (hors renvoi) |
| « Si l'ancien Windows repart, clique sur le bouton d'alimentation… » | f3 (`ms-telecharger-w10`) |
| « Si la clé manque, vois le fabricant pour désactiver temporairement le démarrage sécurisé… » | f2 (`ms-telecharger-w10`) |
| « Il n'autorise qu'un microprogramme (logiciel interne) approuvé par le fabricant. » | f4 (`ms-demarrage-securise`) |
| « Modifie le BIOS prudemment : une erreur peut bloquer le démarrage. » | f5 (`ms-demarrage-securise`) |
| « Remets-le ensuite sur Activé (onglet Sécurité, Démarrage ou Authentification, en général). » | f6 (`ms-demarrage-securise`) |
| « Si le PC ne démarre plus, désactive-le. » | f7 (`ms-demarrage-securise`) |
| « L'installation propre efface données, réglages et applications. » | f11 (`ms-reinstaller-support`) |
| « Sur « Installer Windows », choisis langue, heure et clavier, puis Suivant. » | f9 (`ms-telecharger-w10`) |
| « « Clé de produit » peut ne pas s'afficher si une clé est dans le microprogramme. » | f13 (`ms-reinstaller-support`) |
| « Sinon, entre ta clé ou choisis Je n’ai pas de clé de produit (licence numérique). » | f50, f26 (`ms-activer-windows`) |
| « Dans « Sélectionner une image », choisis ton édition, Suivant, puis Accepter (licence). » | f12, f14 (`ms-reinstaller-support`) |
| « La source décrit Windows 11. » | f10 (`ms-reinstaller-support`) |
| « Les écrans Windows 10 (dont l'installation personnalisée) peuvent différer… » | `TODO(vérifier): libellés exacts sous Windows 10` (hors renvoi) |
| « Un disque se divise en partitions, comme C: et deux partitions système sur le Disque 0. » | f15 (`ms-gestion-disques`) |
| « Supprime une par une les partitions du Disque 0 (hors espace non alloué) avec Supprimer la partition. » | f16 (`ms-reinstaller-support`) |
| « Ne modifie ni ne supprime celles d'un autre disque (Disque 1). » | f17, f18 (`ms-reinstaller-support`) |
| « Choisis Espace non alloué du disque 0, Suivant, puis Installer. » | f19, f20 (`ms-reinstaller-support`) |
| « Cela dure 30 minutes à 2 heures en général… » | f22 (`ms-options-recuperation`) |
| « …n'éteins pas le PC pendant les redémarrages. » | f21 (`ms-telecharger-w10`) |
| « Suis l'Assistant Configuration Windows et connecte ton compte Microsoft si ta licence y est liée. » | f23 (`ms-reinstaller-support`), f26 (`ms-activer-windows`) |
| « Ouvre Démarrer → Paramètres → Système → À propos de. » | f24 (`ms-faq-32-64`) |
| « Sous « Spécifications de l’appareil », vérifie Type du système… » | f25 (`ms-faq-32-64`) ; chaîne « Système d’exploitation 64 bits, processeur x64 » reprise de `pc-pret` (hors renvoi) |
| « Un support générique peut manquer de pilotes. » | f30 (`ms-options-recuperation`) |
| « Sans Wi-Fi (carte absente du Gestionnaire de périphériques), installe ton pilote sauvegardé. » | f33 (`ms-depannage-wifi`) + pilote sauvegardé dans `passer-64-bits` |
| « Sinon, essaie un câble Ethernet si possible, ou télécharge-le sur un autre PC (clé USB). » | f32, f31 (`ms-depannage-wifi`) |
| « Activation et Windows Update pèsent lourd (taille : TODO(vérifier)). Utilise une connexion qui n'utilise pas ton forfait… » | règle de la formation (règle 13) + `TODO(vérifier)` sur la taille |
| « Avec ta licence numérique et ton compte connecté, Windows 10 s'active en ligne. » | f26 (`ms-activer-windows`) |
| « Vérifie dans Paramètres → Mise à jour & sécurité → Activation, ou utilise Modifier la clé de produit. » | f27, f28 (`ms-activer-windows`) |
| « Lance Windows Update → Rechercher des mises à jour, puis vérifie les pilotes du fabricant (64 bits). » | f29 (`ms-telecharger-w10`) ; mention `(64 bits)` : déduction (hors renvoi) |
| « Rebranche ta sauvegarde (disque externe, clé USB ou carte SD). » | f46 (`ms-transferer-externe`) |
| « Copie tes fichiers vers Documents, Musique, Images, Vidéos ou ailleurs, puis vérifie-les. » | f47, f48 (`ms-transferer-externe`) |
| « La reconnexion de l'Historique des fichiers reste à vérifier (TODO(vérifier)). » | `TODO(vérifier)` (hors renvoi) |
| « Clique droit sur le dossier puis choisis Restaurer les versions précédentes. » | f51 (`ms-historique-fichiers`) |
| « L'option Restaurer remplace définitivement le fichier ; développe-la et choisis Restaurer sur... pour l'éviter. » | f45, f44 (`ms-historique-fichiers`) |
| « Réinstalle tes logiciels depuis leur site officiel. » | règle de la formation (point de contrôle sécurité de la fiche) |
| « Garde 40 Go libres sur C:. Refais les vérifications de la première leçon et la mise à jour 22H2. » | règle de la formation (`AGENTS.md` § 4, `pc-pret`, `pc-pas-pret`) |
| « Symptôme : Windows refuse l'activation (0xC004F212). » | f35 (`ms-erreurs-activation`) |
| « Cause : l'édition (Famille ou Professionnel) diffère de ta licence. » | f34 (`ms-activer-windows`), f36 (`ms-erreurs-activation`) |
| « Correction : ouvre Activation → Dépanner pour repérer ta licence et réinstaller la bonne édition. » | f37 (`ms-erreurs-activation`) |
| « Symptôme : 0x803F7001, 0xC004FC03 ou 0x8007267C. » | f40, f42, f43 (`ms-erreurs-activation`) |
| « Cause : aucune licence valide (0x803F7001), ou souci d'Internet, de pare-feu ou de serveur. » | f40, f42, f43 (`ms-erreurs-activation`) |
| « Correction : connecte ton compte Microsoft sans payer. Sinon, utilise Modifier la clé de produit (25 caractères) ou vérifie Internet et pare-feu. » | f26 (`ms-activer-windows`), règle de la formation (coût zéro), f41, f42, f43 (`ms-erreurs-activation`) |
