---
id: "0.1-ex82"
titre: "Environnement virtuel et requirements.txt"
module: "0.1"
objectifs: [O7]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Environnement virtuel et `requirements.txt`

**Objectif évalué** : O7 (comprendre la structure d'un `venv` et vérifier les dépendances d'un `requirements.txt`).

## Contexte

À Abidjan, Awa prépare le dépôt d'un outil d'inventaire pour une pharmacie. Avant de livrer le code, elle veut vérifier hors ligne que le dossier d'environnement virtuel (`venv`) est complet et que toutes les dépendances listées dans `requirements.txt` sont bien épinglées avec `==`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions :

1. `venv_python_path(venv_dir: Path, platform: str) -> Path` :
   - Nettoie `platform` (`strip().lower()`). Lève `ValueError` si c'est vide.
   - Si `platform` commence par `"win"`, renvoie `venv_dir / "Scripts" / "python.exe"`.
   - Sinon, renvoie `venv_dir / "bin" / "python"`.
2. `is_valid_venv(venv_dir: Path) -> bool` :
   - Renvoie `True` uniquement si `venv_dir` est un dossier qui contient le fichier `pyvenv.cfg` et au moins l'un des deux fichiers `bin/python` ou `Scripts/python.exe`.
3. `parse_requirements(text: str) -> list[tuple[str, str]]` :
   - Parcourt les lignes de `text`, retire les commentaires après `#` et ignore les lignes vides.
   - Renvoie une liste de couples `(nom_en_minuscules, specification_sans_espaces)` (par exemple `("pytest", "==8.3.0")` ou `("ruff", "")` s'il n'y a pas de contrainte de version).
   - Lève `ValueError` si une ligne non vide n'est pas une dépendance valide.
4. `find_unpinned_packages(text: str) -> list[str]` :
   - Renvoie la liste triée par ordre alphabétique des noms de paquets qui ne sont pas épinglés exactement avec `==`.

## Exemples

```python
>>> venv_python_path(Path(".venv"), "linux")
PosixPath('.venv/bin/python')
>>> parse_requirements("Flask==3.0.0\npytest>=8.0\n")
[('flask', '==3.0.0'), ('pytest', '>=8.0')]
>>> find_unpinned_packages("Flask==3.0.0\npytest>=8.0\n")
['pytest']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/82-venv-et-requirements
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
