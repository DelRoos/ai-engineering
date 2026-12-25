# Relecture expert (étape 8) — 0.0/mettre-a-jour-systeme

Relecteur : sous-agent `relecteur-expert`, 1er décembre 2026.
Bases : `audits/tableau-faits.md`, pages sources (`pages/c218a006fb132d06.txt`, `6d0c8ed6ebeb2319.txt`, `e2428b8ae98c9229.txt`, `470bf172bce882d5.txt`), `../releves-1-decembre-2026.md`, journaux bruts `C:\tmp\releve-apt-*.txt`, `outils/contenu.py`, recherches web du 1er décembre 2026.

Bilan : 0 bloquant, 9 majeurs, 12 mineurs.

Le tableau des faits est fidèle dans l'ensemble : les 25 phrases sourcées disent ce que disent les citations (Apple, Canonical, Microsoft). Les relevés de la leçon (étoiles de sudo-rs, 62 lignes `Get`, 35,7 Mo, 167 paquets, 136 Mo, `Abort.`, 7 min à 322 kB/s, tailles du budget) concordent avec le fichier des relevés et les journaux bruts, sauf la réserve du majeur 4. Le comportement de sudo-rs dans 26.04 (étoiles par défaut, `pwfeedback`) est confirmé par le web (Ubuntu Discourse, « Sudo-rs enables pwfeedback by default for Resolute Raccoon » ; OMG! Ubuntu, février 2026). `resolute` est bien le nom de code de 26.04 (Resolute Raccoon).

## Bloquant

Aucun.

## Majeur

- [majeur] lecon.mdx:169 (À retenir) — « Il demande ton mot de passe, et rien ne s'affiche quand tu le tapes. » contredit la ligne 50 et le relevé : dans Ubuntu 26.04.1 (sudo-rs), une étoile s'affiche par caractère (`C:\tmp\releve-apt-update.txt` : `[sudo: authenticate] Password: ************`). Awa verra des étoiles juste après avoir lu « rien ne s'affiche ». — Correction : « Il demande ton mot de passe, qui reste caché : selon la version, tu vois des étoiles ou rien du tout. »

- [majeur] lecon.mdx:46 et 169 — « Tu restes toi-même, et seule cette commande reçoit ces pouvoirs » / « sudo prête les droits d'administrateur à une seule commande ». La source met en garde contre exactement cette lecture : « sudo may only run one command at a time, but that command could itself run many others. Treat any new use of sudo as being just as dangerous as logging in as root. » (`e2428b8ae98c9229.txt`, l. 1286). Une commande sous sudo peut lancer un script entier. — Correction : garder « une seule commande à la fois », ajouter « mais cette commande peut en lancer d'autres, avec les mêmes pouvoirs[^ubuntu-ligne-commande-doc] ». Ajouter le fait au `sources.yaml`.

- [majeur] lecon.mdx:15-17 — « Au chapitre 1, la leçon « Si ton PC n'est pas prêt » t'a fait passer par Windows Update » puis « Sous Windows, tu n'as donc rien de nouveau à faire ». Faux pour une partie des apprenants : au chapitre 1 (`cours/01-ton-pc-est-il-pret.mdx`, l. 110), seule une build sous 19041 renvoie à cette leçon ; un PC déjà « prêt » (Kofi, Moussa) ne l'a pas suivie, la mise à jour y est seulement « conseillée » (l. 231). — Correction : « Au chapitre 1, la leçon « Si ton PC n'est pas prêt » t'a montré Windows Update. Si tu ne l'as pas suivie, ou si c'était il y a plus d'un mois, ouvre Windows Update et clique sur « Rechercher des mises à jour ». »

