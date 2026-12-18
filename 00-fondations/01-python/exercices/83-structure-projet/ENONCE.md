---
id: "0.1-ex83"
titre: "Structurer un vrai projet Python"
module: "0.1"
objectifs: [O7]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Structurer un vrai projet Python

**Objectif évalué** : O7 (organiser un projet Python avec `src/`, `tests/`, `docs/`, `README.md`, `requirements.txt` et `.gitignore`).

## Contexte

À Cotonou, Kossi transforme ses scripts isolés en un projet Python propre et maintenable. Il veut automatiser la création de l'arborescence standard (`src`, `tests`, `docs`) et auditer un dossier existant pour repérer les fichiers manquants.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions :

1. `normalize_package_name(project_name: str) -> str` :
   - Nettoie `project_name` (`strip().lower()`), remplace les `-` et les espaces par `_`.
   - Lève `ValueError` si le résultat est vide, ne commence pas par une lettre (`isalpha()`), ou contient un caractère autre que lettre, chiffre ou `_`.
2. `scaffold_project(root: Path, project_name: str) -> list[Path]` :
   - Calcule `package_name = normalize_package_name(project_name)`.
   - Crée dans `root` les fichiers suivants :
     - `src/<package_name>/__init__.py` et `src/<package_name>/main.py` (contenant `def run() -> str:`)
     - `tests/__init__.py` et `tests/test_main.py`
     - `docs/guide.md`
     - `README.md` (contenant le nom du projet)
     - `requirements.txt`
     - `.gitignore` (contenant `.venv/` et `__pycache__/`)
   - Renvoie la liste triée des 8 `Path` créés.
3. `audit_project_structure(root: Path) -> dict[str, object]` :
   - Vérifie la présence des dossiers `src` et `tests` (`is_dir()`) et des fichiers `README.md`, `requirements.txt` et `.gitignore` (`is_file()`).
   - Renvoie `{"has_src": ..., "has_tests": ..., "has_readme": ..., "has_requirements": ..., "has_gitignore": ..., "missing": [...]}` où `missing` est la liste triée des éléments absents.

## Exemples

```python
>>> normalize_package_name("Gestion-Ventes Dakar")
'gestion_ventes_dakar'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/83-structure-projet
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
