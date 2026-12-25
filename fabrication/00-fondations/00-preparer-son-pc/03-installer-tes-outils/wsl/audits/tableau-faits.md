# Tableau des faits — wsl

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Ton Windows doit avoir le build 19041 ou plus. | `ms-wsl-install` | f1 | Vous devez exécuter Windows 10 version 2004 et ultérieure (build 19041 et ultérieure) ou Windows 11 pour utiliser les commandes ci-dessous. | 60% |
| | |  | f9 | Vous pouvez ouvrir directement votre distribution Linux en accédant au menu Démarrer de Windows et en tapant le nom de vos distributions installées. Par exemple : « Ubuntu ». Cela ouvre Ubuntu dans sa propre fenêtre de … | 20% |
| 2 | Ton processeur doit être assez récent : un Intel Core 2 Duo, par exemple, ne peut pas faire tourner WSL 2. | `ms-wsl-depannage` | f20 | Older CPUs (such as the Intel Core 2 Duo) will not be able to run WSL2, even if the Virtual Machine Platform is successfully installed. | 62% |
| | |  | f19 | Please make sure that virtualization is enabled inside of your computer's BIOS. The instructions on how to do this will vary from computer to computer, and will most likely be under CPU related options. | 0% |
| 3 | Fais un clic droit sur « Windows PowerShell », puis choisis « Exécuter en tant qu'administrateur ». | `ms-wsl-install` | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 70% |
| | |  | f1 | Vous devez exécuter Windows 10 version 2004 et ultérieure (build 19041 et ultérieure) ou Windows 11 pour utiliser les commandes ci-dessous. | 20% |
| 4 | Cette commande active des fonctions de Windows lui-même. | `ms-wsl-install` | f3 | Cette commande active les fonctionnalités nécessaires pour exécuter WSL et installer la distribution Ubuntu de Linux. | 33% |
| | |  | f1 | Vous devez exécuter Windows 10 version 2004 et ultérieure (build 19041 et ultérieure) ou Windows 11 pour utiliser les commandes ci-dessous. | 17% |
| 5 | Dans cette fenêtre, tape : Cette commande active ce qu'il faut pour WSL et installe Ubuntu. | `ms-wsl-install` | f3 | Cette commande active les fonctionnalités nécessaires pour exécuter WSL et installer la distribution Ubuntu de Linux. | 56% |
| | |  | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 33% |
| 6 | Elle utilise WSL 2 par défaut. | `ms-wsl-install` | f8 | Les nouvelles installations Linux, installées à l’aide de la wsl --install commande, sont définies sur WSL 2 par défaut. | 67% |
| | |  | f10 | Si vous avez ouvert une ligne de commande WSL dans une fenêtre PowerShell et que vous souhaitez quitter, entrez la commande : exit. | 67% |
| 7 | ### Étape 2 : redémarrer Quand la commande a fini, redémarre ton PC. | `ms-wsl-install` | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 33% |
| | |  | f3 | Cette commande active les fonctionnalités nécessaires pour exécuter WSL et installer la distribution Ubuntu de Linux. | 17% |
| 8 | ### Étape 3 : ton compte Linux Au premier lancement, une console s'ouvre et te demande d'attendre : Ubuntu décompresse ses fichiers. | `ms-wsl-install` | f4 | La première fois que vous lancez une distribution Linux nouvellement installée, une fenêtre de console s’ouvre et vous êtes invité à attendre que les fichiers soient décompressés et stockés sur votre ordinateur. Tous le… | 67% |
| | |  | f9 | Vous pouvez ouvrir directement votre distribution Linux en accédant au menu Démarrer de Windows et en tapant le nom de vos distributions installées. Par exemple : « Ubuntu ». Cela ouvre Ubuntu dans sa propre fenêtre de … | 33% |
| 9 | Si elle ne s'ouvre pas seule, ouvre le menu Démarrer et tape « Ubuntu ». | `ms-wsl-install` | f9 | Vous pouvez ouvrir directement votre distribution Linux en accédant au menu Démarrer de Windows et en tapant le nom de vos distributions installées. Par exemple : « Ubuntu ». Cela ouvre Ubuntu dans sa propre fenêtre de … | 71% |
| | |  | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 29% |
| 10 | Voici ce qu'affichait Ubuntu 26.04.1 le 1er décembre 2026 : Ubuntu te demande de créer un compte : un nom d'utilisateur et un mot de passe. | `ms-wsl-environnement` | f11 | Il vous sera demandé de créer un nom d’utilisateur et un mot de passe pour votre distribution Linux. | 54% |
| | |  | f12 | Ce nom d’utilisateur et ce mot de passe sont propres à chaque distribution Linux distincte que vous installez et n’ont aucune incidence sur votre nom d’utilisateur Windows. | 38% |
| 11 | Ce compte n'a aucun lien avec ton compte Windows. | `ms-wsl-environnement` | f12 | Ce nom d’utilisateur et ce mot de passe sont propres à chaque distribution Linux distincte que vous installez et n’ont aucune incidence sur votre nom d’utilisateur Windows. | 80% |
| | |  | f14 | Ce compte sera considéré comme le compte administrateur Linux et pourra exécuter des commandes d’administration sudo (Super User Do). | 20% |
| 12 | Ici, rien ne s'affiche pendant que tu tapes : c'est la saisie à l'aveugle, et c'est normal. | `ms-wsl-environnement` | f13 | Notez que rien ne s’affiche à l’écran quand vous entrez le mot de passe. Cela s’appelle la saisie à l’aveugle. Vous ne verrez pas ce que vous tapez, ce qui est tout à fait normal. | 67% |
| | |  | f11 | Il vous sera demandé de créer un nom d’utilisateur et un mot de passe pour votre distribution Linux. | 0% |
| 13 | Tu le taperas à chaque , car ce compte est l'administrateur d'Ubuntu. | `ms-wsl-environnement` | f12 | Ce nom d’utilisateur et ce mot de passe sont propres à chaque distribution Linux distincte que vous installez et n’ont aucune incidence sur votre nom d’utilisateur Windows. | 33% |
| | |  | f14 | Ce compte sera considéré comme le compte administrateur Linux et pourra exécuter des commandes d’administration sudo (Super User Do). | 33% |
| 14 | ### Étape 4 : mettre Ubuntu à jour tout de suite Windows ne met pas Ubuntu à jour à ta place. | `ms-wsl-environnement` | f16 | Windows ne met pas automatiquement à jour ou à niveau vos distributions Linux. | 44% |
| | |  | f11 | Il vous sera demandé de créer un nom d’utilisateur et un mot de passe pour votre distribution Linux. | 11% |
| 15 | ### Ouvrir, quitter et copier-coller Pour rouvrir Ubuntu, tape « Ubuntu » dans le menu Démarrer : il s'ouvre dans sa propre fenêtre de console. | `ms-wsl-install` | f9 | Vous pouvez ouvrir directement votre distribution Linux en accédant au menu Démarrer de Windows et en tapant le nom de vos distributions installées. Par exemple : « Ubuntu ». Cela ouvre Ubuntu dans sa propre fenêtre de … | 62% |
| | |  | f4 | La première fois que vous lancez une distribution Linux nouvellement installée, une fenêtre de console s’ouvre et vous êtes invité à attendre que les fichiers soient décompressés et stockés sur votre ordinateur. Tous le… | 23% |
| 16 | Les fois suivantes, il démarre en moins d'une seconde. | `ms-wsl-install` | f4 | La première fois que vous lancez une distribution Linux nouvellement installée, une fenêtre de console s’ouvre et vous êtes invité à attendre que les fichiers soient décompressés et stockés sur votre ordinateur. Tous le… | 67% |
| | |  | f1 | Vous devez exécuter Windows 10 version 2004 et ultérieure (build 19041 et ultérieure) ou Windows 11 pour utiliser les commandes ci-dessous. | 0% |
| 17 | Pour revenir à PowerShell, tape . | `ms-wsl-install` | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 67% |
| | |  | f10 | Si vous avez ouvert une ligne de commande WSL dans une fenêtre PowerShell et que vous souhaitez quitter, entrez la commande : exit. | 33% |
| 18 | Pour voir tes distributions, tape dans PowerShell. | `ms-wsl-install` | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 50% |
| | |  | f5 | La commande ci-dessus fonctionne uniquement si WSL n’est pas installé du tout. Si vous exécutez wsl --install et voyez le texte d’aide WSL, essayez d’exécuter wsl --list --online pour afficher la liste des distributions… | 25% |
| 19 | Pour copier-coller dans la console d'Ubuntu, il faut activer une option. | `ms-devblog-wsl-copier` | f22 | you’ll need to enable the “Use Ctrl+Shift+C/V as Copy/Paste” option in the Console “Options” properties page: | 57% |
| | |  | f23 | If you want to change the properties of your Ubuntu window, open Ubuntu, then hit the system menu at the top left of the Console window, and hit properties. | 29% |
| 20 | Ouvre Ubuntu, clique sur le menu système, en haut à gauche de la fenêtre, puis sur « Propriétés ». | `ms-devblog-wsl-copier` | f23 | If you want to change the properties of your Ubuntu window, open Ubuntu, then hit the system menu at the top left of the Console window, and hit properties. | 80% |
| | |  | f22 | you’ll need to enable the “Use Ctrl+Shift+C/V as Copy/Paste” option in the Console “Options” properties page: | 10% |
| 21 | Dans l'onglet « Options », coche « Use Ctrl+Shift+C/V as Copy/Paste ». | `ms-devblog-wsl-copier` | f22 | you’ll need to enable the “Use Ctrl+Shift+C/V as Copy/Paste” option in the Console “Options” properties page: | 75% |
| | |  | f23 | If you want to change the properties of your Ubuntu window, open Ubuntu, then hit the system menu at the top left of the Console window, and hit properties. | 0% |
| 22 | Avec des outils Linux, Microsoft conseille de garder tes fichiers dans le système de fichiers de Linux : c'est plus rapide. | `ms-wsl-environnement` | f17 | Pour des performances de vitesse optimales, stockez vos fichiers dans le système de fichiers WSL si vous travaillez dessus avec des outils Linux dans une ligne de commande Linux (Ubuntu, OpenSUSE, etc.). | 44% |
| | |  | f16 | Windows ne met pas automatiquement à jour ou à niveau vos distributions Linux. | 22% |
| 23 | Mais travailler là peut être beaucoup plus lent. | `ms-wsl-environnement` | f17 | Pour des performances de vitesse optimales, stockez vos fichiers dans le système de fichiers WSL si vous travaillez dessus avec des outils Linux dans une ligne de commande Linux (Ubuntu, OpenSUSE, etc.). | 33% |
| | |  | f14 | Ce compte sera considéré comme le compte administrateur Linux et pourra exécuter des commandes d’administration sudo (Super User Do). | 17% |
| 24 | Pour voir ton dossier Linux dans l'Explorateur de Windows, tape , avec le point. | `ms-wsl-environnement` | f18 | Pour ouvrir votre projet WSL dans l’Explorateur de fichiers Windows, entrez : explorer.exe . | 57% |
| | |  | f12 | Ce nom d’utilisateur et ce mot de passe sont propres à chaque distribution Linux distincte que vous installez et n’ont aucune incidence sur votre nom d’utilisateur Windows. | 29% |
| 25 | Microsoft explique ce code : il faut activer la Plateforme de machine virtuelle de Windows, et la virtualisation dans le BIOS. | `ms-wsl-depannage` | f21 | Please enable the Virtual Machine Platform Windows feature and ensure virtualization is enabled in the BIOS. | 73% |
| | |  | f19 | Please make sure that virtualization is enabled inside of your computer's BIOS. The instructions on how to do this will vary from computer to computer, and will most likely be under CPU related options. | 18% |
| 26 | **Correction** : ferme la fenêtre, puis relance dans PowerShell en administrateur : Si affiche seulement un texte d'aide, WSL est déjà installé : la même commande installe Ubuntu. | `ms-wsl-install` | f5 | La commande ci-dessus fonctionne uniquement si WSL n’est pas installé du tout. Si vous exécutez wsl --install et voyez le texte d’aide WSL, essayez d’exécuter wsl --list --online pour afficher la liste des distributions… | 33% |
| | |  | f2 | Ouvrez PowerShell en mode Administrateur en cliquant avec le bouton droit et en sélectionnant « Exécuter en tant qu’administrateur », entrez la commande wsl --install, puis redémarrez votre ordinateur. | 28% |
| 27 | Tape à la fin. | `ms-wsl-environnement` | f13 | Notez que rien ne s’affiche à l’écran quand vous entrez le mot de passe. Cela s’appelle la saisie à l’aveugle. Vous ne verrez pas ce que vous tapez, ce qui est tout à fait normal. | 50% |
| | |  | f11 | Il vous sera demandé de créer un nom d’utilisateur et un mot de passe pour votre distribution Linux. | 0% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
