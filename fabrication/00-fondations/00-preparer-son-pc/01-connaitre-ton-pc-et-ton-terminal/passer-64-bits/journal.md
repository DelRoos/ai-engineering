## Recherche — 2026-11-26

### Décisions
- Réutilisation prioritaire des 4 pages officielles Microsoft déjà validées dans la leçon `pc-pas-pret` (`software-download/windows10`, `windows-32-bits-et-64-bits-forum-aux-questions`, `memory-limits-for-windows-releases`, `sauvegarder-votre-pc-windows`), conformément au cadrage de la leçon.
- Sélection de 8 pages officielles Microsoft complémentaires (12 candidats au total, dans la limite de 3 à 12 pages) en privilégiant les versions `fr-fr` pour disposer des libellés d'interface exacts en français (règle 8) : activation (`c39005d4-...`) et erreurs d'activation (`09d8fb64-...`), sauvegarde et restauration sur lecteur externe (`352091d2-...` et `7bf065bf-...`), création du support d'installation (`99a58364-...`), réinstallation avec support d'installation (`d8369486-...`), options de récupération (`31ce2444-...`), et chemins de mise à niveau Microsoft Learn (`windows-upgrade-paths`) pour confirmer qu'une mise à niveau sur place 32 bits vers 64 bits est impossible.
- Chaque question de recherche dispose d'au moins deux pages candidates officielles (`repond_a`), afin qu'une éventuelle page inaccessible ou redirigée ne laisse aucun point sans source.
- Les exigences propres à la formation (obligation de Windows 64 bits pour la formation, règle de sécurité consistant à débrancher le disque de sauvegarde avant l'installation, ne pas imposer d'achat et proposer l'emprunt de clé, utiliser une connexion hors forfait mobile, conserver 40 Go libres sur `C:`) ne figurent pas dans `questions`, car elles relèvent d'`AGENTS.md` et de la fiche (règle 7).
- Vérification de chaque identifiant (GUID) de page Microsoft Support par une recherche ciblée sur `site:support.microsoft.com/fr-fr/windows` avant de retenir l'URL.

### Écarté
- Pages tierces, guides commerciaux, sites de vente de clés, forums et vidéos vus dans les résultats (`youtube.com`, `reddit.com`, `scribd.com`, `microsoftsoftwareswap.com`, `keychannel.de`, `hypestkey.com`, `digitalmsdeals.com`, `blackview.hk`, `lecrabeinfo.net`, `clubic.com`, `aomei.fr`, `ninjaone.com`, `coolblue.be`, `computershop.eu`, `fastsoftware.fr`, `joalh.com`, `emtec-international.com`, `r-jc.jp`) : écartés au profit des sources primaires officielles Microsoft.
- `https://learn.microsoft.com/en-us/answers/questions/449419/how-do-i-upgrade-windows-10-from-32-bit-to-64-bit` : page de forum Q&A (écartée selon la règle sur les forums de réponses).
- `https://learn.microsoft.com/fr-fr/windows-hardware/manufacture/desktop/boot-from-a-usb-drive` (et sa version `en-us`) : documentation OEM consacrée à Windows Factory OS (clé USB 32 Go, DISM, WSK, Secure Boot désactivé), inadaptée à une réinstallation grand public de Windows 10.
- `https://support.microsoft.com/fr-fr/surface/d%C3%A9marrer-surface-%C3%A0-partir-d-un-p%C3%A9riph%C3%A9rique-usb-fe7a7329-b68d-7685-d7d9-369b70327f2c` : procédure propre aux appareils Microsoft Surface, non représentative des PC portables d'entrée de gamme.
- `https://support.microsoft.com/fr-fr/windows/m%C3%A9thodes-d-installation-windows-11-844cd934-0ef6-4482-b371-ad0aaf1ef7b5` : porte sur Windows 11, alors que la leçon traite le passage de Windows 10 32 bits à Windows 10 64 bits.
- `https://support.microsoft.com/fr-fr/windows/param%C3%A8tres-de-d%C3%A9marrage-de-windows-92f85c61-dc2f-31a6-a80f-903b22f4cda9` : porte sur le mode sans échec et les paramètres de démarrage de Windows, moins pertinente que `options-de-r%C3%A9cup%C3%A9ration-dans-windows-31ce2444-7de3-818c-d626-e3b5a3024da5`.
- URLs Microsoft Support dont le GUID n'a pas été confirmé lors de la vérification ciblée (`c30ceab5-f0fc-5841-436f-f82ea175c83d`, `1432e9f4-2795-0373-cfcf-619f5a772522`, `7164eb3e-d698-43d9-ab7b-d4506c8fc028`, `def5b699-0d85-4874-9842-83b6cb5d43e5`, `31ce2444-7de3-818c-d62a-e3b5a19b34db`, `a3597d6a-54e7-4Ode-5c6a-49d68a916327`) : écartées pour éviter des liens cassés ou erronés.

### Doutes
- **Taille exacte du téléchargement Windows 10 (Media Creation Tool / fichiers d'installation)** : les pages officielles Microsoft indiquent l'exigence d'une clé USB d'au moins 8 Go, mais il reste à vérifier dans les pages lues par le pilote si la taille exacte du téléchargement en Go y est mentionnée (sinon, prévoir un `TODO(vérifier)` à l'extraction et à la rédaction).
- **Détail des écrans d'installation et du démarrage sur clé USB en français** : les touches d'accès au menu de démarrage dépendent du constructeur, et il faudra vérifier à la lecture effective ce que les pages `d8369486-3e33-7d9c-dccc-859e2b022fc7`, `options-de-r%C3%A9cup%C3%A9ration-dans-windows-31ce2444-7de3-818c-d626-e3b5a3024da5`, `99a58364-8c02-206f-aa6f-40c31507d391` et `software-download/windows10` décrivent explicitement pour Windows 10 (en particulier si certaines sections ont été recentrées sur Windows 11).
- **Chevauchement ou redirection possible des pages de sauvegarde locale** : `352091d2-bb9d-3ea3-ed18-52ef2b88cbef` et `7bf065bf-f1ea-0a78-c1cf-7dcf51cc8bfc` pourraient rediriger l'une vers l'autre ou vers `87a81f8a-78fa-456e-b521-ac0560e32338`, et la page Microsoft sur la copie manuelle vers un périphérique de stockage externe n'a pas eu de GUID confirmé lors de la recherche.
- **Libellés Windows 10 sur la page d'activation (`activer-windows-c39005d4-95ee-b91e-b399-2820fda32227`)** : vérifier à la lecture que la page contient bien l'onglet ou les libellés Windows 10 (`Paramètres` > `Mise à jour et sécurité` > `Activation`) ainsi que les conditions exactes de réactivation automatique d'une licence numérique après réinstallation.

## Extraction — 2026-11-26

### Décisions
- Retenu 7 pages officielles Microsoft lues intégralement (`microsoft-telecharger-windows10`, `microsoft-faq-32-64-bits`, `microsoft-limites-memoire`, `microsoft-activer-windows`, `microsoft-erreurs-activation`, `microsoft-historique-fichiers`, `microsoft-sauvegarde-windows`), qui couvrent ensemble les 6 questions de `candidats.yaml` (`questions_sans_source: []`).
- Extrait 40 faits élémentaires (`f1` à `f40`), chacun appuyé par une citation recopiée mot pour mot depuis le fichier texte correspondant dans `pages/`, en conservant strictement les conditions d'origine (notamment `If the memory is remapped` dans `f4`, même édition sur le même appareil pour la réactivation par licence numérique dans `f9` et `f11`, absence de changement matériel majeur dans `f15`, et caractère habituel des touches BIOS/UEFI selon le fabricant dans `f33`).
- Pour `f3` (tableau des limites mémoire Windows 10), conservé le bloc de tableau complet avec les en-têtes `Version`, `Limit on X86`, `Limit on X64` afin que les chiffres 4 Go (x86), 128 Go (Home x64) et 2 To (Pro x64) soient explicitement rattachés à leurs colonnes dans la citation.
- Gardé la citation sur OneDrive (`f22`, 5 Go gratuits) uniquement pour montrer les limites d'une sauvegarde cloud sur forfait mobile et justifier le recours à un support externe local, sans imposer d'achat.

### Écarté
- `https://learn.microsoft.com/en-us/windows/deployment/upgrade/windows-upgrade-paths` (`f4fd0542df7b4512.txt`) : lue en entier, cette page ne traite que des changements d'édition (Home, Pro, Enterprise, LTSC, N/KN) et ne mentionne pas le passage 32 bits vers 64 bits ; la nécessité de reformater et réinstaller est déjà directement prouvée par `microsoft-faq-32-64-bits` (`f1`).
- `https://support.microsoft.com/fr-fr/windows/sauvegarder-et-restaurer-dans-windows-352091d2-bb9d-3ea3-ed18-52ef2b88cbef` (`7bde0460b2ae6685.txt`) : contenu strictement identique (19 642 caractères, 455 lignes) à `sauvegarder-votre-pc-windows-87a81f8a-78fa-456e-b521-ac0560e32338` (redirection Microsoft vers la même page « Sauvegarder et restaurer avec Sauvegarde Windows »).
- Les pages `d8369486-3e33-7d9c-dccc-859e2b022fc7` (`pages/c08553e60c3f3330.txt`, « Réinstaller Windows avec le support d’installation ») et `options-de-r%C3%A9cup%C3%A9ration-dans-windows-31ce2444-7de3-818c-d626-e3b5a3024da5` (`pages/eff93a2c48629d40.txt`) avaient en fait bien été lues par le pilote le 2026-11-26 (`pages.yaml`) ; seule `cr%C3%A9ation-d-un-support-d-installation-pour-windows-99a58364-8c02-206f-aa6f-40c31507d391` est en erreur 404. Corrigé lors de « Correction relecture-1 » avec l'ajout de `microsoft-reinstaller-support` et de ses faits dans `sources.yaml`.

### Doutes
- **Taille exacte du téléchargement de Windows 10 (outil de création de supports)** : aucune page lue n'indique le volume exact en Go à télécharger (`microsoft-telecharger-windows10` indique seulement « un stockage de données suffisant » et une clé USB d'au moins 8 Go). Lors du plan et de la rédaction, il faudra signaler la taille de téléchargement avec `TODO(vérifier)`.
- **Écrans intermédiaires après « Installer Windows »** : les 3 pages sur la réinstallation et la récupération ayant échoué au téléchargement, `microsoft-telecharger-windows10` décrit le démarrage sur la clé (BIOS/UEFI, arrêt complet, `Installer Windows`, `Suivant`) mais ne détaille pas les écrans suivants (choix d'installation personnalisée, sélection/effacement des partitions). Conformément au cadrage, ces écrans non documentés par une page lue ne devront pas être inventés et resteront en `TODO(vérifier)` à la rédaction.
- **Imperfections de traduction automatique sur deux pages Microsoft `fr-fr`** :
  - `microsoft-activer-windows` contient des libellés traduits automatiquement (« Pour case activée status d’activation », « Mise à jour & sécurité » en ligne 394 vs « Mise à jour des paramètres> & Activationde sécurité> » ailleurs) ; sur Windows 10 fr-FR, le libellé exact à vérifier est « Mise à jour et sécurité » (`TODO(vérifier)` si besoin de distinguer `&` et `et`, ou utiliser exactement le libellé de la source).
  - `microsoft-historique-fichiers` (ligne 146) mentionne `Afficher d’autres options>Inclure dans la bibliothèque`, qui correspond au menu contextuel de Windows 11 plutôt qu'à celui de Windows 10. Par ailleurs, la copie manuelle directe de fichiers vers un disque ou une clé externe (demandée par le cadrage) n'a pas de page Microsoft `fr-fr` dédiée parmi les pages lues (seuls l'Historique des fichiers et Sauvegarde Windows ont été lus).
- **Double libellé pour vérifier l'édition/architecture** : `microsoft-telecharger-windows10` parle d'« Infos PC sous Paramètres du PC » (ancien libellé), alors que `microsoft-faq-32-64-bits` donne `Paramètres>Système>À propos de` ; à la rédaction, privilégier le chemin de `microsoft-faq-32-64-bits` (cohérent avec Windows 10 22H2) et le libellé exact « Système d’exploitation 64 bits, processeur x64 » vérifié par le pilote selon le cadrage.

## Plan — 2026-11-26

### Décisions
- **Une seule idée directrice** : toute la leçon est centrée sur une idée unique — *l'ordre strict d'une réinstallation sûre en 64 bits* — car l'opération efface tout le disque (`f1`). Les 7 points exigés par le cadrage forment les étapes séquentielles d'une même procédure plutôt que des notions séparées.
- **Fil rouge et contexte local** : le problème de départ et l'exemple reprennent le fil rouge du module (Moussa à Bamako, PC d'occasion de 8 Go, forfait mobile limité), appliqué au PC de sa sœur Mariam pour ne pas entrer en contradiction éventuelle avec le propre PC de Moussa vu dans `pc-pret`. Le mini-exercice reprend la situation de l'amie d'Awa à Bafoussam évoquée dans le cadrage, avec un diagnostic d'erreurs réalisable sur papier ou de tête (sans demander à l'apprenant de formater son propre PC).
- **Aucun code exécutable (`langage: aucun`, `executable: false`)** : le terminal et Python ne sont enseignés que plus tard dans le chapitre ; la leçon ne s'appuie que sur `pc-pret` et `pc-pas-pret` (`notions_prealables: [pc-pret, pc-pas-pret]`).
- **`termes_nouveaux: []`** : conforme à la fiche du module (« Termes prévus par la fiche : aucun ») et à `docs/glossaire.md`. Les mots `BIOS` et `UEFI` issus de `f4`, `f33` et `f34` seront expliqués simplement en français dans la leçon lors de la rédaction, sans les imposer comme nouveaux termes du glossaire.
- **Préservation stricte des conditions des sources et des règles de la formation** : la condition « si la mémoire est remappée » (`f4`), la correspondance exacte de l'édition et de l'appareil sans changement matériel majeur (`f9`, `f11`, `f13`, `f15`), l'exigence de connexion hors forfait mobile sans achat imposé (emprunt de clé vidée au préalable), le débranchement physique du disque de sauvegarde, et les 40 Go libres sur `C:` sont tous intégrés dès le plan.
- **Maintien explicite des `TODO(vérifier)`** : la taille exacte du téléchargement de Windows 10, les écrans intermédiaires d'installation personnalisée/partitionnement après `Installer Windows`, et la variante typographique `Mise à jour & sécurité` vs `Mise à jour et sécurité` sur Windows 10 fr-FR sont explicitement marqués à vérifier.

### Écarté
- **`f8` (procédure détaillée pour lier un compte Microsoft), `f12` (cas particulier d'une mise à niveau antérieure), `f14` (code d'erreur hexadécimal `0x803F7001`)** : écartés du plan pour respecter le plafond bloquant de 800 mots sans passer en style télégraphique ; `f5`, `f6`, `f7`, `f9`, `f10`, `f11`, `f13`, `f15` et `f16` suffisent à couvrir toute la vérification et la réactivation demandées par le cadrage.
- **`f18`, `f19`, `f20`, `f21` (chemins détaillés de l'Historique des fichiers dans le Panneau de configuration) et `f22` (OneDrive limité à 5 Go gratuits)** : écartés pour garder la leçon sous 800 mots, éviter le libellé Windows 11 présent dans `f20` (« Afficher d'autres options »), et privilégier la sauvegarde directe sur un support externe local (avec mention brève de l'Historique des fichiers via `f17`).
- **Ajouter des termes nouveaux (`BIOS`, `UEFI`, `formatage`) dans `termes_nouveaux`** : écarté car la fiche ne prévoit aucun terme nouveau pour cette leçon et ces termes ne figurent pas dans `docs/glossaire.md`.

### Doutes
- **Budget strict de 800 mots (bloquant)** : la procédure comporte 7 étapes détaillées obligatoires d'après le cadrage, plus un exemple fil rouge et un mini-exercice avec solution. Même en ayant écarté 8 faits secondaires (`f8`, `f12`, `f14`, `f18`–`f22`), le respect des 800 mots à la rédaction sera très serré sans tomber dans le style télégraphique : il faudra surveiller la concision de chaque paragraphe à l'étape de rédaction, ou signaler au mainteneur si la limite de 800 mots ne permet pas de tout expliquer sereinement.
- **Trois faits absents des pages lues (déjà signalés à l'extraction)** : (1) taille exacte en Go du téléchargement via l'outil de création de supports Windows 10 ; (2) détail des écrans d'installation entre `Installer Windows` et le premier démarrage (choix d'installation personnalisée et sélection/effacement des partitions) ; (3) libellé exact `Mise à jour & sécurité` vs `Mise à jour et sécurité` dans Windows 10 22H2 fr-FR. Ils devront rester en `TODO(vérifier)` à la rédaction tant qu'aucune source lue ou vérification du pilote ne les fournit.
- **Copie manuelle des fichiers** : aucune page Microsoft lue dans `sources.yaml` ne décrit la copie manuelle par glisser-déposer ou copier-coller vers une clé ou un disque externe (seuls `f32` et `f17` évoquent la sauvegarde) ; ce geste pratique relèvera des consignes de sécurité du cadrage (sans renvoi vers une source qui ne le décrit pas).

## Rédaction — 2026-11-26

### Décisions
- **Structure chronologique en 6 étapes numérotées (`###`)** : toute la leçon suit l'ordre strict d'une réinstallation sûre (vérifier l'activation, sauvegarder à part, créer la clé 64 bits, débrancher la sauvegarde, démarrer sur la clé, vérifier et restaurer), précédée du problème de départ (Mariam à Bamako) et de l'analogie du carrelage, puis suivie de `<Exemple>` (Moussa et Mariam) et `<MiniExercice>` (l'amie d'Awa à Bafoussam), conformément à `plan.yaml`.
- **Un seul encadré `<Attention>`** placé à l'étape 4 (débrancher physiquement la sauvegarde avant l'installation) pour isoler visuellement le geste qui évite d'effacer ses copies par erreur, conformément au guide pédagogique (§ 3 : une `<Attention>` par notion au plus).
- **Préservation stricte des conditions et des règles** : conservation de la condition de remappage mémoire par le BIOS (`f4`), de la réactivation conditionnée à la même édition sur le même PC sans changement matériel majeur (`f9`, `f10`, `f11`, `f15`) et à l'accès réseau (`f16`), de la formule imposée sur la connexion hors forfait mobile (règle 13), de l'emprunt de matériel sans achat avec vidage préalable de la clé, de la vérification de l'ouverture des copies, et de la règle des 40 Go libres sur `C:`.
- **Définition en ligne des mots techniques** : `BIOS`, `licence numérique`, `UEFI` et `pilotes` sont expliqués simplement à leur première apparition, sans introduire de nouveaux termes dans le glossaire (conforme à la fiche : aucun terme nouveau).
- **Syntaxe MDX sûre** : utilisation de `→` au lieu de `>` dans les chemins d'interface, aucune URL nue, lignes vides autour des composants MDX, aucun renvoi dupliqué dans un même paragraphe.
- **Maintien explicite des 3 `TODO(vérifier)`** directement dans la leçon : variante « & » / « et » dans `Mise à jour & sécurité`, taille exacte en Go du téléchargement Windows 10, et écrans intermédiaires après « Installer Windows ».
- **Concision sans style télégraphique** : rédaction serrée en phrases courtes pour couvrir les 7 points du cadrage, l'exemple et le mini-exercice en visant le plafond bloquant de 800 mots (le pilote mesurera la longueur exacte et la longueur des phrases).

### Écarté
- **La limite détaillée de 2 To pour Windows 10 Professionnel 64 bits (`f3`)** et le détail d'une clé de produit de 25 caractères à noter sur papier : écartés pour rester concis face au plafond de 800 mots tout en conservant le plafond 32 bits (4 Go), un exemple 64 bits (128 Go en Famille) et la condition de remappage (`f4`).
- **La mention explicite de la carte mère comme exemple de changement matériel majeur (`f15`)** : remplacée par « pièce majeure » pour garder la phrase courte et accessible, tout en conservant fidèlement la condition de `f15`.
- **Une seconde vérification détaillée de l'activation avec chemin complet à l'étape 6** : le chemin exact est déjà donné à l'étape 1 ; l'étape 6 rappelle directement de connecter Internet et de vérifier l'activation (`f5`, `f10`, `f16`) pour éviter la redondance.

### Doutes
- **Plafond bloquant de 800 mots** : la leçon rassemble 7 points obligatoires du cadrage, un exemple et un mini-exercice avec solution ; je ne peux pas mesurer le nombre exact de mots ni la longueur de chaque phrase (le pilote vérifiera). Si le plafond de 800 mots est dépassé, il faudra peut-être découper la notion ou alléger encore l'exemple ou le mini-exercice.
- **Trois points toujours en `TODO(vérifier)` dans le texte** : (1) libellé exact « Mise à jour & sécurité » vs « Mise à jour et sécurité » sur Windows 10 22H2 fr-FR ; (2) taille exacte en Go du téléchargement via l'outil de création de supports ; (3) écrans intermédiaires d'installation personnalisée et de sélection des partitions après « Installer Windows » (absents des pages lues).
- **Mention « 128 Go en Famille 64 bits » sans « 2 To en Professionnel »** : vérifier à la relecture si le fait de mentionner uniquement 128 Go (Famille) convient, alors que le mini-exercice évoque Windows 10 Professionnel.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La formation exige Windows 64 bits. » | règle de la formation |
| « En 32 bits, Windows 10 plafonne à 4 Go de RAM physique… » | f3 (`microsoft-limites-memoire`) |
| « Si le BIOS (programme de démarrage) remappe la mémoire… » | f4 (`microsoft-limites-memoire`) |
| « Passer en 64 bits demande un processeur compatible. » | f2 (`microsoft-faq-32-64-bits`) |
| « Cela reformate le disque (tout effacer) et oblige à tout réinstaller » | f1 (`microsoft-faq-32-64-bits`) |
| « Ouvre Démarrer → Paramètres → Mise à jour & sécurité → Activation » | f5 (`microsoft-activer-windows`) + `TODO(vérifier)` sur « & » ou « et » |
| « Sans licence numérique (autorisation liée au PC) ni clé de 25 caractères… » | f6 (`microsoft-activer-windows`) |
| « S'il n'est pas activé, ne réinstalle pas et ne paie rien. » | règle de la formation |
| « Demande de l'aide sur GitHub Discussions ou prends un autre PC. » | règle de la formation |
| « Avec une licence numérique, tu réinstalles la même édition sur ce PC sans clé. » | f9 (`microsoft-activer-windows`) |
| « Il se réactive en ligne (avec ton compte Microsoft si la licence y est liée) » | f7, f10 (`microsoft-activer-windows`) |
| « Cela marche tant qu'aucune pièce majeure n'a changé » | f15 (`microsoft-erreurs-activation`) |
| « Note ta langue (Heure et langue) et ton édition… » | f26, f27 (`microsoft-telecharger-windows10`) |
| « Sauvegarde ton PC sur un support séparé… ou avec l'Historique des fichiers » | f32 (`microsoft-telecharger-windows10`), règle de sécurité de la formation (support séparé), f17 (`microsoft-historique-fichiers`) |
| « Ouvre plusieurs copies pour vérifier qu'elles marchent. » | règle de sécurité de la formation |
| « Note les logiciels hors Microsoft Store à retélécharger sur le web » | f23 (`microsoft-sauvegarde-windows`) |
| « Pas besoin d'acheter : emprunte une clé pour Windows. » | règle de la formation |
| « Elle doit être vierge (au moins 8 Go), car tout son contenu sera supprimé » | f25, f31 (`microsoft-telecharger-windows10`) |
| « Si tu l'empruntes, son propriétaire doit la vider avant. » | règle de la formation |
| « Créer la clé demande Internet et peut entraîner des frais » | f24 (`microsoft-telecharger-windows10`) + `TODO(vérifier)` taille exacte en Go |
| « Utilise une connexion qui n'utilise pas ton forfait… » | règle de la formation |
| « Le partage de connexion de ton téléphone utilise ton forfait. » | règle de la formation |
| « Télécharge l'outil de création de supports sur le site officiel Microsoft et lance-le en administrateur. » | règle de sécurité de la formation (site officiel uniquement) + f28 (`microsoft-telecharger-windows10`) |
| « Choisis « Créer un support d’installation pour un autre PC » puis Suivant. » | f29 (`microsoft-telecharger-windows10`) |
| « Prends la même langue, la même édition (Famille ou Professionnel), 64 bits et Clé USB » | f26, f27, f30, f31 (`microsoft-telecharger-windows10`) |
| « Une autre édition empêche l'activation » | f11 (`microsoft-activer-windows`) |
| « Débranche physiquement ton disque ou ta clé de sauvegarde avant d'installer. » | règle de sécurité de la formation |
| « Tu choisiras bientôt le disque à effacer : débrancher ta sauvegarde évite toute erreur. » | règle de sécurité de la formation |
| « Si l'ancien Windows repart, fais un arrêt complet via le bouton d'alimentation puis Arrêter. » | f35 (`microsoft-telecharger-windows10`) |
| « Ouvre le menu de démarrage ou le BIOS/UEFI (interface de démarrage) dès l'allumage. » | f33 (`microsoft-telecharger-windows10`) |
| « Appuie généralement sur F2, F12, Suppr ou Échap, selon le fabricant. » | f33 (`microsoft-telecharger-windows10`) |
| « Si la clé n'apparaît pas, consulte le fabricant pour désactiver temporairement le démarrage sécurisé » | f34 (`microsoft-telecharger-windows10`) |
| « Sur Installer Windows, choisis langue, heure, clavier, Suivant, puis Installer Windows » | f36 (`microsoft-telecharger-windows10`) |
| « Avec une licence numérique, choisis « Je n’ai pas de clé de produit » » | f10 (`microsoft-activer-windows`) |
| « TODO(vérifier) : écrans d'installation personnalisée et de choix du disque. » | `TODO(vérifier)` (absent des pages lues) |
| « Le PC redémarre plusieurs fois : ne l'éteins pas » | f37 (`microsoft-telecharger-windows10`) |
| « Ouvre Démarrer → Paramètres → Système → À propos de. » | f38 (`microsoft-faq-32-64-bits`) |
| « Dans Type du système, vérifie « Système d’exploitation 64 bits, processeur x64 » » | f39 (`microsoft-faq-32-64-bits`) + libellé exact vérifié par le pilote sur Windows 10 22H2 fr-FR |
| « Connecte Internet et vérifie l'activation : sans réseau ou avec un pare-feu bloquant, elle peut échouer » | f5, f10 (`microsoft-activer-windows`), f16 (`microsoft-erreurs-activation`) |
| « Lance Windows Update (Rechercher des mises à jour) pour les pilotes (programmes du matériel) » | f40 (`microsoft-telecharger-windows10`) |
| « Rebranche ta sauvegarde et ne remets sur C: que l'essentiel pour garder 40 Go libres. » | règle de la formation |
| « Réinstalle tes logiciels depuis le web (site officiel uniquement). » | f23 (`microsoft-sauvegarde-windows`) + règle de sécurité de la formation |
| « Refais enfin « Vérifier que ton PC est prêt ». » | règle de la formation (enchaînement avec la leçon `pc-pret`) |


## Correction relecture-1 — 2026-11-26

### Décisions
- **Point 1 (bloquant — édition choisie à l'installation, pas dans l'outil)** : ajouté `f41` (`P:107`) dans `sources.yaml` pour montrer que l'entrée « Windows 10 » de l'outil couvre toutes les éditions sauf Entreprise. Dans `lecon.mdx`, l'étape 3 demande désormais langue, « Windows 10 », **64 bits (x64)** et **Clé USB** ; le choix de l'édition (Famille ou Professionnel) est déplacé à l'étape 5 sur **Sélectionner une image** (`f13`, `f52`). L'exemple et le mini-exercice (erreur 5 et bon ordre) ont été corrigés en conséquence (suppression de « clé Professionnel »).
- **Point 2 (bloquant — choix du disque depuis la page R et correction du journal)** : la page `pages/c08553e60c3f3330.txt` (`https://support.microsoft.com/fr-fr/windows/d8369486-3e33-7d9c-dccc-859e2b022fc7`, « Réinstaller Windows avec le support d’installation ») avait bien été lue par le pilote dans `pages.yaml` ; la mention erronée « non lue » dans la section « Extraction » de ce journal a été corrigée. La source `microsoft-reinstaller-support` et les faits `f50`–`f54` ont été ajoutés à `sources.yaml` avec leurs citations exactes. L'étape 5 détaille désormais pas à pas « Je n’ai pas de clé de produit », **Sélectionner une image**, la suppression des partitions (terme défini en « zone du disque ») du **Disque 0** uniquement avec l'avertissement sur les autres disques (**Disque 1**…), **Espace non alloué du disque 0**, **Suivant** et **Installer**, en signalant explicitement que les écrans Windows 10 peuvent différer légèrement (`TODO(vérifier)`), car la page R décrit Windows 11.
- **Point 3 (bloquant — taille du téléchargement et cybercafé)** : retiré le `TODO(vérifier)` de taille et remplacé par la règle de la formation sans renvoi (« Le téléchargement fait plusieurs Go. Fais-le seulement avec une connexion qui n'utilise pas ton forfait… » + partage de connexion). Ajouté la marche à suivre au cybercafé (apporter son PC, ou utiliser le leur avec un compte administrateur).
- **Point 4 (bloquant — mises à jour hors forfait et pilote réseau avant d'effacer)** : ajouté `f42` (`P:99`) sur la consultation du site du fabricant pour les pilotes avant d'installer ; ajouté dès l'étape 2 le téléchargement du pilote réseau (wifi) sur le disque de sauvegarde (règle de la formation), et à l'étape 6 la règle hors forfait pour Windows Update/activation ainsi que le secours par pilote sauvegardé ou câble réseau.
- **Point 5 (majeur — deux cas d'activation, distinction clé de produit / clé USB, doute 32→64 bits)** : ajouté `f44`–`f49` dans `sources.yaml`. À l'étape 1, les deux cas sont séparés : licence numérique (texte exact de `f7`) et clé de produit de 25 caractères (demandée à l'installation, à retrouver avant d'effacer : emballage, étiquette, e-mail ou certificat d'authenticité, conformément aux sources `A` et `d4935934439c115e.txt` — « facture » n'étant pas cité dans les pages lues, j'ai suivi les termes exacts des sources et conservé `TODO(vérifier)` si elle est perdue). Distinction systématique entre « clé de produit » et « clé USB » dans tout le texte. Ajout du doute visible « Licence 32 bits valide en 64 bits ? TODO(vérifier). ».
- **Point 6 (majeur — case options recommandées)** : ajouté la consigne demandée (« Si l'outil propose les options recommandées pour ce PC, décoche-les (TODO(vérifier): libellé exact de la case) »), sans renvoi de source.
- **Point 7 (majeur — compte administrateur et bouton de la page P)** : remplacé « lance-le en administrateur » par « avec un compte administrateur » (`f28`, `P:147`), et nommé le bouton **Télécharger** (`f43`, `P:87`) ainsi que **Télécharger l’outil maintenant** (`f28`, `P:147`).
- **Point 8 (majeur — Historique des fichiers et renvoi Sauvegarde Windows)** : précisé que l'Historique des fichiers utilise aussi un disque externe (`f17`, en conservant la nuance « utilise » plutôt qu'exclusivement, car la source mentionne aussi un emplacement réseau) et couvre Documents, Images, Vidéos et Bureau (`f20`), le reste (Téléchargements…) étant à copier à la main. Retiré le renvoi `[^microsoft-sauvegarde-windows]` qui ne portait que sur l'application Sauvegarde Windows (cloud) ; l'obligation de sauvegarder sur disque externe ou clé USB s'appuie désormais sur `f50` (`microsoft-reinstaller-support`).
- **Point 9 (majeur — ordre au démarrage, démarrage sécurisé, libellé Installer Windows)** : réordonné l'étape 5 dans l'ordre chronologique (brancher chargeur et clé USB, redémarrer, menu de démarrage, choisir la clé USB avec indication « USB » ou marque en `TODO(vérifier)` faute de source, démarrage sécurisé défini comme « protection au démarrage » et réactivé après, puis seulement l'arrêt complet **Démarrer → Marche/Arrêt** (alimentation) **→ Arrêter** si l'ancien Windows repart — note : `P:216` parle de « bouton d'alimentation », j'ai ajouté « alimentation » entre parenthèses pour rester fidèle à la source tout en donnant le libellé **Marche/Arrêt**). Ajouté `TODO(vérifier): libellé exact` sur **Installer Windows**.
- **Point 10 (majeur — restaurer, pilotes 64 bits vieux PC, 22H2)** : ajouté la restauration par copie manuelle ou **Restaurer** dans l'Historique des fichiers (`f21`), la recherche des pilotes 64 bits sur le site du fabricant pour un vieux PC (`f40`, `f42`), et un renvoi à la leçon précédente (« Si ton PC n'est pas prêt ») pour vérifier 22H2, aucune page lue ne confirmant explicitement que l'outil de création de supports installe 22H2.
- **Point 11 (majeur — À propos et langue d'affichage)** : remplacé le Panneau de configuration par **Paramètres → Système → À propos** (ligne **Édition**, `f51` et leçon `pc-pret`), et précisé « langue d'affichage » pour **Heure et langue** (`f26`).
- **Point 12 (majeur — encadrés `<Erreur>`)** : ajouté deux encadrés `<Erreur>` avant `<Exemple>` pour la mauvaise édition (`0xC004F212`, `f13`, `f48`) et l'activation refusée (`0x803F7001` ou réseau, `f10`, `f14`, `f16`, `f49`).
- **Points 13 à 19 (mineurs)** : supprimé le remappage mémoire par le BIOS tout en gardant « plafonne à 4 Go de RAM (moins en pratique) » (`f3`, `f4`) ; précisé dès l'introduction que tout `C:` (programmes compris) est effacé (`f1`) ; supprimé « vierge » au profit de « 8 Go minimum… son contenu sera effacé, son propriétaire la vide avant » (`f25`, `f31`) ; précisé que GitHub Discussions est facultatif et demande un compte GitHub ; levé toute ambiguïté clé USB / disque externe et listé explicitement les 6 étapes à ordonner dans le mini-exercice ; ajouté le chargeur du portable et la durée en `TODO(vérifier)` ; gardé « Mise à jour & sécurité » (`f5`, `A:394`) et retiré le TODO « & ou et ».
- **Point 20 (longueur)** : resserré la rédaction en phrases courtes pour viser le plafond bloquant de 800 mots (le pilote mesurera le nombre exact de mots et la longueur des phrases) tout en conservant en priorité les étapes qui protègent les fichiers et la licence.

### Écarté
- **L'analogie du carrelage** : écartée lors du resserrement pour faire place aux ajouts obligatoires (étapes Disque 0, deux cas d'activation, pilote réseau, deux encadrés `<Erreur>`) tout en visant la limite de 800 mots.
- **Le mot « facture » pour retrouver une clé de produit** : non présent dans les pages Microsoft lues (`A` et `d4935934439c115e.txt` citent emballage, étiquette, e-mail de confirmation et certificat d'authenticité) ; j'ai donc suivi les sources exactes (règle : la source prime sur l'exemple du relecteur).
- **La mention que la réinstallation installe déjà Windows 10 22H2** : la page `P` associe explicitement « Version 22H2 » à l'Assistant de mise à jour (`P:77-79`), pas à la section de création de support (`P:83-87`) ; renvoyé à la vérification de la leçon précédente.

### Doutes
- **Budget de 800 mots et découpage éventuel de la notion** : malgré le resserrement, cette leçon concentre beaucoup de procédures critiques (vérification de licence, sauvegarde, création de clé USB, démarrage BIOS/UEFI, suppression des partitions Disque 0, pilotes, restauration, erreurs d'activation) ; je ne peux pas mesurer le nombre exact de mots (le pilote vérifiera). Si le mainteneur juge la leçon encore trop dense ou si le plafond de 800 mots est franchi, il conviendrait de la couper en deux leçons : (1) *Préparer le passage en 64 bits* (pourquoi tout s'efface, licence numérique vs clé de produit, sauvegarde + pilote réseau, création de la clé USB hors forfait) et (2) *Réinstaller Windows 10 en 64 bits et restaurer* (débrancher la sauvegarde, démarrage BIOS/UEFI, écrans d'installation et Disque 0, vérifications, pilotes, restauration et erreurs d'activation).
- **`TODO(vérifier)` laissés visibles dans la leçon faute de source lue** : (1) comment retrouver une clé de produit perdue si l'on n'a plus emballage/étiquette/e-mail/COA ; (2) si une licence Windows 10 32 bits active bien une installation 64 bits ; (3) libellé exact de la case « options recommandées pour ce PC » dans l'outil ; (4) durée indicative de l'installation ; (5) comment la clé USB apparaît dans le menu de démarrage (varie selon le PC) ; (6) libellés exacts des écrans d'installation et de choix des partitions sous Windows 10 (la page `R` décrit les écrans de Windows 11 et `P` dit « Installer Windows »).

### Table des affirmations (relecture-1)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La formation exige 64 bits. » | règle de la formation |
| « En 32 bits, Windows plafonne à 4 Go de RAM (moins en pratique) » | f3, f4 (`microsoft-limites-memoire`) |
| « Passer en 64 bits efface tout C: (programmes compris) et oblige à tout réinstaller » | f1 (`microsoft-faq-32-64-bits`) |
| « Ouvre Démarrer → Paramètres → Mise à jour & sécurité → Activation. » | f5 (`microsoft-activer-windows`) |
| « Il faut une licence numérique (liée au PC) ou une clé de produit (25 caractères) » | f6 (`microsoft-activer-windows`) |
| « Licence numérique : cherche « Windows est activé avec une licence numérique liée à votre compte Microsoft ». » | f7 (`microsoft-activer-windows`) |
| « Tu réinstalles la même édition sans clé de produit, hors changement matériel majeur » | f9, f10 (`microsoft-activer-windows`), f15 (`microsoft-erreurs-activation`) |
| « Clé de produit : demandée à l'installation. » | f44 (`microsoft-activer-windows`) |
| « Retrouve-la avant : emballage, étiquette, e-mail ou certificat d'authenticité (sinon TODO(vérifier)) » | f45, f46 (`microsoft-activer-windows`), f47 (`microsoft-erreurs-activation`) + `TODO(vérifier)` |
| « Sinon, ne réinstalle pas et ne paie rien : autre PC ou GitHub Discussions (facultatif, compte GitHub requis). » | règle de la formation |
| « Licence 32 bits valide en 64 bits ? TODO(vérifier). » | `TODO(vérifier)` (absent des pages lues) |
| « Note Édition (Paramètres → Système → À propos) et la langue d'affichage (Heure et langue) » | f51 (`microsoft-reinstaller-support`) + libellé `pc-pret`, f26 (`microsoft-telecharger-windows10`) |
| « Copie tes fichiers sur un disque externe ou une clé USB empruntés » | f50 (`microsoft-reinstaller-support`) + règle de la formation (emprunt sans achat) |
| « L'Historique des fichiers utilise aussi un disque externe (Documents, Images, Vidéos, Bureau) ; copie le reste (Téléchargements…) à la main. » | f17, f20 (`microsoft-historique-fichiers`) + déduction directe de f20 |
| « Teste plusieurs copies et note tes logiciels. » | règle de sécurité de la formation |
| « Télécharge aussi le pilote réseau (wifi) sur le site du fabricant et mets-le sur ce disque. » | f42 (`microsoft-telecharger-windows10`) + règle de la formation (conserver sur la sauvegarde) |
| « Emprunte une clé USB (8 Go minimum) pour Windows : son contenu sera effacé, son propriétaire la vide avant. » | f25, f31 (`microsoft-telecharger-windows10`) + règle de la formation (emprunt et vidage) |
| « Le téléchargement fait plusieurs Go. Fais-le seulement avec une connexion qui n'utilise pas ton forfait… » | règle de la formation |
| « Le partage de connexion de ton téléphone utilise ton forfait. » | règle de la formation |
| « Au cybercafé, apporte ton PC ou utilise le leur (compte administrateur). » | règle de la formation + f28 |
| « Sur « Télécharger Windows 10 » (site officiel), clique sur Télécharger (ou Télécharger l’outil maintenant) avec un compte administrateur. » | f43, f28 (`microsoft-telecharger-windows10`) + règle de sécurité de la formation |
| « Choisis « Créer un support d’installation pour un autre PC » puis Suivant. » | f29 (`microsoft-telecharger-windows10`) |
| « Prends ta langue, « Windows 10 » (sauf Entreprise), 64 bits (x64) et Clé USB » | f26, f30, f31, f41 (`microsoft-telecharger-windows10`) |
| « Si l'outil propose les options recommandées pour ce PC, décoche-les (TODO(vérifier): libellé exact de la case). » | `TODO(vérifier)` (relecteurs, absent des pages lues) |
| « Débranche physiquement ton disque ou ta clé USB de sauvegarde avant d'installer, pour ne pas l'effacer. » | règle de sécurité de la formation |
| « Branche le chargeur (durée : TODO(vérifier)) et la clé USB, puis redémarre. » | règle de la formation (chargeur) + `TODO(vérifier)` (durée) + `P:211-213` (`microsoft-telecharger-windows10`) |
| « Ouvre le menu de démarrage (généralement F2, F12, Suppr ou Échap selon le fabricant). » | f33 (`microsoft-telecharger-windows10`) |
| « Choisis la clé USB (« USB » ou marque, TODO(vérifier)). » | `TODO(vérifier)` (varie selon le PC) |
| « Si elle manque, désactive temporairement le démarrage sécurisé (protection au démarrage) selon le fabricant, puis réactive-le après. » | f34 (`microsoft-telecharger-windows10`) |
| « Si l'ancien Windows repart : Démarrer → Marche/Arrêt (alimentation) → Arrêter » | f35 (`microsoft-telecharger-windows10`) |
| « Sur Installer Windows, choisis langue, heure, clavier, Suivant, puis Installer Windows (TODO(vérifier): libellé exact). » | f36 (`microsoft-telecharger-windows10`) + `TODO(vérifier)` |
| « Avec une licence numérique : « Je n’ai pas de clé de produit », puis ton édition sur Sélectionner une image » | f52 (`microsoft-reinstaller-support`), f13 (`microsoft-erreurs-activation`) |
| « Supprime chaque partition (zone du disque) du Disque 0, jamais d'autres disques (Disque 1…). » | f53 (`microsoft-reinstaller-support`) |
| « Choisis Espace non alloué du disque 0, Suivant, puis Installer (écrans Windows 10 pouvant différer, TODO(vérifier)). » | f54 (`microsoft-reinstaller-support`) + `TODO(vérifier)` |
| « Ne coupe pas le PC pendant les redémarrages » | f37 (`microsoft-telecharger-windows10`) |
| « Dans Paramètres → Système → À propos, vérifie « Système d’exploitation 64 bits, processeur x64 » (Type du système) » | f38, f39 (`microsoft-faq-32-64-bits`) + libellé vérifié dans `pc-pret` |
| « Hors forfait (mises à jour lourdes), vérifie l'activation et lance Windows Update (Rechercher des mises à jour). » | règle de la formation (hors forfait), f5, f10 (`microsoft-activer-windows`), f40 (`microsoft-telecharger-windows10`) |
| « Sans wifi, installe le pilote sauvegardé ou branche un câble. » | règle de la formation |
| « Vieux PC : pilotes 64 bits sur le site du fabricant » | f40, f42 (`microsoft-telecharger-windows10`) |
| « Rebranche ta sauvegarde, copie l'essentiel sur C: (ou Restaurer dans l'Historique des fichiers) et garde 40 Go libres. » | f21 (`microsoft-historique-fichiers`) + règle de la formation (40 Go libres) |
| « Réinstalle tes logiciels (site officiel). » | règle de sécurité de la formation |
| « Refais « Vérifier que ton PC est prêt » et vérifie 22H2 (leçon précédente). » | règle de la formation (enchaînement `pc-pret` et `pc-pas-pret`) |
| « Édition différente de ta licence. Dans Activation, clique sur Dépanner ou réinstalle la bonne édition » | f13, f48 (`microsoft-erreurs-activation`) |
| « Licence absente ou réseau bloqué. Vérifie Internet, pare-feu et compte Microsoft, ou clique sur Modifier la clé de produit » | f10 (`microsoft-activer-windows`), f14, f16, f49 (`microsoft-erreurs-activation`) |

## Correction 1 — 2026-11-26

### Décisions
- **Bloquant `copie-source` (`microsoft-activer-windows`, ligne 9 de `lecon.mdx`)** :
  - *Cause* : la citation complète de `f7` (« Windows est activé avec une licence numérique liée à votre compte Microsoft ») demandée au point 5 de la relecture-1 compte exactement 12 mots consécutifs identiques à la source, ce qui est interdit par la règle de reformulation.
  - *Changement* : reformulé la ligne 9 en `cherche « Windows est activé » et « licence numérique » (liée à ton compte Microsoft)`. Cette formulation garde les mots-clés exacts à repérer sur l'écran Activation (et correspond aux deux variantes visibles dans `pages/094a58812c8c7b70.txt`, lignes 420 et 451) tout en éliminant la recopie de 12 mots consécutifs.
- **Alerte `source-inutilisee` (`microsoft-sauvegarde-windows` dans `sources.yaml`)** :
  - *Cause* : la relecture-1 (point 8) avait demandé de ne pas citer `[^microsoft-sauvegarde-windows]` hors de l'application cloud Sauvegarde Windows ; le renvoi avait bien été retiré de `lecon.mdx`, mais la source et ses deux faits (`f22`, `f23`) étaient restés dans `sources.yaml`.
  - *Changement* : retiré la source `microsoft-sauvegarde-windows` et les faits `f22` et `f23` de `sources.yaml` (sans renuméroter les identifiants des autres faits). Cette suppression respecte la règle 10 : aucun point demandé par la fiche ou la relecture-1 ne dépend uniquement de cette page (la sauvegarde locale est prouvée par `f50`, `f17`, `f20` et `f21` ; la réinstallation de tous les programmes par `f1` ; le téléchargement sur le site officiel par la règle de sécurité de la formation). Toutes les questions 1 à 6 de `sources.yaml` restent couvertes par plusieurs faits.
- **Alertes `doute` et `contournement` du rapport précédent** :
  - *Cause* : elles proviennent de l'analyse des réflexions de la session précédente (`relecture-1`). Aucun doute sur une affirmation de la leçon n'est masqué : chaque point sans source lue reste visible en `TODO(vérifier)` dans `lecon.mdx` et listé ci-dessous.

### Écarté
- **Lever l'alerte `todo-verifier` en supprimant les 7 `TODO(vérifier)` de `lecon.mdx`** : écarté, car aucune page lue dans `pages/` ne prouve ces 7 points (vérification refaite sur `pages/094a58812c8c7b70.txt` ligne 595 et `pages/d4935934439c115e.txt` ligne 60 : pour retrouver une clé perdue, Microsoft renvoie vers un autre article « Trouver votre clé de produit Windows » qui n'est pas dans `pages/`). De plus, la relecture-1 interdit de lire de nouvelles pages pendant cette correction et demande explicitement ces `TODO(vérifier)` visibles :
  1. Que faire si la clé de produit est perdue hors emballage/étiquette/e-mail/COA (ligne 10, relecture-1 point 5).
  2. Validité d'une licence Windows 10 32 bits pour activer Windows 10 64 bits (ligne 12, relecture-1 point 5).
  3. Libellé exact de la case « options recommandées pour ce PC » (ligne 28, relecture-1 point 6).
  4. Durée indicative de l'installation (ligne 40, relecture-1 point 18).
  5. Intitulé de la clé USB dans le menu de démarrage (ligne 40, relecture-1 point 9).
  6. Libellé exact du bouton « Installer Windows » sous Windows 10 (ligne 42, relecture-1 point 9).
  7. Différences éventuelles des écrans Windows 10 par rapport à la page `R` qui décrit Windows 11 (ligne 44, relecture-1 point 2).
- **Citer `[^microsoft-sauvegarde-windows]` sur la phrase « Réinstalle tes logiciels (site officiel) »** : écarté, car `f23` concerne uniquement la restauration d'épingles depuis l'application cloud Sauvegarde Windows (relecture-1 point 8, règle 14).

### Doutes
- Les 7 `TODO(vérifier)` listés dans « Écarté » ci-dessus restent à lever lors d'une recherche ou vérification ultérieure avant le passage au statut `relu`.

### Mise à jour de la table des affirmations (Correction 1)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Licence numérique : cherche « Windows est activé » et « licence numérique » (liée à ton compte Microsoft). » | f7 (`microsoft-activer-windows`, reformulé) |


## Correction relecture-2 — 2026-11-26

### Décisions
- **Découpage de la notion (décision du mainteneur)** :
  - *Cause* : la leçon précédente couvrait à la fois la préparation et l'installation/restauration, ce qui imposait un style télégraphique illisible pour Awa afin de tenir sous 800 mots.
  - *Changement* : recentré `lecon.mdx` sur les étapes 1 à 4 avec le titre exact `<Notion id="passer-64-bits" titre="Préparer le passage de Windows 32 bits à 64 bits sans rien perdre">` : pourquoi passer en 64 bits et effacement de tout `C:`, vérification de l'activation (licence numérique, clé de produit, cas non activé) et relevé d'édition/langue, sauvegarde sur un support séparé (Historique des fichiers + copie manuelle + pilote réseau + liste des logiciels + seconde clé USB), création de la clé USB d'installation hors forfait, débranchement physique de la sauvegarde (`<Attention>`), et phrase de renvoi finale exacte vers « Installer Windows 64 bits et tout remettre en place ».
- **Sortie des étapes 5–6 et des deux `<Erreur>`, nettoyage de `sources.yaml`** :
  - *Changement* : retiré les étapes 5 et 6 et les deux encadrés `<Erreur>` de `lecon.mdx`, ainsi que les questions 5 et 6 et les 17 faits qui ne servaient plus qu'à `installer-64-bits` dans `sources.yaml` (listés ci-dessous pour les conserver). Toutes les 7 sources de `sources.yaml` restent utilisées dans `lecon.mdx` (aucune source inutilisée) et tous les `repond_a` restants ne pointent plus que vers les questions 1 à 4.
- **Réécriture en phrases complètes, niveau B1** :
  - *Cause* : les formulations elliptiques (« Licence 32 bits valide en 64 bits ? TODO(vérifier). », parenthèses empilées) empêchaient Awa de suivre seule.
  - *Changement* : réécrit toute la leçon en phrases courtes et complètes, sans points d'interrogation elliptiques ni parenthèses empilées, en visant les limites de 20 mots par phrase et 800 mots au total (mesurées par le pilote). Chaque `TODO(vérifier)` restant est placé dans une phrase claire qui explique ce qui reste à vérifier.
- **Adaptation de `<Exemple>` et `<MiniExercice>`** :
  - *Changement* : `<Exemple>` s'arrête désormais à la préparation terminée (clé USB prête et disque de sauvegarde débranché). `<MiniExercice>` ne porte plus que sur les 4 erreurs de préparation (activation ignorée, même clé USB pour sauvegarde et Windows, forfait mobile, disque externe branché) et l'ordre des 4 étapes de préparation, avec la formulation exacte demandée : « Windows 10 Professionnel 32 bits, sur un processeur x64 ».
- **Vérification de non-régression (relecture-1)** :
  - Tous les points de la relecture-1 qui concernent les étapes 1 à 4 ont été conservés : édition choisie à l'installation et non dans l'outil (entrée « Windows 10 » sauf Entreprise) ; téléchargement de plusieurs Go sans TODO, règle hors forfait + partage de connexion + cybercafé ; pilote réseau (défini comme « programme du wifi ») téléchargé avant d'effacer sur le site officiel du fabricant ; deux cas d'activation distincts et distinction systématique entre « clé de produit » et « clé USB » ; doute 32→64 bits visible ; case options recommandées avec TODO ; compte administrateur et boutons **Télécharger** / **Télécharger l’outil maintenant** ; Historique des fichiers sur disque externe (Documents, Images, Vidéos, Bureau) + reste à la main ; **Paramètres → Système → À propos** (Édition) et **Heure et langue** (langue d'affichage) ; « Mise à jour & sécurité » sans TODO ; pas de remappage BIOS ; effacement de tout `C:` programmes compris ; pas de mot « vierge » (contenu effacé, propriétaire la vide avant) ; GitHub Discussions facultatif avec compte GitHub.
  - *Correction de précision sur la source* : dans `pages/094a58812c8c7b70.txt` (lignes 412, 420 et 451), la licence numérique peut être liée ou non au compte Microsoft ; le texte indique donc « liée ou non au compte Microsoft », sans recopier 12 mots consécutifs de la source.

### Faits retirés de `sources.yaml` (pour la leçon suivante `installer-64-bits`)
- `f10` (`microsoft-activer-windows`) : ignorer la clé de produit avec « Je n’ai pas de clé de produit » pendant la réinstallation et réactivation automatique en ligne après l'installation (en se connectant au compte Microsoft si la licence y était liée).
- `f14` (`microsoft-erreurs-activation`) : code d'erreur `0x803F7001` (aucune licence Windows 10 valide trouvée sur l'appareil).
- `f16` (`microsoft-erreurs-activation`) : échec d'activation en ligne si pas connecté à Internet ou si le pare-feu bloque.
- `f21` (`microsoft-historique-fichiers`) : restaurer avec `Restaurer` ou `Restaurer sur...` dans l'Historique des fichiers.
- `f33` (`microsoft-telecharger-windows10`) : ouvrir le menu de démarrage ou le BIOS/UEFI (généralement F2, F12, Suppr ou Échap dès l'allumage selon le fabricant).
- `f34` (`microsoft-telecharger-windows10`) : désactiver temporairement le démarrage sécurisé dans le BIOS selon le fabricant si la clé USB n'apparaît pas.
- `f35` (`microsoft-telecharger-windows10`) : arrêt complet via le bouton d'alimentation puis `Arrêter` si l'ancien Windows redémarre aussitôt.
- `f36` (`microsoft-telecharger-windows10`) : page `Installer Windows` (langue, heure, clavier, `Suivant`, `Installer Windows`).
- `f37` (`microsoft-telecharger-windows10`) : durée de l'installation, redémarrages multiples et interdiction d'éteindre le PC.
- `f38` (`microsoft-faq-32-64-bits`) : ouvrir `Démarrer > Paramètres > Système > À propos de` après la réinstallation.
- `f39` (`microsoft-faq-32-64-bits`) : vérifier l'architecture en regard de `Type du système` sous `Spécifications de l'appareil`.
- `f40` (`microsoft-telecharger-windows10`) : vérifier les pilotes après l'installation via `Windows Update > Rechercher des mises à jour` et la page de support du fabricant.
- `f48` (`microsoft-erreurs-activation`) : erreur `0xC004F212` (mauvaise édition) et utilitaire `Dépanner` dans les paramètres d'activation.
- `f49` (`microsoft-erreurs-activation`) : erreur `0x803F7001` avec clé de produit valide et bouton `Modifier la clé de produit`.
- `f52` (`microsoft-reinstaller-support`) : écrans `Clé de produit` (« Je n’ai pas de clé de produit ») et `Sélectionner une image` (choix de l'édition correspondant à la licence).
- `f53` (`microsoft-reinstaller-support`) : suppression des partitions du `Disque 0` uniquement et avertissement de ne jamais modifier/supprimer les autres disques (`Disque 1`).
- `f54` (`microsoft-reinstaller-support`) : sélectionner `Espace non alloué du disque 0`, cliquer sur `Suivant`, puis sur `Installer` dans `Prêt pour l'installation`.
- *Questions retirées de `sources.yaml`* : question 5 (démarrage sur la clé USB et installation) et question 6 (vérification post-installation et restauration), désormais du ressort d'`installer-64-bits`.

### Écarté
- **Retirer les 3 `TODO(vérifier)` restants dans `lecon.mdx`** : écarté, car aucune page lue dans `pages/` ne les prouve : (1) comment retrouver une clé de produit perdue si l'on n'a plus emballage, coffret, e-mail ni certificat d'authenticité ; (2) si une licence Windows 10 32 bits active bien Windows 10 64 bits ; (3) libellé exact de la case des options recommandées pour ce PC dans l'outil de création de supports.
- **Retirer `f13` de `sources.yaml`** : écarté, car `f13` (`microsoft-erreurs-activation`) prouve directement que l'édition à installer est choisie pendant la réinstallation et qu'une mauvaise édition provoque une erreur d'activation, ce qui justifie de noter son édition dès l'étape 1 même si l'outil n'affiche que « Windows 10 » à l'étape 3.

### Doutes
- **Les 3 `TODO(vérifier)` visibles dans la leçon** restent à confirmer par une source officielle ou une vérification du pilote avant le statut `relu`.
- **Longueur exacte de la leçon et de chaque phrase** : je ne peux pas les mesurer directement ; le pilote vérifiera le respect du plafond de 800 mots et de 20 mots par phrase.

### Table des affirmations (relecture-2)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La formation exige un système 64 bits. » | règle de la formation |
| « En 32 bits, Windows plafonne à 4 Go de RAM, moins en pratique » | f3, f4 (`microsoft-limites-memoire`) |
| « Passer en 64 bits exige un processeur compatible et efface tout C:, programmes compris » | f1, f2 (`microsoft-faq-32-64-bits`) |
| « Ouvre Démarrer → Paramètres → Mise à jour & sécurité → Activation. » | f5 (`microsoft-activer-windows`) |
| « Il faut une licence numérique (liée au PC) ou une clé de produit de 25 caractères » | f6 (`microsoft-activer-windows`) |
| « Licence numérique : cherche « Windows est activé » avec « licence numérique », liée ou non au compte Microsoft. » | f7 (`microsoft-activer-windows`, et variantes lignes 412/420/451 de `pages/094a58812c8c7b70.txt`, reformulé) |
| « Tu réinstalles la même édition sans clé de produit, tant qu'aucune pièce majeure n'a changé » | f9 (`microsoft-activer-windows`), f15 (`microsoft-erreurs-activation`) |
| « Clé de produit : l'installation la demandera. » | f44 (`microsoft-activer-windows`) |
| « Retrouve-la avant d'effacer sur l'emballage, dans le coffret ou sur le certificat d'authenticité » | f45, f46 (`microsoft-activer-windows`) |
| « Elle figure aussi en général dans l'e-mail d'achat ou sous le PC » | f47 (`microsoft-erreurs-activation`) |
| « Si tu l'as perdue, la démarche reste à confirmer : TODO(vérifier) comment retrouver une clé de produit. » | `TODO(vérifier)` (absent des pages lues) |
| « Si Windows n'est pas activé, ne réinstalle pas et ne paie rien. » | règle de la formation |
| « Utilise un autre PC ou GitHub Discussions, option facultative avec compte GitHub. » | règle de la formation |
| « TODO(vérifier) : il reste à confirmer qu'une licence 32 bits active Windows 10 64 bits. » | `TODO(vérifier)` (absent des pages lues) |
| « Note la ligne Édition dans Paramètres → Système → À propos » | f51 (`microsoft-reinstaller-support`) |
| « Tu choisiras cette édition (Famille ou Professionnel) à l'installation, sinon Windows ne s'activera pas » | f11 (`microsoft-activer-windows`), f13 (`microsoft-erreurs-activation`) |
| « Note aussi ta langue d'affichage dans Heure et langue » | f26 (`microsoft-telecharger-windows10`) |
| « Copie tes fichiers sur un disque externe ou une clé USB empruntés » | f50 (`microsoft-reinstaller-support`) + règle de la formation (emprunt sans achat) |
| « L'Historique des fichiers utilise aussi un disque externe pour Documents, Images, Vidéos et Bureau » | f17, f20 (`microsoft-historique-fichiers`) |
| « Copie les autres dossiers (comme Téléchargements) à la main. » | déduction directe de f20 |
| « Ouvre plusieurs copies pour les tester, et note tes logiciels à réinstaller. » | règle de sécurité de la formation |
| « Télécharge le pilote réseau (programme du wifi) sur le site officiel du fabricant » | f42 (`microsoft-telecharger-windows10`) + règle de sécurité de la formation |
| « Garde-le sur ta sauvegarde pour dépanner le wifi après l'installation. » | règle de la formation |
| « Emprunte une autre clé USB (8 Go minimum) pour Windows : son contenu sera effacé » | f25, f31 (`microsoft-telecharger-windows10`) + règle de la formation (emprunt) |
| « Son propriétaire la vide avant. » | règle de la formation |
| « Le téléchargement pèse plusieurs Go. Fais-le avec une connexion qui n'utilise pas ton forfait… » | règle de la formation |
| « Le partage de connexion de ton téléphone utilise ton forfait. » | règle de la formation |
| « Au cybercafé, apporte ton PC, ou utilise le leur avec un compte administrateur. » | règle de la formation + f28 (`microsoft-telecharger-windows10`) |
| « Sur « Télécharger Windows 10 » (site officiel Microsoft), utilise un compte administrateur. » | règle de sécurité de la formation + f28 (`microsoft-telecharger-windows10`) |
| « Clique sur Télécharger (ou Télécharger l’outil maintenant) puis lance l'outil. » | f43, f28 (`microsoft-telecharger-windows10`) |
| « Choisis « Créer un support d’installation pour un autre PC » puis Suivant. » | f29 (`microsoft-telecharger-windows10`) |
| « Sélectionne ta langue, Windows 10 (toutes éditions sauf Entreprise), 64 bits (x64) et Clé USB » | f26, f41, f30, f31 (`microsoft-telecharger-windows10`) |
| « Vérifie que l'architecture reste en 64 bits (x64). Si l'outil propose les options recommandées pour ce PC, décoche-les. TODO(vérifier)… » | consigne relecteurs + `TODO(vérifier)` (absent des pages lues) |
| « Débranche physiquement ton disque externe ou ta clé USB de sauvegarde avant d'installer. » | règle de sécurité de la formation |
| « Ta clé est prête et ta sauvegarde débranchée ? Passe à la leçon « Installer Windows 64 bits et tout remettre en place ». » | règle de la formation (enchaînement imposé par le mainteneur) |

## Rédaction v3 — Claude, 30 novembre 2026 (format « leçon fournie »)

Réécriture complète (ancienne version archivée dans `versions/v1/`). 1 640 mots ; schéma `assets/passer-64-bits-schema.svg` (4 étapes et la suite).

### Décisions

- Structure : problème (Mariam, 32 bits sur processeur x64) → pourquoi le passage efface tout (f1) et ce qu'il apporte (f3, f4) → analogie des fondations d'une maison (et sa limite) → 4 étapes → 2 exemples (licence numérique ; clé de produit) → 1 erreur (clé USB effacée) → 2 mini-exercices.
- **Activation définie d'après Microsoft (f62)** : elle associe la licence au matériel ; elle ne prouve pas l'authenticité (ma première phrase « preuve que ta copie est authentique et payée » était fausse, corrigée avant relecture).
- **TODO levé** : clé perdue → contacter le fabricant ; Microsoft ne garde que les clés du Microsoft Store (f60, f61, page lue aujourd'hui).
- **Taille du téléchargement** : plus de chiffre ni de TODO (aucune page Microsoft ne la donne) ; la leçon dit « lourd : c'est Windows en entier » et s'appuie sur f24 (frais possibles), comme demandé par l'expert pour `pc-pas-pret`.
- Pilote réseau : f42 (site du fabricant) ; « au cas où le wifi ne marche pas » est une précaution de la formation.
- Débrancher la sauvegarde : règle de la formation, avec la raison (un disque branché apparaît dans la liste).
- Libellé du Panneau de configuration pour l'Historique des fichiers : décrit sans le recopier (le contrôle de copie bloquait 12 mots identiques).

### Doutes (TODO restants)

1. Une licence de Windows 10 32 bits active-t-elle Windows 10 64 bits ? Seules des réponses de forums Microsoft (non officielles) le disent ; la leçon cite ce que la page « Télécharger Windows 10 » dit de la réinstallation (f12).
2. Libellé exact de la case des options recommandées dans l'outil de création de supports.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « reformater le disque et installer Windows 64 bits… réinstaller tout le reste » | f1 |
| « Un Windows 10 en 32 bits ne peut pas utiliser plus de 4 Go… en perd même une partie » | f3, f4 |
| « L'activation associe ta licence au matériel de ton PC » | f62 |
| « Démarrer… Mise à jour & sécurité, Activation » | f5 |
| « licence numérique, ou une clé de produit de 25 caractères » | f6 |
| « réinstaller la même édition sur ce PC sans saisir de clé » | f9 |
| « tant que tu ne changes pas de pièce importante, comme la carte mère » | f15 |
| « ajoute-le sur cette page… liée à ton compte » | f7, f8 |
| « l'installation te la demandera » | f44 |
| « autocollant sous le PC, emballage, e-mail d'achat » | f47 |
| « contacter le fabricant… boutique en ligne » | f60, f61 |
| « une réinstallation de Windows 10 sur un PC déjà activé s'active seule » | f12 |
| Si Windows n'est pas activé : ne rien acheter, autre ordinateur, GitHub Discussions facultatif | règle de la formation (AGENTS.md § 4, § 6) |
| « sous « Spécifications Windows », ligne « Édition » » | f51 |
| « si la licence ne correspond pas à l'édition, Windows ne s'active pas » | f11 |
| « Note aussi ta langue… choisir la même » | f26 |
| « disque externe ou clé USB » | f50 |
| Historique des fichiers : lecteur externe, Panneau de configuration, Documents, Images, Vidéos, Bureau | f17, f18, f20 |
| « consulter le site du fabricant du PC pour ses pilotes » | f42 |
| « clé USB vierge d'au moins 8 Go : tout son contenu sera supprimé » | f25, f31 |
| « La connexion à Internet peut te coûter des frais » | f24 |
| « compte administrateur » | f28 |
| Écrans de l'outil (contrat, « Créer un support… », langue / édition / architecture, « Windows 10 » toutes éditions, Clé USB) | f29, f30, f41, f31 |
| « Débranche ta sauvegarde » et sa raison | règle de la formation |

### Corrections après la relecture 3 (expert), 30 novembre 2026

Voir `audits/relecture-3-expert.md`. Nouvelles sources : `vscode-requirements`, `microsoft-pilotes-manuel` (f63-f68).
