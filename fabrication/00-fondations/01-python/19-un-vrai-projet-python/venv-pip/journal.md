# Journal de fabrication — `0.1/venv-pip`

## Plan

- **Décisions** : ancrer la leçon à Abidjan avec Mariam qui maintient deux projets aux dépendances incompatibles (`livraisons-abidjan` et `tarifs-bouake`). Couvrir exactement la portée de `venv-pip` : pourquoi isoler, `python -m venv .venv`, structure interne (`pyvenv.cfg`, `bin/` vs `Scripts/`, `site-packages`), activation Linux/WSL (`source .venv/bin/activate`) vs Windows (PowerShell `Activate.ps1` + `Set-ExecutionPolicy`, cmd `activate.bat`), vérification en Python (`sys.prefix != sys.base_prefix`), `python -m pip install` / `==` / `--upgrade` / `uninstall` / `list` / `show`, `deactivate`, et exclusion de Git (`.gitignore`, depuis Python 3.13 créé automatiquement).
- **Écarté** : `requirements.txt` et `pip freeze` (traités dans la leçon suivante `0.1/requirements`), ainsi que `uv` / `poetry` / `conda`.
- **Doutes** : aucun doute technique ; tous les faits s'appuient sur la documentation officielle Python 3 (`tutorial/venv.html`, `library/venv.html`) et pip (`getting-started/`, `cli/pip_list/`, `cli/pip_show/`).

## Rédaction

- **Structure** : problème de Mariam à Abidjan → pourquoi isoler (`venv`) + analogie de la cuisine → schéma SVG → créer `.venv` (`python -m venv .venv`, `pyvenv.cfg`, `bin`/`Scripts`, `site-packages`, `ensurepip`) → activer (Linux/WSL, PowerShell, `cmd.exe`) + Exemple 1 (`sys.prefix != sys.base_prefix`) + `deactivate` → `pip` (`PyPI`, `python -m pip install/==/--upgrade/uninstall/list/show`) + Exemple 2 (`check_env.py`) → ne pas commiter `.venv/` (`.gitignore`) → 2 `<Erreur>` → 2 `<MiniExercice>` → À retenir.
- **Écarté** : `pip freeze` et `requirements.txt` (traités dans la leçon suivante `0.1/requirements`).
- **Doutes** : aucun ; toutes les vérifications automatiques passent avec 0 bloquant.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Chaque projet utilise des bibliothèques externes qui ne viennent pas avec la bibliothèque standard… » | f1 |
| « Une seule installation de Python ne peut pas garder deux versions d'un même module… » | f1 |
| « La solution consiste à créer un environnement virtuel… » | f2 |
| « Un environnement virtuel est un dossier autonome. Il contient son propre interpréteur… » | f2 |
| « Il s'appuie sur le Python déjà installé sur ton ordinateur, appelé Python de base. » | f3 |
| « Par défaut, cet environnement reste isolé des packages du Python de base. » | f3 |
| « Ainsi, seuls les packages installés dans ce projet sont visibles par son code. » | f3 |
| « Le projet de livraisons garde la version 1.0 dans son coin. Le projet de transport… » | f1 |
| « Mettre à jour l'un ne casse plus l'autre. » | f1 |
| « Cette image a une limite : les environnements virtuels partagent quand même le Python de base… » | f3 |
| « Python intègre le module venv dans sa bibliothèque standard… » | f2 |
| « Place-toi dans le dossier de ton projet, puis crée un sous-dossier nommé .venv. » | f4 |
| « Sous Windows dans PowerShell, la commande utilise python ou le lanceur py. » | f5, f12 |
| « Le module venv utilise la version de Python qui a lancé la commande. » | f4 |
| « Cela évite aussi de confondre ce dossier avec un fichier .env. » | f4 |
| « À l'intérieur de .venv, Python crée trois éléments principaux : » | f5 |
| « Sauf avec l'option --without-pip, venv appelle ensurepip pour installer pip… » | f11 |
| « L'activation ajoute le dossier bin ou Scripts au début du PATH… » | f8 |
| « La commande d'activation change selon ton système et ton shell. » | f6 |
| « Sous Ubuntu (WSL)… source .venv/bin/activate » | f6 |
| « Sous Windows dans PowerShell… .venv\\Scripts\\Activate.ps1 » | f6 |
| « Sous Windows dans l'Invite de commandes (cmd.exe)… .venv\\Scripts\\activate.bat » | f6 |
| « Une fois activé, l'invite du terminal affiche (.venv)… » | f8 |
| « La variable d'environnement VIRTUAL_ENV prend aussi le chemin du dossier .venv. » | f8 |
| « Taper python ou python -m pip utilise alors automatiquement l'environnement du projet. » | f8 |
| « Il suffit de comparer sys.prefix… et sys.base_prefix… » | f10 |
| « Quand tu as fini de travailler, quitte l'environnement virtuel avec la commande deactivate… » | f9 |
| « Par défaut, pip télécharge les packages depuis PyPI… » | f12 |
| « Installer / Mettre à jour / Désinstaller… » | f13 |
| « Pour voir ce qui se trouve dans ton environnement virtuel, utilise python -m pip list. » | f14 |
| « Cette commande affiche tous les packages installés… triés par ordre alphabétique. » | f14 |
| « Pour obtenir les détails d'un package précis, utilise python -m pip show… » | f15 |
| « Tu verras sa version, son résumé, sa licence, son emplacement (Location) et ses dépendances (Requires). » | f15 |
| « Ce script vérifie deux règles… la version minimale de Python via sys.version_info, et l'isolation via sys.prefix. » | f10 |
| « Un environnement virtuel est jetable… pas déplaçable… ne mets jamais le dossier .venv/ dans Git. » | f16 |
| « Depuis Python 3.13, venv crée un fichier .gitignore… » | f17 |
| « Par défaut, PowerShell bloque l'exécution des scripts locaux non signés… » | f7 |
| « Autorise les scripts locaux… Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser » | f7 |