- [majeur] lecon.mdx:56 et 69 — Exemple 1 : « Awa lance `sudo apt update` dans une Ubuntu 26.04.1 toute neuve » et « une seconde commande, juste après une première, n'affichait que des lignes `Hit`, puis `167 packages can be upgraded` ». Les journaux bruts ne montrent pas cette scène : `releve-apt-update-get.txt` (les 62 `Get`, 35,7 Mo) a été écrit à 04:25, après l'`apt upgrade` (04:20), avec un index vidé, et se termine par « All packages are up to date. » ; la sortie `Hit` + 167 (`releve-apt-update.txt`) date de 04:08, avant l'upgrade, et aucun journal du premier `apt update` réel n'est gardé. La taille de 35,7 Mo reste valable pour un index vide, mais « toute neuve, puis une seconde juste après » est une reconstitution. Risque concret : sur une vraie Ubuntu neuve, la dernière ligne du premier `apt update` annonce les paquets à mettre à jour ; la leçon ne la montre pas. — Correction : écrire « Voici la sortie d'un `apt update` avec une liste vide (relevé le 1er décembre 2026) », montrer la dernière ligne d'une Ubuntu neuve (du type `167 packages can be upgraded.`) et expliquer qu'elle annonce le travail d'`apt upgrade`. Noter dans `../releves-1-decembre-2026.md` que la capture `Get` a été faite après l'upgrade, index vidé.

- [majeur] lecon.mdx:109 — deux `TODO(vérifier)` dans le texte de l'apprenante (paquet WSL de 368 Mo ; taille des extensions). `outils/contenu.py` les signale ; ils interdisent le statut « relu ». — Correction : relever les deux points (installer WSL sur un Windows 10 sans WSL, ou lire la doc de `wsl --install` et `--web-download` ; mesurer les dossiers d'extensions côté Windows et `~/.vscode-server/extensions` après installation des extensions WSL et Python), ou retirer les phrases et garder les doutes dans le journal.

- [majeur] lecon.mdx:111 — « Git vient avec les outils d'Apple, dont la taille reste à relever » : c'est un `TODO` non marqué, dans le texte apprenant. Les Command Line Tools d'Apple sont un téléchargement lourd pour un forfait de 2 Go (ordre de grandeur non vérifié ici). — Correction : relever la taille, ou écrire `TODO(vérifier): taille des Command Line Tools` et le lister au journal ; au minimum, dire que ce téléchargement se fait aussi sur Wi-Fi.

- [majeur] lecon.mdx:95-113 — Le budget « du chapitre » oublie le plus gros téléchargement que la leçon elle-même demande : la mise à jour de macOS (l. 21) et, sous Windows, Windows Update (l. 15). Une mise à jour de macOS peut peser plusieurs Go. Awa ou Salif lisent ce tableau pour choisir leur connexion : il trompe par omission. — Correction : ajouter une ligne « Mise à jour de macOS ou de Windows | variable, souvent plus de 1 Go (relevé ou TODO(vérifier)) | Cette leçon ».

- [majeur] lecon.mdx:15 et 113 — « Garde le réglage « connexion limitée » sur le partage de connexion » et « Sous Windows, garde ta connexion limitée ». Ce réglage freine Windows Update, mais ne limite ni `apt` dans WSL, ni `wsl --install`, ni le navigateur qui télécharge VS Code. Placé dans le paragraphe du budget, il laisse croire à une protection du forfait. — Correction : « La connexion limitée freine Windows Update, pas apt ni tes autres téléchargements : pour eux, la seule protection est de les lancer sur Wi-Fi. » (À sourcer côté Microsoft si on garde la première moitié.)

