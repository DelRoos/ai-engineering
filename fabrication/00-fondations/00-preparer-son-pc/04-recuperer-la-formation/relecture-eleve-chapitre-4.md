# Relecture élève (étape 7) — Chapitre 4 : Récupérer la formation

- **Fichier relu** : `00-fondations/00-preparer-son-pc/cours/04-recuperer-la-formation.mdx`
- **Persona** : Awa, 19 ans, Bafoussam, bac scientifique, aucune expérience en code avant cette formation, Windows 10 + WSL (Ubuntu, Python 3.14.4, Git 2.53.0), Core i3 / 8 Go RAM / sans GPU, forfait mobile 2 Go/semaine, apprentissage en autonomie.
- **Prérequis connus** : chapitres 1 à 3 du module 0.0 uniquement.

---

## Points relevés (classés par gravité)

- [bloquant] `04-recuperer-la-formation.mdx:802` (ainsi que `:794`, `:829`, `:833`, `:842-845`, `:930`, `:986`) — En testant exactement la procédure hors ligne de la leçon 5 dans Ubuntu (Python 3.14.4), `pip download -r outils/requirements.txt -d ~/paquets` ne télécharge pas un fichier `.whl` pour `PyYAML` (contrairement à ce qu'affirme la ligne 833 : « Elle voit apparaître les fichiers `.whl` de `pytest`, `ruff`, `PyYAML` et `jsonschema` »), mais `pyyaml-6.0.2.tar.gz`. Ensuite, quand j'exécute `pip install --no-index --find-links ~/paquets -r outils/requirements.txt` dans un `.venv` neuf (après `rm -rf .venv` comme dans l'Exemple 2 ligne 842), l'installation échoue complètement avant d'installer quoi que ce soit (`ERROR: Could not find a version that satisfies the requirement setuptools` / `ERROR: No matching distribution found for setuptools`), car `pip` cherche `setuptools` pour compiler le `.tar.gz` et il n'est pas dans `~/paquets`. Si j'ai supprimé `.venv` chez moi sans Internet en suivant l'Exemple 2, je me retrouve sans outils et bloquée. — Utiliser une méthode qui garantit des `.whl` utilisables hors ligne (par exemple `pip wheel -r outils/requirements.txt -w ~/paquets` pendant qu'on est sur Wi-Fi, ou une version de `PyYAML` disposant d'un `.whl` pour Python 3.14), et ne pas écrire que `PyYAML` apparaît en `.whl` avec `pip download`.

- [gênant] `04-recuperer-la-formation.mdx:519` (et `:842`) — Le cours demande de taper `rm -rf .venv` pour supprimer l'environnement virtuel, alors que `rm` et ses options `-r` et `-f` n'ont jamais été enseignés dans les chapitres 1 à 3 ni dans ce chapitre. Au chapitre 2 (ligne 590), j'ai pourtant lu que « supprimer des fichiers dans le mauvais dossier peut être désastreux ». Lancer `rm -rf` sans savoir ce qu'il fait (et sans être prévenue du danger de taper un espace après `.`, comme `rm -rf . venv`) fait peur et expose à une erreur grave. — Expliquer brièvement `rm` (supprimer), `-r` (récursivement, dossier et contenu) et `-f` (sans confirmation), rappeler de vérifier `pwd` avant, et avertir de ne pas mettre d'espace entre `.` et `venv`.

- [gênant] `04-recuperer-la-formation.mdx:597` — La phrase « S'il n'y a pas de divergence locale, il avance directement jusqu'aux nouveaux commits. Tu peux aussi ajouter `--ff-only` pour refuser toute fusion si l'historique a divergé. » utilise plusieurs notions jamais définies (« divergence locale », « fusion », « l'historique a divergé », `--ff-only`). Je n'ai pas encore vu `git commit` ni les branches (module 0.2), donc je ne comprends pas cette phrase ni quand je dois ajouter `--ff-only`. — Retirer cette option technique de ce chapitre (ou l'expliquer concrètement quand on aura appris les commits et les branches) pour garder une consigne simple sur `git pull`.

- [gênant] `04-recuperer-la-formation.mdx:617` (et `:621`, `:701`) — La leçon 2 (ligne 287) me dit d'écrire mon code dans `starter/`. Puis la leçon 4 dit que `git status` « vérifie si tu as modifié des fichiers du cours par erreur » et que s'il « liste un fichier en rouge sous `Changes not staged for commit`, sauvegarde-le ailleurs avant de mettre à jour ». Comme les fichiers de `starter/` sont suivis par Git, ils vont apparaître en rouge dès que je ferai des exercices : je risque de croire que j'ai fait une erreur ou qu'il faut tous les annuler avec `git restore` avant chaque `git pull`. De plus, à la ligne 701, on me dit de copier le fichier dans `~/sauvegarde/` avant `git restore`, sans rappeler comment copier un fichier depuis Ubuntu (je n'ai pas encore vu `cp`). — Préciser qu'il est normal de voir ses fichiers de `starter/` en rouge dans `git status`, que `git pull` ne les bloque pas tant que ce même fichier n'a pas changé sur GitHub, et indiquer la commande simple pour copier un fichier (`mkdir -p ~/sauvegarde` puis `cp <fichier> ~/sauvegarde/`) ou comment le faire dans VS Code.

- [gênant] `04-recuperer-la-formation.mdx:445` — On me dit : « Si tu ouvres un fichier Python dans VS Code, la barre d'état en bas à droite affiche l'interpréteur Python utilisé. Vérifie qu'il mentionne `.venv` ». Mais le cours n'explique pas quoi faire si la barre d'état affiche un autre Python (celui du système) au lieu de `.venv`. Je sais repérer le problème, mais pas le corriger. — Ajouter une phrase qui indique comment sélectionner `.venv` dans VS Code (cliquer sur le nom de l'interpréteur Python en bas à droite de la barre d'état et choisir celui du dossier `.venv`).

- [confort] `04-recuperer-la-formation.mdx:314` (et `:282-285`) — Dans l'Exemple 2 de la leçon 2, Moussa déplie `00-fondations`, puis `01-python`, puis `exercices`. Quand j'ouvre le dépôt que je viens de cloner aujourd'hui, `00-fondations/01-python/` ne contient que `fiche.md` (pas de `cours/` ni d'`exercices/`). Une débutante qui teste l'exemple tout de suite risque de croire que son clonage est incomplet. — Soit s'assurer que les dossiers cités existent avant publication, soit préciser dans l'exemple que ces dossiers apparaissent au fur et à mesure de la sortie des modules (et prendre un fichier déjà présent comme `README.md` ou un exercice de `00-preparer-son-pc`).

- [confort] `04-recuperer-la-formation.mdx:285` (et `:293-297`) — La leçon 2 explique que les fichiers `.mdx` restent lisibles dans VS Code, puis donne `Ctrl+Maj+V` pour ouvrir l'aperçu des fichiers `.md`. Si j'essaie `Ctrl+Maj+V` sur un fichier `.mdx` comme ce cours, rien ne s'affiche (sans extension MDX) et je peux croire que le raccourci ne marche pas. À la ligne 297, « appuie sur `Ctrl+K` puis `V` » peut aussi prêter à confusion (appuyer en même temps vs l'un après l'autre). — Préciser que l'aperçu `Ctrl+Maj+V` fonctionne pour les fichiers `.md` (pas `.mdx`, qui se lisent en texte brut dans VS Code ou mis en page sur le site), et formuler « appuie sur `Ctrl+K`, relâche, puis appuie sur `V` ».

- [confort] `04-recuperer-la-formation.mdx:65` — On me dit d'ouvrir la page du dépôt sur GitHub et de cliquer sur **Code** pour copier l'URL HTTPS, alors que l'URL du dépôt de la formation (`https://github.com/DelRoos/ai-engineering.git`) n'est donnée qu'à la ligne 95. Sur le moment, je ne sais pas encore quelle page ouvrir. — Mettre le lien vers le dépôt GitHub dès ce paragraphe, ou indiquer « (donnée juste ci-dessous) ».

- [confort] `04-recuperer-la-formation.mdx:25` (et `:439`) — Dans `<Prerequis>`, « Une connexion Wi-Fi pour cloner le dépôt (4,2 Mo) et installer `.venv` (55 Mo sur disque) » mélange taille téléchargée et taille sur disque : je peux craindre un téléchargement de 55 Mo sur mon forfait de 2 Go alors qu'il ne pèse en réalité qu'environ 13 Mo (confirmé lors du test). — Préciser la taille à télécharger dès `<Prerequis>` (~13 Mo à télécharger, 55 Mo sur disque).

- [confort] `04-recuperer-la-formation.mdx:53` (et `:121-122`, `:668-669`) — « Archive ZIP » (ligne 53) gagnerait à avoir une glose de trois mots (« un dossier compressé »), et les sorties réelles de `git remote -v` (`(fetch)` / `(push)`) et `git status` (`On branch main`, `origin/main`) affichent des mots non encore vus. — Ajouter une brève mention indiquant d'ignorer ces termes pour l'instant (ils seront expliqués au module 0.2).

---

## Vérification des commandes dans Ubuntu (WSL)

Commandes testées sans `sudo` (dans `/tmp/awa-test`, supprimé juste après) et en lecture dans le dépôt local :

1. **Environnement WSL (`python3 --version`, `git --version`, `pwd`)** :
   - Depuis PowerShell via `wsl`, `pwd` démarre bien sous `/mnt/c/...` comme prévenu en leçon 1.
   - `Python 3.14.4` et `git version 2.53.0` (conformes aux versions du cours).
2. **`git remote -v` et `git status`** :
   - `git remote -v` affiche exactement `origin  https://github.com/DelRoos/ai-engineering.git (fetch)` et `(push)`, comme aux lignes 121-122.
3. **Création `.venv` et cache `pip` (`python3 -m venv .venv`, `source .venv/bin/activate`, `pip --version`, `pip cache dir`)** :
   - `python --version` affiche `Python 3.14.4`.
   - `pip --version` affiche `pip 25.1.1 from .../.venv/lib/python3.14/site-packages/pip (python 3.14)`.
   - `pip cache dir` affiche `/home/awa/.cache/pip`, comme à la ligne 861.
4. **Réserve hors ligne (`pip download` puis `pip install --no-index --find-links`)** :
   - `pip download -r outils/requirements.txt -d /tmp/awa-test/paquets` télécharge 12 fichiers (~13 Mo au total), dont 11 `.whl` et **`pyyaml-6.0.2.tar.gz`** (pas un `.whl`, contrairement à la ligne 833). Note : `pip download` crée bien le dossier cible s'il n'existe pas (cohérent avec la solution du mini-exercice `hors-ligne-2`).
   - **`pip install --no-index --find-links /tmp/awa-test/paquets -r outils/requirements.txt` ÉCHOUE** (code de sortie 1) avec `ERROR: Could not find a version that satisfies the requirement setuptools` / `ERROR: No matching distribution found for setuptools`. Voir le bloquant signalé ci-dessus.
5. **Arborescence du dépôt et `outils/check.py --help`** :
   - `00-fondations/01-python/` ne contient actuellement que `fiche.md` (pas d'`exercices/`, contrairement à l'Exemple 2 ligne 314).
   - `python3 outils/check.py --help` fonctionne et affiche l'aide en français.

---

## Mini-exercices (faits avant de lire les solutions)

1. `cloner-depot-1` (leçon 1) — **Réussi** (`mkdir -p ~/projets`, `cd ~/projets`, `git clone https://github.com/DelRoos/ai-engineering.git`).
2. `cloner-depot-2` (leçon 1) — **Réussi** (erreur `destination path 'ai-engineering' already exists...`, puis ajout d'un nom de dossier à la fin).
3. `ouvrir-depot-1` (leçon 2) — **Réussi** (`ENONCE.md` en premier, `starter/` pour coder, `solution/` fermé).
4. `ouvrir-depot-2` (leçon 2) — **Réussi** (mode restreint, terminal bloqué, bouton **Manage** ou badge en bas à gauche).
5. `installer-outils-1` (leçon 3) — **Réussi** (`python3 -m venv .venv`, `source .venv/bin/activate`, `pip install -r outils/requirements.txt`).
6. `installer-outils-2` (leçon 3) — **Réussi** (`python` introuvable hors `.venv` activé, solution `source .venv/bin/activate`).
7. `mettre-a-jour-1` (leçon 4) — **Réussi** (`fatal: not a git repository` car hors du dépôt, `cd ~/projets/ai-engineering` puis `git pull`).
8. `mettre-a-jour-2` (leçon 4) — **Réussi** (`source .venv/bin/activate` puis `pip install -r outils/requirements.txt`).
9. `hors-ligne-1` (leçon 5) — **Réussi** (1, 3, 5 sans Internet ; 2, 4 avec Internet).
10. `hors-ligne-2` (leçon 5) — **Réussi sur la consigne** (`pip download ... -d ~/reserve-pip` puis `pip install --no-index --find-links ~/reserve-pip ...`), **mais la commande de la solution échoue en pratique hors ligne sous Ubuntu 26.04 / Python 3.14** à cause de `pyyaml-6.0.2.tar.gz` qui exige `setuptools` lors de l'installation.

---

## Ce que je sais faire maintenant

Je sais cloner un dépôt Git public en HTTPS dans mon dossier Linux `~/projets`, l'ouvrir entier dans VS Code en approuvant Workspace Trust, m'y repérer entre les cours, `ENONCE.md`, `starter/`, `tests/` et `solution/`, créer et activer un environnement virtuel `.venv` avec les outils de la formation, et mettre à jour le dépôt avec `git pull` — même si la réinstallation hors ligne depuis une réserve locale échoue encore sur `PyYAML` tant que le cours utilise `pip download` au lieu de `pip wheel`.
