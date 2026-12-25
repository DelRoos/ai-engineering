# Tableau des faits — mettre-a-jour-systeme

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Apple le dit pour macOS : la dernière version compatible apporte la sécurité, la stabilité et la compatibilité. | `apple-maj-macos` | f1 | Pour assurer la sécurité, la stabilité et la compatibilité de votre ordinateur, Apple vous recommande d’utiliser la dernière version de macOS compatible avec votre Mac. | 80% |
| | |  | f6 | Si votre Mac n’a pas besoin d’une mise à jour ou n’est pas compatible avec celle-ci, Mise à jour de logiciels ne vous la propose pas et indique que votre Mac est à jour. | 20% |
| 2 | Ubuntu le dit aussi : les logiciels installés reçoivent de temps en temps des mises à jour, par exemple de sécurité. | `ubuntu-apt` | f11 | Installed packages on your computer may periodically have upgrades available from the package repositories (e.g., security updates). To upgrade your system, first update your package index and then perform the upgrade –… | 45% |
| | |  | f8 | The recommended way to install Debian packages (“deb” files) is using the Advanced Packaging Tool (APT), which can be used on the command line using the apt utility. | 9% |
| 3 | Il doit être 19041 ou plus : c'est le minimum pour la commande qui installe WSL. | `ms-wsl-install` | f21 | Vous devez exécuter Windows 10 version 2004 et ultérieure (build 19041 et ultérieure) ou Windows 11 pour utiliser les commandes ci-dessous. | 38% |
| 4 | Or Windows ne met pas à jour tout seul les distributions Linux de WSL. | `ms-wsl-environnement` | f19 | Windows ne met pas automatiquement à jour ou à niveau vos distributions Linux. | 75% |
| | |  | f20 | Nous vous recommandons de mettre régulièrement à jour et à niveau vos packages à l’aide du gestionnaire de package préféré pour la distribution. | 12% |
| 5 | Clique sur « Général » dans la barre de gauche, puis sur « Mise à jour logicielle » à droite. | `apple-maj-macos` | f2 | Dans la fenêtre qui s’ouvre, cliquez sur Général dans la barre latérale, puis sur Mise à jour logicielle sur la droite. | 78% |
| | |  | f6 | Si votre Mac n’a pas besoin d’une mise à jour ou n’est pas compatible avec celle-ci, Mise à jour de logiciels ne vous la propose pas et indique que votre Mac est à jour. | 22% |
| 6 | D'abord, sauvegarde tes données avant d'installer un nouveau logiciel. | `apple-maj-macos` | f3 | Avant d’installer un nouveau logiciel, nous vous conseillons de sauvegarder les données de votre Mac. | 71% |
| | |  | f4 | Avant que l’installation commence, il vous est demandé de saisir votre mot de passe administrateur. Il s’agit du mot de passe que vous utilisez pour vous connecter à votre Mac. | 14% |
| 7 | Ensuite, le Mac te demande ton mot de passe administrateur : c'est celui que tu tapes pour ouvrir ta session. | `apple-maj-macos` | f4 | Avant que l’installation commence, il vous est demandé de saisir votre mot de passe administrateur. Il s’agit du mot de passe que vous utilisez pour vous connecter à votre Mac. | 64% |
| | |  | f1 | Pour assurer la sécurité, la stabilité et la compatibilité de votre ordinateur, Apple vous recommande d’utiliser la dernière version de macOS compatible avec votre Mac. | 9% |
| 8 | Il peut redémarrer plusieurs fois et afficher un écran vide : c'est prévu. | `apple-maj-macos` | f5 | Patientez jusqu’à la fin de l’installation sans mettre en veille votre Mac, ni fermer son couvercle. Au cours de l’installation, votre Mac peut redémarrer et afficher une barre de progression ou un écran vide à plusieur… | 78% |
| | |  | f1 | Pour assurer la sécurité, la stabilité et la compatibilité de votre ordinateur, Apple vous recommande d’utiliser la dernière version de macOS compatible avec votre Mac. | 0% |
| 9 | Si ton Mac ne peut pas recevoir la dernière version, il t'affiche simplement « à jour ». | `apple-maj-macos` | f1 | Pour assurer la sécurité, la stabilité et la compatibilité de votre ordinateur, Apple vous recommande d’utiliser la dernière version de macOS compatible avec votre Mac. | 38% |
| | |  | f2 | Dans la fenêtre qui s’ouvre, cliquez sur Général dans la barre latérale, puis sur Mise à jour logicielle sur la droite. | 25% |
| 10 | Pour les gérer, Ubuntu recommande APT, qu'on utilise dans le terminal avec la commande **apt**. | `ubuntu-apt` | f8 | The recommended way to install Debian packages (“deb” files) is using the Advanced Packaging Tool (APT), which can be used on the command line using the apt utility. | 38% |
| | |  | f9 | The APT package index is a database of available packages from the repositories defined in the /etc/apt/sources.list.d directory. | 12% |
| 11 | C'est une base de données qui liste les paquets disponibles sur les serveurs d'Ubuntu, avec leurs versions. | `ubuntu-apt` | f9 | The APT package index is a database of available packages from the repositories defined in the /etc/apt/sources.list.d directory. | 40% |
| | |  | f8 | The recommended way to install Debian packages (“deb” files) is using the Advanced Packaging Tool (APT), which can be used on the command line using the apt utility. | 10% |
| 12 | Mettre Ubuntu à jour se fait donc en deux temps, avec deux commandes : 1. | `ubuntu-apt` | f11 | Installed packages on your computer may periodically have upgrades available from the package repositories (e.g., security updates). To upgrade your system, first update your package index and then perform the upgrade –… | 25% |
| | |  | f8 | The recommended way to install Debian packages (“deb” files) is using the Advanced Packaging Tool (APT), which can be used on the command line using the apt utility. | 12% |
| 13 | Ainsi, APT connaît la version la plus récente de chaque paquet. | `ubuntu-apt` | f10 | To update the local package index with the latest changes made in the repositories, and thereby access the most up-to-date version of the package you’re interested in, run the following: | 57% |
| | |  | f8 | The recommended way to install Debian packages (“deb” files) is using the Advanced Packaging Tool (APT), which can be used on the command line using the apt utility. | 14% |
| 14 | Il peut modifier ou supprimer n'importe quel fichier du système. | `ubuntu-ligne-commande-doc` | f12 | root can modify or delete any file in any directory on the system, regardless of who owns them | 100% |
| | |  | f16 | On a Ubuntu system, the first user created when the system is installed is considered to be the superuser. | 14% |
| 15 | **sudo** se place devant une commande pour la lancer avec les droits du superutilisateur. | `ubuntu-ligne-commande-doc` | f13 | sudo is used to prefix a command that has to be run with superuser privileges. | 86% |
| | |  | f17 | If you are instructed to run a command with sudo, make sure you understand what the command is doing before you continue. Running with sudo gives that command all the same powers as a superuser. | 57% |
| 16 | Sous Ubuntu, le premier utilisateur créé à l'installation a ce droit. | `ubuntu-ligne-commande-doc` | f16 | On a Ubuntu system, the first user created when the system is installed is considered to be the superuser. | 86% |
| | |  | f12 | root can modify or delete any file in any directory on the system, regardless of who owns them | 0% |
| 17 | Il le garde ensuite en mémoire un moment, 15 minutes par défaut. | `ubuntu-ligne-commande-doc` | f14 | the user is prompted for their own password, which is then cached for a period of time (defaulting to 15 minutes) | 83% |
| | |  | f12 | root can modify or delete any file in any directory on the system, regardless of who owns them | 0% |
| 18 | Quand tu tapes ce mot de passe, tu ne le vois jamais en clair : il est caché pour ta sécurité. | `ubuntu-ligne-commande-doc` | f15 | Don’t worry if you can’t see any characters: your password is hidden for security purposes. | 56% |
| | |  | f14 | the user is prompted for their own password, which is then cached for a period of time (defaulting to 15 minutes) | 22% |
| 19 | La documentation d'Ubuntu prévient que tu peux ne voir aucun caractère. | `ubuntu-ligne-commande-doc` | f15 | Don’t worry if you can’t see any characters: your password is hidden for security purposes. | 29% |
| | |  | f18 | you should be careful as these sources are not curated by Canonical. But often the instructions just require you to install software from the standard repositories, which should be safe. | 14% |
| 20 | Avant d'en lancer une, il faut donc comprendre ce qu'elle fait. | `ubuntu-ligne-commande-doc` | f17 | If you are instructed to run a command with sudo, make sure you understand what the command is doing before you continue. Running with sudo gives that command all the same powers as a superuser. | 75% |
| | |  | f12 | root can modify or delete any file in any directory on the system, regardless of who owns them | 0% |
| 21 | En revanche, une page qui te fait ajouter une autre source de logiciels, comme un PPA, demande de la prudence : Canonical, l'éditeur d'Ubuntu, ne vérifie pas ces sources. | `ubuntu-ligne-commande-doc` | f18 | you should be careful as these sources are not curated by Canonical. But often the instructions just require you to install software from the standard repositories, which should be safe. | 56% |
| | |  | f14 | the user is prompted for their own password, which is then cached for a period of time (defaulting to 15 minutes) | 6% |
| 22 | Son Mac n'est simplement pas compatible avec cette version : dans ce cas, Apple n'affiche pas la mise à jour et dit « à jour ». | `apple-maj-macos` | f6 | Si votre Mac n’a pas besoin d’une mise à jour ou n’est pas compatible avec celle-ci, Mise à jour de logiciels ne vous la propose pas et indique que votre Mac est à jour. | 55% |
| | |  | f1 | Pour assurer la sécurité, la stabilité et la compatibilité de votre ordinateur, Apple vous recommande d’utiliser la dernière version de macOS compatible avec votre Mac. | 36% |
| 23 | Sur Mac, tu peux aussi régler si les mises à jour se téléchargent seules. | `apple-maj-macos` | f7 | Utilisez les réglages « Mise à jour de logiciels » pour contrôler si votre Mac télécharge ou installe ces mises à jour automatiquement. | 38% |
| | |  | f2 | Dans la fenêtre qui s’ouvre, cliquez sur Général dans la barre latérale, puis sur Mise à jour logicielle sur la droite. | 25% |
| 24 | **Cause** : la saisie est cachée, pour ta sécurité. | `ubuntu-ligne-commande-doc` | f15 | Don’t worry if you can’t see any characters: your password is hidden for security purposes. | 25% |
| | |  | f12 | root can modify or delete any file in any directory on the system, regardless of who owns them | 0% |
| 25 | **Correction** : lance d'abord , puis relance ton installation. | `ubuntu-apt` | f11 | Installed packages on your computer may periodically have upgrades available from the package repositories (e.g., security updates). To upgrade your system, first update your package index and then perform the upgrade –… | 33% |
| | |  | f8 | The recommended way to install Debian packages (“deb” files) is using the Advanced Packaging Tool (APT), which can be used on the command line using the apt utility. | 0% |

## Termes en gras absents du glossaire

- paquets

## Sorties de commande sans date de relevé

- aucune
