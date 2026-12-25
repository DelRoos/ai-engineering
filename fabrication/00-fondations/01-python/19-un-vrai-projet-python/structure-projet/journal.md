# Journal de production — `0.1/structure-projet`

## Plan

### Décisions
- **Périmètre exact** : la leçon porte sur l'organisation complète d'un projet Python à partir de sa racine : `pyproject.toml`, `README.md`, `LICENSE`, `src/` (`src layout` vs `flat layout`), `tests/` (découverte `pytest`, `editable install` vs `PYTHONPATH=src`), `docs/` et `.gitignore`.
- **Frontières avec les autres leçons du chapitre 19** :
  - `venv-pip` et `requirements` ont déjà couvert `.venv` et la gestion des dépendances.
  - `pep8-ruff` a couvert le style PEP 8 et `ruff check`.
  - `ruff-format` (dernière notion) traitera le formateur automatique `ruff format`.
- **Fil rouge** : Fatou et Ibrahima au marché de Sandaga (Dakar), avec le package `sandaga_ventes` dans `sandaga-ventes/`.
- **Analogie** : un étal bien rangé au marché de Sandaga (bacs derrière le comptoir pour `src/`, tablette d'échantillons pour `tests/`, pancarte pour `README.md`, classeur pour `docs/`, poubelle pour `.gitignore`).

### Écarté
- Ne pas détailler l'écriture complète de `pyproject.toml` (déjà abordée dans `installer-paquet-local` et `pep8-ruff`), ni le détail de la syntaxe avancée de `.gitignore` (`!`, `**`, `core.excludesFile`).
- Ne pas introduire `tox` ni `nox` à l'étape 0.1 : on mentionne seulement `pip install -e .` et `PYTHONPATH=src`.
- Aucun assistant de code IA recommandé (interdit à l'étape 0).

### Doutes
- Aucun doute technique : les 5 sources (`packaging.python.org`, `docs.pytest.org`, `writethedocs.org`, `git-scm.com`) ont été lues avec `lire_page.py`.

## Rédaction

### Décisions
- Les deux exemples (`build_layout.py` et `compare_layouts.py`) et le deuxième mini-exercice (`check_layout.py`) utilisent `tempfile.TemporaryDirectory()` et `pathlib.Path` afin de tourner de façon autonome et sans rien laisser sur le disque.
- Trois nouveaux termes introduits dans la leçon (à ajouter à `docs/glossaire.md` par le mainteneur) : `racine` (catégorie B), `flat layout` (catégorie A), `.gitignore` (catégorie A). Les termes `src layout`, `editable install`, `README`, `pyproject.toml`, `pytest`, `sys.path`, `package` sont déjà dans `docs/glossaire.md`.
- Schéma SVG `assets/structure-projet-schema.svg` en `viewBox="0 0 360 340"`, 5 boîtes numérotées, traits moyens adaptés aux thèmes clair et sombre, bordure pointillée + légende textuelle pour `.venv/ (ignoré)`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le fichier `pyproject.toml` regroupe les métadonnées du projet… » | f8 |
| « Juste à côté, un fichier `LICENSE` indique les conditions… » | f18 |
| « Dans le **flat layout** (organisation à plat), les fichiers de configuration… » | f1 |
| « Cette disposition paraît simple au début, car on peut importer… » | f3 |
| « D'abord, Python place toujours le dossier de travail courant en première position dans `sys.path`… » | f4 |
| « Si tu lances Python depuis la racine, il charge le dossier local… » | f4 |
| « Ensuite, lors d'une installation en mode développement (**editable install**), le flat layout risque… » | f6 |
| « Certains imports semblent alors marcher chez toi, mais échouent… » | f6 |
| « Le **src layout** règle ces deux problèmes en déplaçant tout le code importable dans un sous-dossier nommé `src/`… » | f2 |
| « À l'intérieur, on crée un dossier au nom du package… avec un fichier `__init__.py`… » | f7 |
| « Ainsi, le dossier courant ne contient plus directement `sandaga_ventes`… » | f5 |
| « En contrepartie, tu dois installer le projet en editable install (`pip install -e .`)… » | f3 |
| « On les place donc dans un dossier `tests/` séparé, au même niveau que `src/`… » | f10 |
| « L'outil `pytest` parcourt récursivement les dossiers à la recherche de fichiers nommés `test_*.py` ou `*_test.py`… » | f9 |
| « Dans ces fichiers, il collecte automatiquement les fonctions qui commencent par `test`… » | f9 |
| « Placer `tests/` hors de `src/` te permet de lancer `pytest` contre le package installé… » | f10, f12 |
| « Si tu ne fais pas d'editable install avec un src layout, il faut étendre le chemin de recherche… » | f11 |
| « Un code clair reste difficile à reprendre six mois plus tard… » | f14 |
| « Le fichier `README.md` à la racine est souvent la première page que voit un visiteur… » | f13 |
| « Un bon `README.md` va à l'essentiel : quel problème le projet résout… » | f14 |
| « Un fichier **.gitignore** placé à la racine liste les motifs des fichiers non suivis… » | f15 |
| « Il est lui-même suivi par Git afin que toute personne qui clone le dépôt… » | f15 |
| « Dans un `.gitignore`, une ligne qui commence par `#` est un commentaire… » | f16 |
| « Une barre oblique `/` à la fin d'un motif indique que la règle cible uniquement un dossier… » | f16 |
| « Si un fichier est déjà enregistré dans Git, il reste suivi tant que tu ne le retires pas… » | f17 |
