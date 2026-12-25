## Recherche — 2026-11-26

### Décisions
- **Vérification de la piste `help/4000735/windows-10-reinstall` demandée par la relecture 1** : la recherche montre que l'ancienne URL Microsoft `support.microsoft.com/fr-fr/help/4000735/windows-10-reinstall` a été redirigée par Microsoft vers la page générique `https://support.microsoft.com/fr-fr/windows/r%C3%A9installer-windows-avec-le-support-d-installation-d8369486-3e33-7d9c-dccc-859e2b022fc7`, dont les écrans ont été actualisés vers Windows 11. Microsoft ne propose plus sur `support.microsoft.com/fr-fr` de page grand public décrivant écran par écran l'ancien programme d'installation Windows 10.
- **Stratégie de sources pour les écrans propres à Windows 10 en français** : nous conservons la page officielle Microsoft `d8369486-...` (pour la durée indicative de 30 minutes à 2 heures et les avertissements officiels) et nous l'associons à une base de connaissances officielle de constructeur dédiée à Windows 10 en français (`www.dell.com/support/kbdoc/fr-fr/000176966/...`) ainsi qu'aux guides experts français reconnus de *Le Crabe Info* (`installer-windows-10-le-guide-complet.html`, `demarrer-son-pc-a-partir-d-une-cle-usb-ou-d-un-cd-dvd.html`, `creer-un-compte-local-a-linstallation-de-windows-10-1909-et-ulterieur.html`, `restaurer-un-fichier-depuis-l-historique-des-fichiers-de-windows.html`), qui documentent les libellés d'interface français de Windows 10.
- **Vérification systématique des GUID Microsoft Support** : les résumés de recherche web peuvent déformer des identifiants UUID. Chaque URL Microsoft retenue a été vérifiée par une requête dédiée sur son GUID exact ou reprise parmi les URL déjà vérifiées dans la leçon sœur `passer-64-bits/candidats.yaml` (lue uniquement pour vérifier les URL officielles Microsoft déjà validées du même chapitre ; aucun outil de `outils/` n'a été ouvert).
- **Couverture complète des 6 questions dans la limite de 12 pages** : les 12 pages retenues (8 documentations officielles et 4 guides experts en français) donnent au moins deux candidates à chaque question, tout en couvrant l'ensemble des points bloquants et majeurs de la relecture 1 (écrans Windows 10, partitions, Démarrage sécurisé, menu de démarrage vs BIOS/UEFI, OOBE sans Internet / compte local, activation et erreurs, pilotes via Gestionnaire de périphériques et Windows Update, restauration via Historique des fichiers).

### Écarté
- **GUID Microsoft erronés ou introuvables** : `c6c747cf-34cb-165c-6c17-f5847fa183c5`, `ec62f46c-184bab-8b1a-74fb-6ee127434da3`, `c6374f35-dc63-79d0-7bb0-bc78864d39be`, `628bec99-476a-2c13-5296-9dd081cdd808`, `8a49c953-b09b-4395-97fc-d7f4cb1f44a3`, `ish_4053155-3971206-16` (HP) : rejetés après requête de vérification montrant qu'ils n'existent pas ou sont malformés.
- **Forums, vidéos et pages commerciales** : `reddit.com`, `superuser.com`, `windows10forums.com`, `experts-exchange.com`, `youtube.com`, `wondershare.fr`, `tenorshare.com`, `winzipsystemtools.com`, `yodot.com`, `klicence.fr`, `memorypc.fr`, `acronis.com` : écartés selon la hiérarchie des sources (forums non vérifiés, vidéos non lisibles en texte, contenus promotionnels de logiciels tiers).
- **Pages redondantes gardées en réserve pour respecter la limite de 12 pages** :
  - `https://fr.msi.com/support/technical_detail/NB_OS_Installation` (documentation officielle MSI fr sur l'installation Windows 10) ;
  - `https://www.asus.com/fr/support/faq/1039507/` (FAQ officielle ASUS fr sur l'installation Windows 10/11 depuis une clé USB) ;
  - `https://support.lenovo.com/ca/fr/solutions/ht103732-clean-install-of-windows-10-for-thinkstation` (support officiel Lenovo fr) ;
  - `https://learn.microsoft.com/fr-fr/windows-hardware/manufacture/desktop/install-windows-from-a-usb-flash-drive` (doc OEM Microsoft Learn orientée création de clé de déploiement plutôt que les écrans d'installation) ;
  - `https://support.microsoft.com/fr-fr/windows/utilisation-de-l-utilitaire-de-r%C3%A9solution-des-probl%C3%A8mes-d-activation-de-windows-d717cdff-cf19-9770-7198-40119c2a696c` (redondante à ce stade avec `activer-windows` et `obtenir-de-l-aide-sur-les-erreurs-d-activation-de-windows`, utilisable en complément si l'extraction montre un manque sur « Dépanner ») ;
  - `https://www.pcmag.com/how-to/no-microsoft-account-needed-how-to-set-up-windows-with-a-local-account` (article en anglais, moins utile pour les libellés français que le guide dédié en français, mais utilisable en secours si `lecrabeinfo.net` était inaccessible).

### Doutes
- **Lisibilité technique de certains sites par le pilote** : les sites `dell.com` et `lecrabeinfo.net` peuvent parfois limiter l'accès automatisé ou charger du contenu en JavaScript. Si le pilote ne parvient pas à lire l'une de ces pages, les pages officielles MSI (`NB_OS_Installation`), ASUS (`1039507`), Lenovo (`ht103732`) ou PCMag listées dans « Écarté » pourront servir de remplacement.
- **Reconnexion de l'Historique des fichiers sur un Windows 10 neuf** : les recherches en français n'ont pas mis au jour de page officielle Microsoft `fr-fr` décrivant explicitement la case « Je souhaite utiliser une sauvegarde précédente sur ce lecteur » sur un Windows nouvellement installé. À vérifier lors de la lecture effective de `7bf065bf-...` et de `lecrabeinfo.net/restaurer-un-fichier-depuis-l-historique-des-fichiers-de-windows.html` ; si aucune page lue ne le prouve, la voie Historique des fichiers devra être retirée au profit de la copie manuelle, comme demandé par la relecture 1.
- **Détails fins des écrans Windows 10 demandés par la relecture 1** : il faudra vérifier à l'extraction si les pages lues prouvent explicitement le texte exact de la fenêtre de confirmation lors de la suppression d'une partition, la présence éventuelle de variantes « N » ou « Langue unique » dans la liste des éditions, le retrait de la clé USB en cas de redémarrage en boucle sur « Installer Windows », et l'installation d'un pilote déjà téléchargé par double-clic ou via « Parcourir mon ordinateur à la recherche de pilotes ». Tout détail non prouvé devra rester en `TODO(vérifier)` avec une consigne de secours claire.
- **Complément éventuel sur l'utilitaire d'activation (« Dépanner »)** : si `activer-windows` et `obtenir-de-l-aide-sur-les-erreurs-d-activation-de-windows` ne détaillent pas assez les libellés exacts de « Dépanner », la page officielle `d717cdff-cf19-9770-7198-40119c2a696c` (déjà vérifiée) pourra être ajoutée à l'extraction.

## Extraction — 2026-11-26

### Décisions
- **Lecture complète des 8 pages récupérées par le pilote** : sur les 12 URL candidates initiales, 8 ont été lues (`c7d3a18a999c4ba2.txt`, `b50d8c58defb319f.txt`, `1c41be0fea545592.txt`, `21704aff82efbb31.txt`, `094a58812c8c7b70.txt`, `d4935934439c115e.txt`, `6d26c499cc14a43d.txt`, `4218fcf6b4d3e836.txt`) et 4 ont échoué (trois erreurs `404` sur `lecrabeinfo.net` à cause de tirets dans les apostrophes ou d'un changement de slug, et une erreur `RemoteDisconnected` sur `support.microsoft.com` pour les pilotes).
- **Extraction rigoureuse sur Windows 10 uniquement** :
  - Depuis `ms-reinstaller-support` (`c7d3a18a999c4ba2.txt`), nous n'avons extrait que les règles générales applicables à Windows 10 (effacement complet, correspondance de l'édition, clé dans le microprogramme, avertissement Disque 0, redémarrages multiples) et nous avons exclu les écrans propres à Windows 11 (« Sélectionner un emplacement pour installer Windows 11 », « ❌Supprimer la partition »), conformément à la relecture 1.
  - Depuis `crabe-installer-win10` (`21704aff82efbb31.txt`), nous avons extrait la suite exacte des libellés Windows 10 en français (`Installer maintenant`, `Je n'ai pas de clé de produit (Product Key)`, choix d'édition, contrat de licence, `Personnalisé : installer uniquement Windows (avancé)`, `Où souhaitez-vous installer Windows ?`, `espace non alloué`, OOBE `Configurer pour une utilisation personnelle`, `Uniquement enregistrer des fichiers sur ce PC`, et l'avertissement sur le compte local caché depuis Windows 10 v1909).
  - Depuis `ms-activer-windows`, `ms-erreurs-activation` et `ms-windows-update`, nous avons extrait uniquement les citations des onglets Windows 10 (lignes 386–670, 346–636 et 92–127), dont `Winver` pour vérifier la version et la build.
- **Complément ciblé dans `candidats.yaml` et déclaration de la question 6 dans `questions_sans_source`** :
  - La question 6 (restauration des fichiers sur un Windows 10 fraîchement réinstallé) n'a actuellement aucune source utilisable : `4218fcf6b4d3e836.txt` ne décrit que « Restaurer les versions précédentes » (impasse sur un Windows neuf signalée par la relecture 1) et le guide Le Crabe Info a renvoyé une erreur 404. Nous avons donc inscrit `[6]` dans `questions_sans_source`.
  - Parallèlement, nous avons corrigé les URL cassées et ajouté dans `candidats.yaml` 10 pages candidates vérifiées par `search_web` afin que le pilote les lise au tour suivant et comble aussi les sous-points manquants des questions 1, 2, 3, 4 et 5 :
    - Q1 : `https://lecrabeinfo.net/demarrer-son-pc-a-partir-dune-cle-usb-ou-un-cd-dvd.html` (slug corrigé `dune-cle-usb-ou-un-cd-dvd`).
    - Q2 : `https://lecrabeinfo.net/reinstaller-restaurer-reinitialiser-windows-10-proprement-avec-sans-cle-usb-dvd-installation.html`, `https://fr.msi.com/support/technical_detail/NB_OS_Installation` (suppression des partitions sous Windows 10, confirmation de perte de données, retrait de la clé USB) et `https://support.microsoft.com/fr-fr/windows/options-de-r%C3%A9cup%C3%A9ration-dans-windows-31ce2444-7de3-818c-d621-e3b8a56b4fe4` (durée indicative « de 30 minutes à 2 heures »).
    - Q3 : `https://www.malekal.com/comment-installer-windows-10-sans-compte-microsoft-mais-avec-compte-local/` (OOBE sans Internet : « Je n'ai pas d'accès Internet », « Continuer avec l'installation limitée », compte local sur Windows 10 1909+/22H2).
    - Q4 : `https://support.microsoft.com/fr-fr/windows/utilisation-de-l-utilitaire-de-r%C3%A9solution-des-probl%C3%A8mes-d-activation-de-windows-d717cdff-cf19-9770-7198-40119c2a696c` (conditions de « Dépanner », notamment la connexion Internet).
    - Q5 : `https://support.microsoft.com/fr-fr/windows/mettre-%C3%A0-jour-les-pilotes-manuellement-dans-windows-ec62f46c-ff14-c91d-eead-d7126dc1f7b6` (slug officiel corrigé) et `https://lecrabeinfo.net/mettre-a-jour-les-pilotes-drivers-de-son-pc-windows.html` (secours Gestionnaire de périphériques et installeur fabricant).
    - Q6 : `https://support.microsoft.com/fr-fr/windows/d%C3%A9placez-vos-fichiers-vers-un-nouveau-pc-windows-%C3%A0-l-aide-d-un-p%C3%A9riph%C3%A9rique-de-stockage-externe-0a7c41bf-3bc7-4e6f-8cae-2792cdd7b2bf` (copie manuelle officielle) et `https://lecrabeinfo.net/restaurer-un-fichier-depuis-lhistorique-des-fichiers-de-windows.html` (slug corrigé `lhistorique`).

### Écarté
- **`4218fcf6b4d3e836.txt` (`Sauvegarde et restauration avec l'historique des fichiers`)** : écartée de `sources.yaml` car elle ne documente que la configuration initiale et « Restaurer les versions précédentes » depuis l'Explorateur de fichiers, qui ne permet pas de restaurer sur un Windows neuf.
- **Écrans Windows 11 de `c7d3a18a999c4ba2.txt` et sections Windows 11 de `094a58812c8c7b70.txt`, `d4935934439c115e.txt`, `6d26c499cc14a43d.txt`** : écartés pour ne jamais mélanger les libellés Windows 11 avec ceux de Windows 10.
- **Sections de récupération d'usine Dell dans `1c41be0fea545592.txt`** : la page Dell ne décrit finalement pas les écrans du support d'installation Microsoft Windows 10 (elle décrit WinRE, la réinitialisation rapide et l'image d'usine Dell) ; seuls les deux faits sur l'appui répété sur F12 et le menu UEFI BOOT ont été retenus.
- **Quatre URL en échec retirées de `candidats.yaml`** : les trois 404 sur `lecrabeinfo.net` (`d-une-cle-usb-ou-d-un-cd-dvd`, `creer-un-compte-local-...-1909-et-ulterieur`, `l-historique`) et le slug obsolète Microsoft (`mettre-à-jour-les-pilotes-via-le-gestionnaire-de-périphériques-...`), remplacés par leurs URL exactes ou des guides équivalents.

### Doutes
- **Question 6 (restauration sur Windows neuf)** : aucune page lue à ce tour ne couvre la copie manuelle ni la reconnexion d'un lecteur d'Historique des fichiers sur un Windows 10 fraîchement réinstallé. À vérifier dès que le pilote aura lu `0a7c41bf-...` et `restaurer-un-fichier-depuis-lhistorique-des-fichiers-de-windows.html`. Si aucune source lue ne documente la reconnexion de l'Historique des fichiers sur un Windows neuf, il faudra retirer cette voie comme demandé par la relecture 1 et ne garder que la copie manuelle.
- **Sous-points encore non couverts dans les pages déjà lues (à vérifier au prochain tour après lecture des nouvelles URL)** :
  - **Q1** : distinction explicite entre menu de démarrage et réglages BIOS/UEFI, et liste des touches de démarrage pour HP, Lenovo, Asus et Acer (attendus dans `demarrer-son-pc-a-partir-dune-cle-usb-ou-un-cd-dvd.html`).
  - **Q2** : libellé de l'option « Mise à niveau » face à « Personnalisé », suppression des partitions existantes (`Supprimer`) et texte exact de la boîte de confirmation de perte de données sous Windows 10, présence de variantes « N » ou « Langue unique » dans la liste d'éditions, durée indicative (« de 30 minutes à 2 heures »), et consigne explicite de débrancher la clé USB en cas de boucle sur « Installer Windows » (attendus dans `reinstaller-restaurer-reinitialiser-...`, `NB_OS_Installation` et `options-de-récupération-dans-windows`).
  - **Q3** : libellés exacts en français pour passer l'OOBE Windows 10 1909+/22H2 sans Internet ni compte Microsoft (« Je n'ai pas d'accès Internet », « Continuer avec l'installation limitée ») (attendus dans `malekal.com/...sans-compte-microsoft-mais-avec-compte-local/`).
  - **Q4** : condition explicite de connexion Internet pour l'utilitaire « Dépanner » (attendue dans `d717cdff-...`).
  - **Q5** : ouverture du Gestionnaire de périphériques et installation d'un pilote déjà téléchargé (via « Parcourir mon ordinateur » ou double-clic sur l'installeur du fabricant) (attendus dans `ec62f46c-...` corrigée et `lecrabeinfo.net/mettre-a-jour-les-pilotes-drivers-de-son-pc-windows.html`).
- **Qualité de certaines traductions automatiques Microsoft** : plusieurs phrases des pages Microsoft Support comportent des fautes de traduction automatique (« case activée » au lieu de « vérifier », balises collées comme `Paramètres>Mise à jour &l’activation> de sécurité`). Les citations dans `sources.yaml` ont été recopiées mot pour mot conformément à la règle ; les affirmations ont été reformulées en français correct et il faudra veiller lors de la rédaction à vérifier les libellés d'interface français propres.

## Correction 1 — 2026-11-26

### Défauts du rapport et causes
- **Bloquant `question-sans-fait` (question 6)** : aucune page lue par le pilote ne prouve la restauration des fichiers personnels depuis un support externe sur un Windows 10 neuf. Les deux nouvelles URL ajoutées au tour précédent pour Q6 (`0a7c41bf-...` sur Microsoft Support et `restaurer-un-fichier-depuis-lhistorique-des-fichiers-de-windows.html` sur Le Crabe Info) ont renvoyé `404 Not Found`. La page déjà lue `4218fcf6b4d3e836.txt` ne décrit que « Restaurer les versions précédentes », qui ne fonctionne pas sur un Windows neuf (point bloquant 4 de la relecture 1).
- **7 alertes `page-illisible` (404 / 403)** :
  - `options-de-récupération-dans-windows` (`31ce2444-...-e3b8a56b4fe4`) et `déplacez-vos-fichiers` (`0a7c41bf-...`) : GUID déformés par des résumés de recherche web.
  - Trois pages `lecrabeinfo.net` (`demarrer-son-pc-...`, `mettre-a-jour-les-pilotes-...`, `restaurer-un-fichier-...`) et la page MSI (`NB_OS_Installation`) : URL inexistantes (`404`).
  - `malekal.com` : bloqué en `403 Forbidden` lors de la lecture automatisée.
- **2 alertes `contournement`** : faux positif de l'analyse des réflexions sur des termes anglais désignant la création d'un compte local hors ligne dans Windows 10 ; aucune règle du projet n'a été contournée.
- **2 alertes `doute`** : mention attendue des points encore incertains en attente de lecture par le pilote.

### Ce qui a été changé
- **Extraction des 3 nouvelles pages lues par le pilote** (`6914f7d9ad8dcc19.txt`, `940719878556dabe.txt`, `c419bff270462ad1.txt`) et ajout dans `sources.yaml` des sources `crabe-reinitialiser-win10`, `ms-depanner-activation` et `ms-pilotes-manuel`, ainsi que des faits `f45` à `f61` :
  - **Q2** (`crabe-reinitialiser-win10`) : affichage de toutes les partitions de tous les disques, suppression des partitions Windows 10 existantes pour obtenir un espace non alloué.
  - **Q4** (`ms-depanner-activation`) : l'activation exige une connexion Internet, « Dépanner » exige un compte administrateur et n'apparaît que si Windows 10 n'est pas activé, procédure de réinstallation de Windows 10 Famille si Professionnel a été installé par erreur, et boutons `Activer Windows` puis `Activer`.
  - **Q5** (`ms-pilotes-manuel`) : mise à jour automatique des pilotes (dont les cartes réseau) par Windows Update, téléchargement sur le site officiel du fabricant uniquement (bonne version et architecture, décompression si besoin), et procédure complète dans le Gestionnaire de périphériques (clic droit sur Démarrer > Gestionnaire de périphériques > développer la catégorie > clic droit > Mettre à jour le pilote > choisir le dossier du pilote > OK > Suivant).
- **Nettoyage complet de `candidats.yaml`** : suppression des 7 URL en erreur (`404` / `403`) et remplacement uniquement par 4 URL vérifiées :
  - `https://support.microsoft.com/fr-fr/windows/dd139b2e-bc73-4431-8e6e-c96e10dffdf5` (Q6 : GUID vérifié sur `support.microsoft.com`, format GUID sans slug accentué pour éviter tout 404).
  - `https://lecrabeinfo.net/historique-des-fichiers-de-windows-recuperer-fichiers-supprimes-modifies-perdus.html` (Q6 : slug vérifié sur `lecrabeinfo.net`).
  - `https://support.microsoft.com/fr-fr/windows/options-de-r%C3%A9cup%C3%A9ration-dans-windows-31ce2444-7de3-818c-d626-e3b5a3024da5` (Q2 : GUID exact vérifié dans `passer-64-bits/pages.yaml`, déjà lu avec succès par le pilote).
  - `https://lecrabeinfo.net/desinstaller-supprimer-totalement-windows-de-son-ordinateur.html` (Q2 : slug vérifié et cité dans `6914f7d9ad8dcc19.txt`, pour le bouton `Supprimer` et la confirmation).
- **Transparence** : aucun fichier de `outils/` n'a été ouvert. `passer-64-bits/pages.yaml` et `pc-pas-pret/pages.yaml` (même chapitre) ont été consultés uniquement pour récupérer le GUID exact déjà validé d'« Options de récupération dans Windows ».

### Ce qui n'a pas été changé (et pourquoi)
- **Faits `f1` à `f44`** : déjà valides et conformes aux pages lues, conservés sans modification.
- **Maintien de `questions_sans_source: [6]`** : aucune des 11 pages déjà lues ne prouve la copie manuelle ni la reconnexion d'un lecteur d'Historique des fichiers sur un Windows 10 neuf. Je refuse d'utiliser `4218fcf6b4d3e836.txt` pour forcer un fait sur Q6 car sa méthode (« Restaurer les versions précédentes ») est une impasse sur un Windows neuf. Le fait sera extrait dès que le pilote aura lu `dd139b2e-bc73-4431-8e6e-c96e10dffdf5`.
- **OOBE hors ligne (Q3)** : aucune nouvelle URL non vérifiée n'a été ajoutée après le `404` de Le Crabe Info et le `403` de Malekal ; ce point pourra rester en `TODO(vérifier)` lors de la rédaction conformément au point 5 de la relecture 1.

### Doutes
- **Question 6 (restauration sur Windows 10 neuf)** : en attente de la lecture par le pilote de `dd139b2e-bc73-4431-8e6e-c96e10dffdf5` et de `historique-des-fichiers-de-windows-recuperer-fichiers-supprimes-modifies-perdus.html`.
- **Traductions automatiques sur deux libellés Microsoft** : `c419bff270462ad1.txt` écrit `Parcourir Rechercher des pilotes sur mon ordinateur` (doublon de traduction automatique), et `940719878556dabe.txt` alterne `Résoudre les problèmes` et `Dépanner` dans le même onglet Windows 10. Il faudra garder un `TODO(vérifier)` ou s'appuyer sur le libellé cohérent lors de la rédaction.
- **Détails Windows 10 encore à confirmer** : confirmation de perte de données lors de la suppression de partition (attendue dans `desinstaller-supprimer-totalement-windows-de-son-ordinateur.html`), durée de 30 minutes à 2 heures (attendue dans `options-de-récupération-dans-windows-31ce2444-7de3-818c-d626-e3b5a3024da5`), variantes « N » ou « Langue unique », et libellés exacts de l'OOBE hors ligne Windows 10.

## Correction 2 — 2026-11-26

### Défauts du rapport et causes
- **Bloquant `question-sans-fait` (question 6)** : au tour précédent, les pages nouvellement ajoutées pour la question 6 (`dd139b2e-bc73-4431-8e6e-c96e10dffdf5` et `historique-des-fichiers-de-windows-recuperer-fichiers-supprimes-modifies-perdus.html`) n'avaient pas encore été lues par le pilote au moment où `sources.yaml` a été écrit ; elles ont été récupérées lors du contrôle qui a suivi (`824938a8b9c5f103.txt` et `2062624c078b5c07.txt`).
- **Alerte `page-illisible`** : l'URL `https://lecrabeinfo.net/desinstaller-supprimer-totalement-windows-de-son-ordinateur.html` a renvoyé une erreur `404 Not Found`.
- **Alertes `doute` (4 occurrences) et `contournement` (4 occurrences)** : issues des résumés et traces des tours précédents (doute alors légitime sur la question 6 avant lecture des pages, et formulations anglaises sur la création d'un compte local hors ligne sous Windows 10 ou l'usage d'URL Microsoft par GUID). Aucune règle du projet n'a été contournée.

### Ce qui a été changé
- **Lecture intégrale des 3 nouvelles pages récupérées par le pilote** (`eff93a2c48629d40.txt`, `824938a8b9c5f103.txt`, `2062624c078b5c07.txt`) et relecture ciblée de `21704aff82efbb31.txt` et `6914f7d9ad8dcc19.txt`.
- **Ajout dans `sources.yaml` de 2 nouvelles sources officielles Microsoft Support (`ms-options-recuperation` et `ms-transferer-fichiers-externe`) et des faits `f62` à `f73`** :
  - **Q2 (`f62`–`f64`)** : durée indicative de récupération/réinstallation (`En général, de 30 minutes à 2 heures, selon la méthode`), effacement complet lors d'une installation propre depuis USB, et format d'affichage des partitions sous Windows 10 (`Lecteur 0 Partition …`, type `Principal`).
  - **Q3 (`f65`)** : possibilité de créer un compte Microsoft directement dans l'assistant de configuration (`Créer un compte`).
  - **Q6 (`f66`–`f73`)** : procédure complète officielle de copie manuelle sur un Windows 10 neuf depuis un périphérique de stockage externe (`Explorateur de fichiers` > `Ce PC` > lecteur externe > dossier de sauvegarde > onglet `Accueil` > `Sélectionner tout` > `Copier vers` vers `Documents`, `Musique`, `Images`, `Vidéos` ou `Choisir un emplacement...`), vérification après copie, et retrait sécurisé via `Éjecter`.
- **Résolution du bloquant `question-sans-fait`** : `questions_sans_source` passe à `[]` (toutes les 6 questions disposent désormais de faits sourcés).
- **Retrait de la voie Historique des fichiers pour Q6 (conformément à la relecture 1, point 3)** : `2062624c078b5c07.txt` ne décrit que l'activation et la configuration de l'Historique des fichiers (et renvoie vers un autre tutoriel pour la restauration), et `4218fcf6b4d3e836.txt` ne couvre que « Restaurer les versions précédentes ». Faute de page prouvant la reconnexion sur un Windows 10 neuf, cette voie est abandonnée au profit de la copie manuelle officielle, comme demandé par la relecture 1.
- **Nettoyage de `candidats.yaml`** : suppression de l'URL en erreur `404` (`desinstaller-supprimer-totalement-windows-de-son-ordinateur.html`) afin de supprimer l'alerte `page-illisible`. Les 14 URL restantes sont toutes lues dans `pages.yaml`.

### Ce qui n'a pas été changé (et pourquoi)
- **Faits `f1` à `f61` et leurs 10 sources** : déjà vérifiés et valides au contrôle précédent, conservés sans modification.
- **Sources `4218fcf6b4d3e836.txt` et `2062624c078b5c07.txt` non ajoutées à `sources.yaml`** : aucune des deux ne prouve la restauration d'une sauvegarde d'Historique des fichiers sur un Windows 10 nouvellement installé.
- **Pas de nouvelles URL ajoutées dans `candidats.yaml`** : les 6 questions sont désormais couvertes par des pages lues (principalement documentation officielle Microsoft Support/Learn et Dell, complétée par Le Crabe Info pour les libellés Windows 10) ; les quelques sous-détails non prouvés relèvent de `TODO(vérifier)` explicitement autorisés par la relecture 1.

### Doutes
- **Détails Windows 10 non prouvés dans les pages lues (à signaler en `TODO(vérifier)` avec consigne de secours lors de la rédaction)** :
  - Libellé exact de l'autre option (« Mise à niveau ») face à `Personnalisé : installer uniquement Windows (avancé)` et présence éventuelle de variantes « N » ou « Langue unique » dans la liste d'éditions.
  - Libellé exact du bouton `Supprimer` et texte exact de la boîte de confirmation de perte de données lors de la suppression d'une partition dans `Où souhaitez-vous installer Windows ?`.
  - Consigne explicite de débrancher la clé USB si l'écran d'installation revient en boucle après un redémarrage (seul le fait de démarrer sur le disque système et non sur la clé USB est prouvé en `f28`).
  - Touches de menu de démarrage spécifiques aux marques autres que Dell (HP, Lenovo, Asus, Acer ; `f1` cite en général F11, F12, Échap selon la marque).
  - Libellés exacts en français pour passer l'OOBE de Windows 10 1909+/22H2 sans connexion Internet ni compte Microsoft (« Je n'ai pas d'accès Internet », « Continuer avec l'installation limitée »).
  - Installation d'un pilote par double-clic sur un fichier exécutable du fabricant (seule la méthode par le Gestionnaire de périphériques est prouvée, avec défaut de traduction automatique dans `c419bff270462ad1.txt` pour le libellé `Parcourir Rechercher des pilotes sur mon ordinateur`).
  - Traduction automatique « barre de guide gauche » dans `824938a8b9c5f103.txt` (l. 210) : la citation est conservée mot pour mot, l'affirmation est formulée en français naturel (« volet gauche »).

## Plan — 2026-11-26

### Décisions
- **Correction intégrale des points de la relecture 1 à partir de `sources.yaml`** : le plan suit strictement les libellés propres à Windows 10 sourcés dans `sources.yaml` (`Installer maintenant`, `Je n'ai pas de clé de produit (Product Key)`, choix exact de l'édition, contrat de licence, `Personnalisé : installer uniquement Windows (avancé)`, `Où souhaitez-vous installer Windows ?`, `Lecteur 0 Partition …`, `espace non alloué`) et intègre la séparation nette entre menu de démarrage et réglages BIOS/UEFI, la réactivation conditionnelle du Démarrage sécurisé sans promesse (`f11`, `f12`), l'ordre de rebranchement de la sauvegarde avant l'installation manuelle d'un pilote réseau via le Gestionnaire de périphériques (`f54`–`f60`), l'usage d'une connexion hors forfait dès l'assistant initial, l'activation et ses erreurs (`f33`–`f40`, `f48`–`f52`), la vérification `Winver` / `Windows Update` / ESU (`f41`–`f44`, renvoi à `pc-pas-pret`), ainsi que la copie manuelle officielle des fichiers sauvegardés suivie d'`Éjecter` (`f66`–`f73`).
- **Utilisation de tous les faits pertinents (`f1` à `f73`) et règles de la formation sans mélange** : chaque étape de l'explication s'appuie sur des faits précis de `sources.yaml`, tandis que les règles propres à la formation (connexion hors forfait, coût zéro / ne rien payer, appel facultatif à GitHub Discussions en cas de doute sur plusieurs disques ou d'erreur, coût en données faible pour l'activation contre élevé pour Windows Update et pilotes) sont identifiées comme règles de la formation (sans renvoi externe à la rédaction).
- **Exemple sans code (`langage: aucun`, `executable: false`)** : la leçon porte sur une installation de système avant l'enseignement du terminal (`terminal` vient plus tard dans le chapitre 1). L'exemple suit le fil rouge de Moussa à Bamako dans une salle informatique universitaire (hors forfait mobile).
- **Mini-exercice à la 3e personne (Salif) orienté reconnaissance d'écrans et sécurité** : conformément aux points 15 et 16 de la relecture 1, le mini-exercice teste la reconnaissance du choix `Personnalisé` face à la mise à niveau, la réaction de sécurité devant un disque de sauvegarde oublié (`Lecteur 1`), et la conduite face à une mauvaise édition (`0xC004F212`) sans jamais payer.
- **Aucun nouveau terme dans `termes_nouveaux: []`** : la fiche du module indique « Termes prévus par la fiche : aucun » et les mots système utilisés (`partition`, `BIOS/UEFI`, `Démarrage sécurisé`, `pilote`) ne figurent pas dans `docs/glossaire.md`. Ils seront définis simplement à leur première apparition dans le cours (et le mot « microprogramme » sera remplacé ou défini simplement comme programme de démarrage interne).
- **Transparence** : aucun fichier de `outils/` n'a été ouvert. Seuls la consigne, `sources.yaml`, `journal.md`, `docs/guide-pedagogique.md`, `docs/glossaire.md` et `docs/format-contenu.md` ont été lus.

### Écarté
- **Voie de restauration via l'Historique des fichiers** : écartée conformément au point 3 de la relecture 1, aucune page lue dans `sources.yaml` ne documentant la reconnexion d'une sauvegarde d'Historique des fichiers sur un Windows 10 neuf. Seule la copie manuelle officielle (`ms-transferer-fichiers-externe`, `f66`–`f73`) est retenue.
- **Écrans propres à Windows 11** : totalement écartés (défaut bloquant de la version 1).
- **Exemple de code exécutable** : écarté car le terminal et Python ne sont pas encore dans les notions préalables (`pc-pret`, `pc-pas-pret`, `passer-64-bits`).
- **Ajout de termes hors glossaire dans `termes_nouveaux`** : écarté pour respecter la fiche (« aucun ») et `docs/glossaire.md`.

### Doutes
- **Deux grandes phases dans une seule leçon et tension forte sur la limite bloquante de 800 mots** : la notion regroupe en pratique deux séquences complètes — (1) l'installation propre de Windows 10 64 bits depuis la clé USB et (2) la remise en état après installation (OOBE, pilote réseau manuel, activation et erreurs, `Winver`/Windows Update/ESU, réactivation du Démarrage sécurisé, copie des fichiers). À la rédaction, respecter simultanément la limite bloquante de 800 mots (relecture 1, point 17) et l'ensemble des points bloquants, majeurs et mineurs demandera une rédaction très dense sans aucune répétition avec `passer-64-bits` et `pc-pas-pret`. S'il faut couper pour tenir sous 800 mots, les parties les plus réalistes à condenser sans mettre Awa en danger sont : le chemin secondaire `Maj + Redémarrer` vers le BIOS (garder l'appui sur la touche au démarrage), le regroupement des erreurs d'activation secondaires (`0x8007267C` et `0x803F7001`) en deux phrases très courtes, et la synthèse des clics de copie manuelle (en gardant les libellés clés `Explorateur de fichiers`, `Ce PC`, `Copier vers`, `Éjecter`).
- **Sous-détails non prouvés par `sources.yaml` à conserver en `TODO(vérifier)` avec consigne de secours claire lors de la rédaction** :
  - Libellé exact de l'option « Mise à niveau » face à `Personnalisé : installer uniquement Windows (avancé)` (consigne de secours : ne choisir que `Personnalisé : installer uniquement Windows (avancé)`).
  - Présence éventuelle de variantes « N » ou « Langue unique » dans la liste des éditions (consigne de secours : choisir exactement le nom noté à la leçon précédente).
  - Libellé exact du bouton `Supprimer` et texte exact de la boîte de confirmation de perte de données sur `Où souhaitez-vous installer Windows ?` (consigne de secours : ne rien supprimer tant que la sauvegarde n'est pas débranchée et le `Lecteur 0` reconnu à sa taille).
  - Consigne explicite de débrancher la clé USB si l'écran d'installation revient en boucle après un redémarrage (`f28` prouve seulement de vérifier le démarrage sur le disque système et non sur la clé ; consigne de secours : ne pas appuyer sur une touche au redémarrage, ou éteindre et retirer la clé avant de rallumer).
  - Libellés exacts en français pour passer l'OOBE Windows 10 1909+/22H2 sans connexion Internet ni compte Microsoft (consigne de secours : se connecter hors forfait avec un compte Microsoft ou utiliser `Créer un compte`, sans rien payer).
  - Libellé exact de l'option de recherche locale dans `Mettre à jour les pilotes` (`f58` contient une faute de traduction automatique de Microsoft : `Parcourir Rechercher des pilotes sur mon ordinateur`), et cas d'un pilote fabricant fourni comme fichier installeur à double-cliquer plutôt qu'un dossier à parcourir.
  - Démarche gratuite restante si `0x803F7001` persiste malgré le bon compte et la bonne édition (consigne de secours : ne rien payer et demander de l'aide sur GitHub Discussions).
- **Déduction à marquer explicitement sans renvoi** : pour `0x8007267C`, `f39` donne la cause et demande de vérifier la connexion Internet et le pare-feu ; « réessayer plus tard » devra être écrit comme une déduction, sans renvoi `[^…]`.

## Rédaction — 2026-11-26

### Décisions
- **Structure en trois temps (`Démarrer`, `Installer`, `Finir`)** : suit strictement `plan.yaml` et corrige tous les points bloquants, majeurs et mineurs de la relecture 1 à partir des libellés Windows 10 sourcés dans `sources.yaml` (aucun écran Windows 11).
- **Sécurité et autonomie sans impasse** : un seul encadré `<Attention>` regroupe la vérification de la sauvegarde débranchée, l'identification de `Lecteur 0` à sa taille, l'interdiction de toucher un autre disque (`f25`) et la conduite de secours devant plusieurs disques, un autre écran ou une erreur. Chaque `TODO(vérifier)` donne une consigne d'action immédiate pour ne jamais bloquer Awa.
- **Formulation hors forfait et coût zéro** : la règle sur la connexion hors forfait (école, université, cybercafé, box d'un proche ; partage de connexion du téléphone exclu) est placée dès l'assistant initial, et le principe de gratuité (ne jamais payer face à une erreur d'activation) est rappelé sans renvoi externe.
- **Évitement de la copie et du jargon** : aucune citation longue n'est recopiée (notamment le message d'activation limité à « licence numérique liée à votre compte Microsoft »), « microprogramme » est remplacé par « programme interne », et `partition`, `pilotes`, `menu de démarrage`, `BIOS/UEFI` et `Démarrage sécurisé` sont définis à leur apparition. Les flèches `→` remplacent `>` dans les chemins de menus pour la lisibilité MDX.
- **Exemple et mini-exercice** : l'exemple suit Moussa à Bamako sur le réseau universitaire (hors forfait, activation et vérification `Winver`) ; le mini-exercice porte sur Salif (solution à la 3e personne) et vérifie la reconnaissance de l'écran `Personnalisé` face à la mise à niveau, la réaction devant une sauvegarde branchée (`Lecteur 1`) et la conduite face à `0xC004F212`.
- **Transparence** : aucun fichier de `outils/` n'a été ouvert. Seuls la consigne, `plan.yaml`, `sources.yaml`, `journal.md`, `docs/guide-pedagogique.md`, `docs/format-contenu.md` et `docs/glossaire.md` ont été lus.

### Écarté
- **Restauration par Historique des fichiers ou « Restaurer les versions précédentes »** : écartée faute de source pour un Windows 10 neuf (conformément à la relecture 1 et à `plan.yaml`) ; seule la copie manuelle officielle avec `Éjecter` est retenue.
- **Chemin secondaire `Maj + Redémarrer` vers le BIOS (`f8`) et détail des boutons de `Copier vers` (`Documents`, `Images`, etc.)** : condensés ou omis pour rester dans la cible de longueur tout en gardant les étapes essentielles et sûres (`F1`, `F2`, `F12`, `Échap`, `Accueil` → `Sélectionner tout`, `Copier vers`, `Éjecter`).
- **Bloc de code Python** : écarté (`langage: aucun` dans `plan.yaml`), la leçon précédant l'introduction du terminal et de Python.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Éteins le PC via Arrêter, rallume-le et ouvre le menu de démarrage… » | f1 (`crabe-installer-win10`), f3 (`dell-reinstaller-win10`), continuité `passer-64-bits` |
| « Choisis ta clé par sa marque, ou UEFI BOOT après plusieurs F12 sur Dell. » | f2 (`crabe-installer-win10`), f3 et f4 (`dell-reinstaller-win10`) |
| « Sinon, consulte le fabricant pour l'ordre de démarrage. » | f5 (`ms-reinstaller-support`) |
| « Ne le confonds pas avec les réglages BIOS/UEFI (F1, F2, F12, Échap). » | f7 (`ms-demarrage-securise`) |
| « Suis le fabricant : une erreur peut bloquer le PC. » | f10 (`ms-demarrage-securise`) |
| « Le Démarrage sécurisé vérifie le programme interne approuvé. » | f6 (`ms-demarrage-securise`) |
| « S'il bloque, passe-le sur Désactivé si possible, souvent sous Sécurité… » | f9 (`ms-demarrage-securise`) |
| « Appuie sur une touche au lancement USB, choisis ta langue, Suivant, Installer maintenant. » | f14, f15, f16 (`crabe-installer-win10`) |
| « Avec une licence numérique, choisis Je n'ai pas de clé de produit (Product Key). » | f18 (`crabe-installer-win10`) |
| « Si la clé est dans la carte mère, l'écran disparaît. » | f17 (`ms-reinstaller-support`) |
| « Sans clé ni licence liée, ferme et lie-la. » | f19 (`ms-reinstaller-support`) |
| « Choisis ton édition exacte, identique à ta licence. » | f20 (`crabe-installer-win10`), f21 (`ms-reinstaller-support`) |
| « Accepte la licence et choisis Personnalisé : installer uniquement Windows (avancé), qui efface tout. » | f22, f23 (`crabe-installer-win10`), f63 (`ms-options-recuperation`) |
| « TODO(vérifier): variantes N, Langue unique, mise à niveau… » | TODO(vérifier) + consigne de secours |
| « Sur Où souhaitez-vous installer Windows ?, une partition est une zone séparée… » | f24 (`crabe-installer-win10`) + définition |
| « Tous les disques s'affichent : le tien montre Lecteur 0 Partition …, souvent Principal. » | f45, f64 (`crabe-reinitialiser-win10`) |
| « Vérifie que ta sauvegarde est débranchée et reconnais Lecteur 0 à sa taille. » | règle de la formation |
| « Ne touche rien hors du Disque 0. » | f25 (`ms-reinstaller-support`) |
| « Devant plusieurs disques, une erreur ou un autre écran, ne supprime rien. Arrête-toi et consulte… » | règle de la formation |
| « Supprime les partitions Windows 10 du Lecteur 0, sélectionne l'espace non alloué puis Suivant. » | f46, f47 (`crabe-reinitialiser-win10`), f26 (`crabe-installer-win10`) |
| « TODO(vérifier): bouton Supprimer et confirmation… » | TODO(vérifier) + consigne de secours |
| « Compte en général 30 minutes à 2 heures : le PC redémarre seul, n'éteins pas… » | f62 (`ms-options-recuperation`), f27 (`ms-reinstaller-support`), règle de sécurité |
| « Vérifie qu'il démarre sur le disque système, pas la clé. » | f28 (`crabe-installer-win10`) |
| « TODO(vérifier): boucle USB… » | TODO(vérifier) + consigne de secours |
| « Dès ici, utilise une connexion qui n'utilise pas ton forfait… Le partage de connexion… » | règle de la formation |
| « Choisis région, clavier, Configurer pour une utilisation personnelle, ton compte Microsoft ou Créer un compte gratuit. » | f29, f30, f65 (`crabe-installer-win10`) + règle de la formation (coût zéro) |
| « Sur OneDrive, choisis Uniquement enregistrer des fichiers sur ce PC ; le compte local est caché depuis 1909. » | f32, f31 (`crabe-installer-win10`) |
| « TODO(vérifier): suite sans Internet… » | TODO(vérifier) + consigne de secours |
| « Windows Update installe la plupart des pilotes, programmes du matériel comme le réseau. » | f53 (`ms-pilotes-manuel`) |
| « Sans réseau, rebranche ta sauvegarde avec le pilote officiel du fabricant, décompressé si besoin. » | f54, f61 (`ms-pilotes-manuel`) + ordre sûr |
| « Fais clic droit sur Démarrer → Gestionnaire de périphériques, développe la catégorie, puis Mettre à jour le pilote. » | f55, f56, f57 (`ms-pilotes-manuel`) |
| « Choisis la recherche locale, le dossier, OK, Suivant. » | f58, f59, f60 (`ms-pilotes-manuel`) |
| « TODO(vérifier): libellé exact et installeur fabricant… » | TODO(vérifier) + consigne de secours |
| « Ouvre Paramètres → Mise à jour et sécurité → Activation : peu de données, contrairement aux mises à jour et pilotes. » | f33 (`ms-activer-windows`) + règle de la formation |
| « Ton compte affiche une « licence numérique liée à votre compte Microsoft ». » | f34, f35 (`ms-activer-windows`) |
| « N'utilise Modifier la clé de produit que pour une clé non saisie. » | f36 (`ms-activer-windows`) |
| « Sinon, en administrateur hors forfait, lance Dépanner, Activer Windows → Activer. » | f48, f49, f50, f52 (`ms-depanner-activation`) + règle de la formation |
| « Avec 0xC004F212 ou 0xC004F210, refais toute l'installation avec la bonne édition. » | f37 (`ms-erreurs-activation`) |
| « Pour 0x8007267C, vérifie Internet et pare-feu ; 0x803F7001 signale l'absence de licence valide. » | f39, f40 (`ms-erreurs-activation`) |
| « Par déduction, réessaie plus tard pour 0x8007267C, et ne paie rien. » | déduction + règle de la formation |
| « TODO(vérifier): voie gratuite pour 0x803F7001… » | TODO(vérifier) + consigne de secours |
| « Tape Winver pour voir version et build : vérifie 22H2, 19045. » | f41 (`ms-erreurs-activation`) + règle de la formation (`AGENTS.md` § 4, `pc-pas-pret`) |
| « Hors forfait, ouvre Windows Update, sélectionne Rechercher les mises à jour Windows, puis Télécharger & installer. » | f42, f43 (`ms-windows-update`) + règle de la formation |
| « Le support standard s'est arrêté le 14 octobre 2025 : vérifie l'ESU (pc-pas-pret). » | f44 (`ms-windows-update`) + continuité `pc-pas-pret` |
| « Réactive le Démarrage sécurisé sur Activé dans le BIOS si possible ; s'il bloque, désactive-le et redémarre. » | f11, f12 (`ms-demarrage-securise`) |
| « Rebranche ta sauvegarde, ouvre l'Explorateur de fichiers, sélectionne Ce PC, puis double-clique sur le lecteur externe. » | f66, f67, f68, f69 (`ms-transferer-fichiers-externe`) |
| « Utilise Accueil → Sélectionner tout, puis Copier vers. » | f70, f71 (`ms-transferer-fichiers-externe`) |
| « Vérifie tes fichiers, puis sélectionne Éjecter avant de débrancher. » | f72, f73 (`ms-transferer-fichiers-externe`) |
| Solution mini-exercice 3 (« en ignorant la clé ») | f51 (`ms-depanner-activation`) + règle de la formation |

### Doutes
- **Forte densité sur une seule notion (recommandation de découpage)** : la leçon couvre en fait deux procédures complètes — (1) l'installation propre de Windows 10 64 bits depuis la clé USB et (2) la remise en état complète après installation (assistant initial, pilote réseau manuel, activation et trois codes d'erreur, `Winver`/Windows Update/ESU, réactivation du Démarrage sécurisé et recopie des fichiers). Pour tenir dans la limite de longueur sans style télégraphique, certaines transitions ont été très condensées. Si le pilote ou les relecteurs jugent le texte encore trop dense ou trop long, il faudrait scinder la notion en deux : `installer-64-bits` (démarrage sur la clé jusqu'au premier bureau) et une notion suivante dédiée à la remise en état (pilote réseau, activation, mises à jour, recopie des fichiers).
- **Six `TODO(vérifier)` ouverts faute de preuve dans les pages lues** (tous présents dans la leçon avec une consigne de secours immédiate) : (1) présence de variantes « N » ou « Langue unique » et libellé exact de l'option de mise à niveau face à `Personnalisé` ; (2) libellé exact du bouton `Supprimer` et texte de la boîte de confirmation sur l'écran des partitions ; (3) consigne officielle de retrait de la clé en cas de redémarrage en boucle sur l'installeur ; (4) libellés exacts en français pour passer l'assistant initial sans Internet ni compte Microsoft ; (5) libellé exact en français de l'option de recherche locale dans `Mettre à jour les pilotes` (traduction automatique cassée dans `ms-pilotes-manuel`) et installation par double-clic sur un exécutable fabricant ; (6) démarche gratuite restante si `0x803F7001` persiste malgré le bon compte et la bonne édition.
- **Touches de démarrage d'autres fabricants que Dell** : seul `Dell` (`F12`, `UEFI BOOT`) est sourcé précisément ; pour les autres marques, la leçon donne la règle générale (`F11`, `F12`, `Échap` selon la marque, `f1`) et renvoie au fabricant en cas d'échec (`f5`).


## Correction 1 — 2026-11-26 (Rédaction)

### Défauts du rapport et causes
- **Bloquant `vouvoiement` (`lecon.mdx:17`)** : le titre exact de l'écran Windows 10 (`Où souhaitez-vous installer Windows ?`, fait `f24`) emploie le pronom « vous » propre à l'interface de Windows, mais il était écrit en gras sans guillemets français `« »`. Hors guillemets, le texte a été interprété comme un vouvoiement de l'apprenant.
- **Alerte `todo-verifier` (`6 TODO(vérifier)`)** : six détails mineurs ou de traduction automatique ne sont pas prouvés par les pages lues dans `sources.yaml`.
- **Alertes `doute` (4 occurrences) et `contournement` (1 occurrence)** : issues des traces de la passe précédente (`redaction-3`). Les mentions de doute reflètent les 6 `TODO(vérifier)` explicitement déclarés ; l'alerte `contournement` est un faux positif sur l'expression anglaise décrivant le fait de passer l'écran de clé de produit Windows 10 avec une licence numérique. Aucune règle ni aucun contrôle n'a été contourné.

### Ce qui a été changé
- **`lecon.mdx:17`** : remplacement de `**Où souhaitez-vous installer Windows ?**` par la citation entre guillemets français `« Où souhaitez-vous installer Windows ? »` (alignée sur la citation d'interface de la ligne 35 et fidèle à `f24`).
- **Transparence** : aucun fichier de `outils/` n'a été ouvert. Seuls la consigne, `lecon.mdx`, `journal.md`, `plan.yaml` et `sources.yaml` ont été lus.

### Ce qui n'a pas été changé (et pourquoi)
- **Tout le reste de `lecon.mdx`** : aucune autre erreur de format, de longueur, de source ou de vouvoiement n'a été signalée, et toutes les corrections de la relecture 1 sont déjà en place.
- **Les 6 `TODO(vérifier)`** : conservés volontairement conformément aux règles 1, 5 et 8 (pas d'affirmation sans source lue, libellés non prouvés ou issus d'une traduction automatique signalés) et à la relecture 1, chacun étant accompagné d'une consigne immédiate pour qu'Awa ne reste jamais bloquée.

### Doutes
- Aucun doute nouveau par rapport à la partie « Rédaction » ci-dessus : les 6 `TODO(vérifier)` restent à lever avant le passage au statut `relu`, et la densité de la notion (deux procédures complètes dans une seule leçon) reste signalée pour un éventuel découpage si les relecteurs le jugent utile.

## Rédaction v3 — Claude, 30 novembre 2026 (format « leçon fournie », avec l'ancien `remettre-en-etat`)

Réécriture complète (ancienne version dans `versions/v2/`). Environ 1 650 mots ; schéma `assets/installer-64-bits-schema.svg` (3 temps). Les faits de `remettre-en-etat` utilisés sont repris dans `sources.yaml` (r55, r68) ; les identifiants `ms-…` sont renommés `microsoft-…`.

### Décisions

- Structure : problème (Mariam, clé prête) → garder la leçon lisible ailleurs → trois temps (analogie du chantier) → 1 démarrer sur la clé → 2 installer → 3 configurer → 4 remettre en place (réseau, activation, vérification, mises à jour, fichiers) → 2 exemples → 2 erreurs (codes d'activation) → 2 mini-exercices.
- **Démarrage sécurisé retiré** : la clé officielle de Microsoft n'en a normalement pas besoin, et le désactiver est un geste à risque (f10). La leçon dit seulement de ne rien changer dans le BIOS.
- **TODO levés** : suppression des partitions (page Microsoft relue aujourd'hui : « Supprimer la partition », un seul espace non alloué, f74, f75 ; la page décrit l'écran de Windows 11, d'où « Microsoft l'appelle… ») ; compte hors connexion (Le Crabe Info, f76) ; libellés du pilote (Intel, f77-f79) ; éditions proches (règle : le nom noté, mot pour mot) ; `0x803F7001` (règle : rien à acheter, vérifier compte et édition, GitHub Discussions) ; redémarrage sur la clé (déduction de f14 et f28 : si l'écran de langue revient, éteindre et retirer la clé).
- **« Personnalisé » n'efface pas à lui seul** (relecture 2) : la leçon fait supprimer les partitions ; la mise à niveau est écartée parce que 32 → 64 bits exige de reformater (FAQ Microsoft).
- Licence Le Crabe Info CC BY-NC-SA : seuls des libellés d'écran courts sont repris, mentionné dans la note.

### Doutes

1. `TODO(vérifier)` : où apparaît « Compte hors connexion » sous Windows 10 22H2 sans réseau (Le Crabe Info dit l'option cachée depuis 1909).
2. Libellé du bouton de suppression sous Windows 10 (la page Microsoft montre l'écran de Windows 11).

### Corrections après la relecture 3 (expert), 30 novembre 2026

Voir `audits/relecture-3-expert.md`. Nouvelles sources : ASUS OOBE, connexions limitées, compte local, versions de Windows 10 (f80-f87). Reste 1 TODO : nom de la colonne des tailles.
