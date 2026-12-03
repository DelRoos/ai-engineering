---
id: "0.0-ex01"
titre: "La vérification de ton installation"
module: "0.0"
objectifs: [O1, O2, O3, O4, O5]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-03
---

# La vérification de ton installation

**Objectifs évalués** : O1 à O5 — vérifier ton matériel, tes outils (Python 3.11+, Git, `pytest`, `ruff`), ton dépôt cloné et ta capacité à lire un message d'erreur.

## Contexte

Awa vient de terminer l'installation de son ordinateur à Bafoussam. Avant d'entamer le module 0.1 sur Python, elle veut un petit script de diagnostic capable de vérifier une installation, de repérer les outils manquants, de contrôler les fichiers du dépôt et d'extraire le type d'une erreur Python.

En plus de vérifier tes fonctions, les tests contrôlent aussi **ton propre ordinateur** (version de Python, présence de `git`, de `pytest`, de `PyYAML` et des fichiers de la formation).

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les quatre fonctions suivantes :

1. **`is_python_ready(version_info: tuple[int, int]) -> bool`**
   - `version_info` est un couple `(majeur, mineur)`, par exemple `(3, 12)`.
   - Renvoie `True` si la version est supérieure ou égale à `(3, 11)`, et `False` sinon.

2. **`missing_tools(required_tools: list[str], available_tools: set[str]) -> list[str]`**
   - `required_tools` est la liste des outils attendus.
   - `available_tools` est l'ensemble des outils déjà présents sur le PC.
   - Renvoie la liste **triée par ordre alphabétique** des outils présents dans `required_tools` mais absents de `available_tools`.

3. **`has_repo_files(repo_root: Path, expected_files: list[str]) -> bool`**
   - `repo_root` est le dossier racine du dépôt (objet `Path`).
   - `expected_files` est une liste de chemins relatifs attendus (par exemple `["README.md"]`).
   - Renvoie `True` si **tous** les fichiers existent dans `repo_root`, et `False` dès qu'un fichier manque.

4. **`extract_error_type(traceback_text: str) -> str`**
   - `traceback_text` est un message d'erreur Python complet (lu de bas en haut).
   - Renvoie le nom du type d'erreur présent sur la **dernière ligne non vide**, avant le symbole `:` (sans espaces autour).
   - Si `traceback_text` ne contient aucune ligne non vide, lève une `ValueError`.

## Exemples

```python
>>> is_python_ready((3, 12))
True
>>> is_python_ready((3, 9))
False
>>> missing_tools(["ruff", "git", "code"], {"git"})
['code', 'ruff']
>>> extract_error_type("Traceback...\n  File 'a.py', line 2\nNameError: name 'x' is not defined\n")
'NameError'
>>> extract_error_type("   \n")
ValueError: le texte du traceback est vide
```

## Vérifier ton travail

Depuis la racine du dépôt, avec ton environnement `.venv` activé :

```bash
python outils/check.py 00-fondations/00-preparer-son-pc/exercices/01-verification-installation
```

Vérifie aussi la propreté de ton code avec `ruff` :

```bash
ruff check 00-fondations/00-preparer-son-pc/exercices/01-verification-installation/starter
```

Tous les tests doivent passer. Si un test échoue, lis son message en français : il t'indique ce qui était attendu et te donne une piste.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
