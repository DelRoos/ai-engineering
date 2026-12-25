# Tableau des faits — installer-python

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Chaque version d'Ubuntu fournit sa propre version de Python, et ne la change pas en cours de route : \| Ubuntu \| Python fourni \| Pour la formation \| \| --- \| --- \| --- \| \| 26.04 LTS \| 3.14 \| convient \| \| 24.0… | `ubuntu-paquet-python3-resolute` | f1 | Paquet : python3 (3.14.3-0ubuntu2) | 13% |
| 2 | Chaque version d'Ubuntu fournit sa propre version de Python, et ne la change pas en cours de route : \| Ubuntu \| Python fourni \| Pour la formation \| \| --- \| --- \| --- \| \| 26.04 LTS \| 3.14 \| convient \| \| 24.0… | `ubuntu-paquet-python3-noble` | f2 | Paquet : python3 (3.12.3-0ubuntu2.1 et autres) | 13% |
| 3 | Chaque version d'Ubuntu fournit sa propre version de Python, et ne la change pas en cours de route : \| Ubuntu \| Python fourni \| Pour la formation \| \| --- \| --- \| --- \| \| 26.04 LTS \| 3.14 \| convient \| \| 24.0… | `ubuntu-paquet-python3-jammy` | f3 | Paquet : python3 (3.10.6-1~22.04 et autres) | 13% |
| 4 | Il crée un **environnement virtuel** (*virtual environment*) : un Python à part, où l'on installe les outils d'un projet sans toucher au reste du système. | `python-doc-installer-modules` | f21 | Un environnement virtuel est un environnement Python semi-isolé qui autorise les paquets à être installés pour une application particulière, plutôt que d'être installés au niveau du système. | 40% |
| | |  | f20 | venv is the standard tool for creating virtual environments. It defaults to installing pip into all created virtual environments. | 13% |
| 5 | Le paquet fournit ce module pour la version de Python d'Ubuntu. | `ubuntu-paquet-python3-venv` | f4 | venv module for python3 (default python3 version) | 67% |
| 6 | Tu entendras aussi parler de **pip**, le gestionnaire de paquets de Python. | `vscode-wsl-tutoriel` | f6 | install Python3 and pip, the package manager for Python, into your Linux installation. | 57% |
| | |  | f5 | If you don't have Python already installed, run the following commands to install Python3 and pip, the package manager for Python, into your Linux installation. | 29% |
| 7 | Bonne nouvelle : venv installe pip dans chaque environnement virtuel qu'il crée. | `python-doc-installer-modules` | f20 | venv is the standard tool for creating virtual environments. It defaults to installing pip into all created virtual environments. | 30% |
| | |  | f21 | Un environnement virtuel est un environnement Python semi-isolé qui autorise les paquets à être installés pour une application particulière, plutôt que d'être installés au niveau du système. | 30% |
| 8 | Pour lancer tes fichiers depuis Windows, il faudrait tout réinstaller côté Windows. | `vscode-wsl-tutoriel` | f7 | Remember, Python is installed in the Linux distro, which means if you're editing Python files on the Windows side, you can't run or debug them unless you install the same Python development stack on Windows. | 88% |
| | |  | f5 | If you don't have Python already installed, run the following commands to install Python3 and pip, the package manager for Python, into your Linux installation. | 0% |
| 9 | Ne la modifie pas et ne la supprime pas : Apple et d'autres logiciels s'en servent. | `python-doc-mac` | f12 | You should never modify or attempt to delete this installation, as it is Apple-controlled and is used by Apple-provided or third-party software. | 14% |
| | |  | f8 | We recommend using the most recent supported Python version where possible. | 0% |
| 10 | Les deux cohabitent sans problème. | `python-doc-mac` | f12 | You should never modify or attempt to delete this installation, as it is Apple-controlled and is used by Apple-provided or third-party software. | 67% |
| | |  | f8 | We recommend using the most recent supported Python version where possible. | 0% |
| 11 | L'équipe de Python publie un installateur pour chaque version, et recommande la plus récente quand c'est possible. | `python-doc-mac` | f8 | We recommend using the most recent supported Python version where possible. | 100% |
| | |  | f10 | A macOS user name with Administrator privilege is needed as the installed Python will be available to all users of the Mac. | 9% |
| 12 | Le 1er décembre 2026, la page des téléchargements pour macOS listait Python 3.14.10. | `python-org-macos` | f15 | Python 3.14.10 - Oct. 25, 2026 | 62% |
| 13 | C'est un fichier . | `python-doc-mac` | f8 | We recommend using the most recent supported Python version where possible. | 50% |
| | |  | f9 | For a default installation, double-click on the downloaded installer package file. | 50% |
| 14 | Double-clique dessus : l'installateur de macOS s'ouvre. | `python-doc-mac` | f9 | For a default installation, double-click on the downloaded installer package file. | 50% |
| | |  | f12 | You should never modify or attempt to delete this installation, as it is Apple-controlled and is used by Apple-provided or third-party software. | 33% |
| 15 | Il demande le nom et le mot de passe d'un compte administrateur du Mac. | `python-doc-mac` | f10 | A macOS user name with Administrator privilege is needed as the installed Python will be available to all users of the Mac. | 50% |
| | |  | f8 | We recommend using the most recent supported Python version where possible. | 12% |
| 16 | Quand elle affiche , c'est fini. | `python-doc-mac` | f8 | We recommend using the most recent supported Python version where possible. | 50% |
| | |  | f9 | For a default installation, double-click on the downloaded installer package file. | 0% |
| 17 | Avec les options par défaut, c'est le Python de python.org qui répond, pas celui d'Apple. | `python-doc-mac` | f12 | You should never modify or attempt to delete this installation, as it is Apple-controlled and is used by Apple-provided or third-party software. | 38% |
| | |  | f13 | The default installer options should ensure that its python3 will be used instead of the system python3. | 38% |
| 18 | Sur Mac, pas besoin d'apt : pip est inclus dans les installateurs de python.org, et venv fait partie de Python. | `python-doc-installer-modules` | f19 | pip is the preferred installer program. It is included by default with the Python binary installers. | 45% |
| | |  | f20 | venv is the standard tool for creating virtual environments. It defaults to installing pip into all created virtual environments. | 18% |
| 19 | On ne passe que d'une version LTS à la suivante, sans en sauter. | `ubuntu-mise-a-niveau` | f16 | You can only upgrade from one LTS release directly to the next sequential LTS release. | 100% |
| | |  | f17 | Backup all your data: Although upgrades are normally safe, there is always a chance that something could go wrong. | 17% |
| 20 | Depuis 22.04, tu passes donc à 24.04, qui a Python 3.12. | `ubuntu-paquet-python3-noble` | f2 | Paquet : python3 (3.12.3-0ubuntu2.1 et autres) | 0% |
| 21 | Sauvegarde d'abord toutes tes données. | `ubuntu-mise-a-niveau` | f17 | Backup all your data: Although upgrades are normally safe, there is always a chance that something could go wrong. | 50% |
| | |  | f16 | You can only upgrade from one LTS release directly to the next sequential LTS release. | 0% |
| 22 | Puis lance , la commande que recommande Ubuntu. | `ubuntu-mise-a-niveau` | f18 | We recommend upgrading the system using the do-release-upgrade command on Server edition and cloud images. | 20% |
| | |  | f16 | You can only upgrade from one LTS release directly to the next sequential LTS release. | 0% |
| 23 | Elle tape et lit , comme prévu pour cette version. | `ubuntu-paquet-python3-jammy` | f3 | Paquet : python3 (3.10.6-1~22.04 et autres) | 20% |
| 24 | Ne supprime pas le Python d'Apple. | `python-doc-mac` | f12 | You should never modify or attempt to delete this installation, as it is Apple-controlled and is used by Apple-provided or third-party software. | 67% |
| | |  | f8 | We recommend using the most recent supported Python version where possible. | 33% |

## Termes en gras absents du glossaire

- dépendances

## Sorties de commande sans date de relevé

- aucune