- [majeur] lecon.mdx (ensemble) — Longueur et cas d'échec. (a) 2 354 mots hors blocs de code, au-dessus des 1 200 à 2 000 du guide (§ 1.4) ; l'Exemple 3 (l. 89-93) répète presque mot pour mot le paragraphe l. 25, et la partie Windows reprend le chapitre 1. (b) Seulement 2 `<Erreur>` (alerte de `contenu.py` : 3 attendues), et il manque le cas le plus probable pour Awa sur une connexion mobile instable : coupure réseau pendant `apt update` ou `apt upgrade` (message du type « Temporary failure resolving archive.ubuntu.com », ou « 404 Not Found » puis « Unable to fetch some archives, maybe run apt-get update » quand l'index est vieux). (c) L'Erreur 2 (l. 135) décrit un symptôme abstrait (« propose une version plus ancienne ») au lieu des messages réels (`E: Unable to locate package …` sur un index vide, `404` sur un index vieux). — Correction : supprimer l'Exemple 3 (la l. 25 suffit) et raccourcir l. 15-17 ; ajouter une `<Erreur>` « Le téléchargement s'arrête » avec un message relevé (couper le réseau pendant `apt update` dans WSL le produit) et la conduite : relancer la même commande, apt reprend ce qui manque ; donner à l'Erreur 2 les messages réels relevés.

## Mineur

- [mineur] lecon.mdx:21 — Le chemin « Réglages Système > Général > Mise à jour logicielle » n'existe que sur les macOS récents. Sur les Mac anciens que la leçon vise (Salif, l. 91), c'est « Préférences Système ». La source propose aussi Spotlight (rechercher « Mise à jour de logiciels »), qui marche partout, et prévient : « Si votre ancien Mac ne dispose pas de Mise à jour de logiciels, utilisez d'autres moyens » (`c218a006fb132d06.txt`). — Correction : donner d'abord Spotlight[^apple-maj-macos], puis le chemin ; l'ancien chemin à sourcer ou en `TODO(vérifier)`.

- [mineur] lecon.mdx:19, 21, 25, 91 — Le même outil s'appelle « Mise à jour de logiciels » et « Mise à jour logicielle ». La page Apple emploie les deux, mais Awa croira à deux réglages. — Correction : un seul nom, avec une phrase « le bouton peut s'appeler Mise à jour logicielle ».

- [mineur] lecon.mdx:78-83 — Le bloc « Summary » a été coupé au milieu sans `…` : la sortie réelle contient, entre `Upgrading:` et `Download size:`, la ligne `125 standard LTS security updates` (`C:\tmp\releve-apt-upgrade-n.txt`). C'est en plus le meilleur argument concret de la partie « Pourquoi » : 125 des 167 mises à jour étaient des correctifs de sécurité. — Correction : rétablir la ligne et l'exploiter (« sur 167 paquets, 125 étaient des correctifs de sécurité (relevé) »).

- [mineur] lecon.mdx:34 — L'explication d'`apt upgrade` (« compare cette liste aux logiciels installés… télécharge et installe ») n'a ni renvoi ni mention « relevé ». — Correction : renvoi `[^ubuntu-apt]` (f11) et renvoi à l'Exemple 2.

- [mineur] lecon.mdx:34 et 36 — Pronom incohérent : « `sudo apt upgrade` … Il télécharge » puis « la commande `upgrade` … elle ne voit pas ». — Correction : « elle » partout (la commande).

- [mineur] lecon.mdx:31 — « liste les paquets disponibles sur les serveurs d'Ubuntu » : la source dit « from the repositories defined in the /etc/apt/sources.list.d directory », ce qui inclut les sources ajoutées (PPA) dont parle la l. 52. — Correction : « sur les serveurs d'Ubuntu, et sur les autres sources que tu aurais ajoutées ».

- [mineur] lecon.mdx:48 — « Il le garde ensuite en mémoire » : sudo ne garde pas le mot de passe, il retient que tu t'es identifiée. La source simplifie ainsi, mais pour une débutante « garder le mot de passe » peut inquiéter. Avec sudo-rs, ce souvenir vaut pour un terminal : un nouvel onglet redemande. — Correction : « Il se souvient ensuite, un moment, que tu l'as donné : 15 minutes par défaut. » (15 min pour sudo-rs : non vérifié, voir fin.)

- [mineur] lecon.mdx:52 — « PPA » n'est pas défini et manque dans `docs/glossaire.md`. — Correction : « un PPA (*Personal Package Archive*, une source de paquets tenue par une personne ou un projet) » et une entrée au glossaire.

- [mineur] lecon.mdx:69 — « `resolute` est le nom de code d'Ubuntu 26.04 » : vrai, mais sans renvoi. La leçon `installer-python` cite `packages.ubuntu.com/resolute`. — Correction : même renvoi, ou relevé de `/etc/os-release`.

- [mineur] lecon.mdx:56 et 75 — Exemple 1 avec Awa, Exemple 2 « Moussa lance ensuite » sur la même machine : on change de personnage au milieu d'une même séquence. — Correction : un seul personnage pour les exemples 1 et 2.

- [mineur] lecon.mdx:156-160 — « Explique en deux phrases », la solution en compte quatre. — Correction : « en quelques phrases », ou une solution en deux phrases (on peut y ajouter que la commande pourra ensuite installer n'importe quoi, cf. majeur 2).

- [mineur] assets/mettre-a-jour-systeme-schema.svg et lecon.mdx:40 — Le texte alternatif dit « À gauche, les serveurs d'Ubuntu » ; dans le SVG ils sont en haut, au centre (le `<desc>` dit bien « En haut »). Il parle aussi de versions « choisies d'après l'index », mais aucune flèche ne relie l'index à `upgrade`. Les espaces en tête des `<text>` (« la liste fraîche arrive ») sont écrasés par SVG. — Correction : « En haut » dans le texte alternatif ; ajouter une flèche pointillée Index → Logiciels installés (« compare ») ou retirer la mention ; décaler les sous-lignes avec `x` plutôt qu'avec des espaces.

## Vérifications faites

- `python outils/contenu.py …/lecon.mdx` : les bloquants de front matter et de sections sont attendus pour un fragment `<Notion>` non assemblé ; alertes réelles : 2 `<Erreur>`, 9 phrases de plus de 20 mots (l. 15, 52, 56, 69, 75, 111, 119…), 2 `TODO(vérifier)`.
- Glossaire : « paquet » existe (le tableau des faits signale « paquets » à cause du pluriel) ; « index des paquets », « apt », « sudo », « superutilisateur » existent ; « PPA » manque.
- Calculs : 418 + 36 + 136 + 2,6 + 289 + 245 = 1 127 Mo, soit environ 1,1 Go : juste. 418 Mo à 100 Ko/s = 70 min : « plus d'une heure » juste.
- Cohérence avec les leçons sœurs : 418 Mo, 136 Mo, 167 paquets (`wsl`), 2,6 Mo pour venv (`installer-python`), 289/294/585 Mo (`installer-vscode`) : concordants.
- Licences : paraphrases courtes de pages Apple (tous droits réservés), Canonical (CC BY-SA 3.0) et Microsoft (CC BY 4.0) ; pas de recopie.
- Sécurité : aucune commande dangereuse ; règle « avec sudo, seulement le cours ou une doc officielle » présente ; voir majeur 2.

## Faits non vérifiés

- Durée de mémoire de sudo-rs (15 minutes par défaut) dans Ubuntu 26.04 : la source est le tutoriel Ubuntu, écrit pour l'ancien sudo ; la recherche web n'a pas trouvé la valeur par défaut de sudo-rs.
- `wsl --install` télécharge-t-il le paquet WSL (368 Mo) sur un Windows 10 sans WSL, et d'où (Store ou GitHub) ?
- Taille des Command Line Tools d'Apple (Git sur Mac), d'une mise à jour de macOS, et des extensions WSL et Python de VS Code.
- VS Code 1.148, Python 3.14.10 pour macOS, paquet WSL 3.0.5 et leurs tailles : seulement le fichier des relevés, aucun journal brut des en-têtes HTTP consulté.
- Lignes `Get:1`, `Get:2`, `Get:25` : concordantes avec `C:\tmp\releve-apt-update-get.txt`, mais capturées après l'upgrade (voir majeur 4).
- Hors leçon, à signaler au mainteneur : AGENTS.md § 4.2 dit que Windows 10 22H2 « reçoit encore des correctifs ». La presse (Help Net Security, BleepingComputer, juin 2026) indique que les correctifs gratuits de Windows 10 passent par le programme ESU, prolongé jusqu'au 12 octobre 2027, avec inscription. Un Windows 10 non inscrit n'en reçoit plus : « système à jour = correctifs de sécurité » (l. 9) est à nuancer pour Windows 10, ici ou au chapitre 1. Non vérifié sur la page de Microsoft.

Sources web consultées le 1er décembre 2026 :
- https://discourse.ubuntu.com/t/sudo-rs-enables-pwfeedback-by-default-for-resolute-raccoon/77712
- https://www.omgubuntu.co.uk/2026/02/ubuntu-26-04-sudo-password-asterisks
- https://www.helpnetsecurity.com/2026/06/26/microsoft-windows-10-free-security-updates-esu-program/
- https://bleepingcomputer.com/news/microsoft/microsoft-quietly-extends-free-windows-10-esu-support-to-october-2027
