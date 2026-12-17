---
id: "0.1-ex76"
titre: "Préparer un paquet local installable (pyproject.toml)"
module: "0.1"
objectifs: [O6]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Préparer un paquet local installable (`pyproject.toml`)

**Objectif évalué** : O6 (structurer un paquet avec `src/` et `pyproject.toml` pour l'installer en mode développement).

## Contexte

À Cotonou, une équipe développe des outils Python réutilisables entre plusieurs projets. Pour éviter de copier-coller des fichiers ou de bricoler `sys.path`, on organise le code selon la structure `src/` et on décrit le paquet dans `pyproject.toml` avant de l'installer localement avec `pip install -e .`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `normalize_package_name(project_name: str) -> str` :
   - Nettoie `project_name` avec `.strip()`. Lève `ValueError` s'il est vide.
   - Passe en minuscules et remplace `-` et `.` par `_`.
2. `read_pyproject(project_dir: Path | str) -> dict[str, object]` :
   - Cherche `pyproject.toml` dans `project_dir`. Lève `FileNotFoundError` s'il manque.
   - Lit le fichier en mode binaire (`"rb"`) avec `tomllib.load`.
   - Vérifie que `[project]` est un dictionnaire, que `name` et `version` sont des chaînes non vides, et que `dependencies` (si présent) est une liste (sinon lève `ValueError`).
   - Renvoie `{"name": ..., "version": ..., "package_dir": ..., "dependencies": ...}` avec `name` et `version` nettoyés par `.strip()`.
3. `validate_src_layout(project_dir: Path | str) -> dict[str, object]` :
   - Appelle `read_pyproject(project_dir)`.
   - Vérifie que `src/<package_dir>/__init__.py` existe (sinon lève `FileNotFoundError`).
   - Compte les fichiers `.py` dans `src/<package_dir>/` en excluant tout chemin contenant `__pycache__`.
   - Renvoie `{"name": ..., "version": ..., "package_dir": ..., "module_count": ..., "editable_command": "pip install -e ."}`.
4. `scaffold_editable_package(target_dir: Path | str, project_name: str, version: str = "0.1.0") -> Path` :
   - Lève `ValueError` si `project_name` ou `version` nettoyé est vide.
   - Crée `target_dir/src/<package_dir>/__init__.py` (contenant `__version__ = "<version>"`), le dossier `target_dir/tests/`, et `target_dir/pyproject.toml` avec `[build-system]` (`setuptools>=61.0` et `setuptools.build_meta`) et `[project]` (`name`, `version`, `requires-python = ">=3.11"`, `dependencies = []`).
   - Renvoie le chemin vers `pyproject.toml`.

## Exemples

```python
>>> normalize_package_name("Agri-Tools")
'agri_tools'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/76-paquet-editable-pyproject
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
