# Journal — `0.1/installer-paquet-local`

## Recherche

- Consulté avec `lire_page.py` :
  - `Writing your pyproject.toml` (`guides/writing-pyproject-toml/`) — PyPA
  - `src layout vs flat layout` (`discussions/src-layout-vs-flat-layout/`) — PyPA
  - `Packaging Python Projects` (`tutorials/packaging-projects/`) — PyPA
  - `Local project installs` (`topics/local-project-installs/`) — pip documentation
- Les 4 sources officielles couvrent le rôle de `pyproject.toml` (`[build-system]` et `[project]`), la différence entre *src layout* et *flat layout*, les règles de nommage du dossier de package (tirets -> tirets bas, `__init__.py`), et le fonctionnement de `pip install -e .` (*editable install*) par rapport à `pip install .`.

## Plan

- **Fil rouge** : coopérative agricole d'Awa à Korhogo (Côte d'Ivoire) pour ses outils de suivi des récoltes (`korhogo-tools` / `korhogo_tools`), puis validation de structure dans les mini-exercices.
- **Décisions** :
  - Expliquer d'abord pourquoi modifier `sys.path` à la main est fragile, puis présenter `pyproject.toml` (`[build-system]` + `[project]`), la structure `src/` layout vs `flat` layout, et enfin `pip install -e .` vs `pip install .`.
  - Dans l'exemple 1 (Python exécutable), créer une arborescence `src/` layout dans un `tempfile.TemporaryDirectory()`, écrire un `pyproject.toml` valide et le relire avec `tomllib` (intégré depuis Python 3.11) pour montrer la structure concrète sans toucher au disque de l'apprenant.
  - Dans l'exemple 2 (`bash`, non exécutable), montrer les commandes exactes (`python -m pip install -e .`) dans un environnement virtuel activé, avec une sortie datée/illustrative marquée comme exemple de terminal.
  - Dans l'exemple 3 (Python exécutable), écrire une petite fonction de vérification d'un `pyproject.toml` et de correspondance nom de projet / dossier `src/`.
- **Écarté** : ne pas détailler la publication sur PyPI ni `twine` (hors périmètre de la leçon : on se limite à l'installation locale en mode développement), ni les anciens fichiers `setup.py` / `setup.cfg` (sauf pour expliquer un message d'erreur).
- **Doutes** : aucun.

## Rédaction

- **Analogie** : cahier de recettes à la coopérative : `pip install .` range une photocopie figée dans l'armoire, `pip install -e .` pose une fiche qui renvoie vers le cahier ouvert sur la table (limite : les métadonnées de couverture comme `pyproject.toml` demandent de refaire la fiche).
- **Schéma** : `assets/installer-paquet-local-schema.svg` (`viewBox="0 0 400 360"`, 4 boîtes + flèches, police 14–15 px, contraste adapté aux modes clair et sombre).
- **Nouveaux termes à ajouter au glossaire (`docs/glossaire.md`)** :
  - `pyproject.toml` (catégorie A) : fichier de configuration standardisé à la racine d'un projet Python qui décrit les métadonnées du paquet et son système de construction.
  - `src layout` (catégorie A) : organisation de projet qui place les packages Python importables dans un sous-dossier `src/` séparé de la racine pour éviter les imports accidentels.
  - `editable install` (catégorie A) : installation locale en mode développement (`pip install -e .`) qui relie le dossier source à l'environnement Python sans copier les fichiers.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python moderne, cette fiche s'appelle un pyproject.toml… » | f1 |
| « Les outils de packaging, les linters et les vérificateurs de types lisent ce fichier. » | f1 |
| « Pour un paquet installable, deux tables sont essentielles : [build-system] et [project]. » | f2, f3 |
| « La table [build-system] est fortement recommandée. » | f2 |
| « Elle indique le moteur qui construit le paquet (build-backend) et les dépendances… » | f4 |
| « La table [project] regroupe les métadonnées de base du projet. » | f3 |
| « Ce champ [name] est obligatoire et ne peut pas être dynamique. » | f5 |
| « Il accepte lettres ASCII, chiffres, _, - et .… » | f6 |
| « version : le numéro de version du projet… » | f7 |
| « requires-python : la version minimale de Python acceptée… » | f8 |
| « La table [project.scripts] sert enfin à déclarer des commandes terminal. » | f9 |
| « Deux organisations existent : le flat layout et le src layout. » | f10, f11 |
| « Dans un flat layout, ton package Python vit directement à la racine… » | f10 |
| « Il côtoie alors pyproject.toml et README.md. » | f10 |
| « Il peut donc importer ta copie locale au lieu du paquet installé. » | f13 |
| « De plus, en mode développement, des fichiers de la racine comme README.md… » | f15 |
| « Dans un src layout, tu places le code importable dans un sous-dossier nommé src/. » | f11 |
| « Dans src/, tu crées le dossier de ton package Python avec un fichier __init__.py. » | f17 |
| « Ce fichier permet à Python de reconnaître le dossier comme un regular package. » | f17 |
| « Le nom du dossier doit suivre le nom du projet, avec des tirets bas (_). » | f16 |
| « Avec le src layout, Python ne peut plus importer ton code par hasard… » | f12 |
| « Tu es obligé d'installer le paquet pour l'importer. » | f12 |
| « Tu testes donc toujours le paquet réellement installé, et seuls les fichiers de src/… » | f14, f15 |
| « Tu peux installer un projet local avec pip depuis la racine du dossier. » | f18 |
| « Deux méthodes existent. » | f18, f19 |
| « La première méthode est l'installation classique : python -m pip install . » | f18 |
| « Cette méthode convient aux tests automatisés et au déploiement. » | f18 |
| « La seconde méthode est l'editable install : python -m pip install -e . » | f19 |
| « Au lieu de copier les fichiers, pip relie directement ton dossier src/… » | f19 |
| « Concrètement, le moteur de construction place un fichier de configuration de chemin… » | f15 |
| « En mode développement, tu ne relances pas pip install -e . après chaque modification… » | f20 |
| « En revanche, tu dois la relancer si les métadonnées de pyproject.toml changent. » | f20 |
| « C'est le cas pour la version, les dépendances ou les scripts dans [project.scripts]. » | f20 |
| « Note aussi que des écarts peuvent exister entre installation classique et éditable… » | f21 |
| « Pense donc à tester aussi l'installation classique avant de distribuer un paquet. » | f21 |
| « Sur Windows natif sans WSL, active l'environnement avec .venv\\Scripts\\activate… » | f18, f19 |
