---
id: "0.1-ex64"
titre: "Programmer le diagnostic d'installation de 0.0"
module: "0.1"
objectifs: [O4, O5]
difficulte: 3
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-17
---

# Programmer le diagnostic d'installation de 0.0

**Objectifs évalués** :
- O4 (découper un programme en fonctions typées et documentées).
- O5 (manipuler des chemins avec `pathlib`, écrire un fichier texte UTF-8 avec `with`, gérer les erreurs avec des exceptions).

## Contexte

À Bafoussam, Awa a déjà préparé son PC dans le module `0.0` et aide son amie Mireille à vérifier son poste avant de démarrer Python. Plutôt que de tout contrôler à la main, tu vas programmer une version propre, modulaire et testable du script de diagnostic : vérification de Python, présence des fichiers du dépôt, disponibilité des outils dans le terminal et écriture d'un rapport UTF-8.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les quatre fonctions suivantes :

### 1. `check_python_version(version_info, minimum=(3, 11))`

- Chaque tuple contient au moins deux éléments. Chacun doit être un entier positif ou nul. Refuse aussi les booléens. Si une condition échoue, lève `ValueError`.
- Renvoie `True` si `(version_info[0], version_info[1]) >= (minimum[0], minimum[1])`, sinon `False`.

### 2. `find_missing_files(root, required_files)`

- Si `root` n'existe pas ou n'est pas un dossier (`not root.is_dir()`), lève `FileNotFoundError`.
- Parcourt `required_files` dans l'ordre et renvoie la liste des chemins relatifs pour lesquels `(root / chemin)` n'est pas un fichier (`not (root / chemin).is_file()`).

### 3. `find_missing_tools(tools, which_fn=shutil.which)`

- Pour chaque nom dans `tools`, nettoie les espaces avec `.strip()`.
- Lève `ValueError` si le nom nettoyé est vide.
- Appelle `which_fn(nom_nettoye)` : s'il renvoie `None`, ajoute `nom_nettoye` à la liste des outils manquants, puis renvoie cette liste.

### 4. `run_diagnostic(root, report_path, version_info, required_files, required_tools, which_fn=shutil.which)`

- Rassemble les problèmes dans l'ordre suivant :
  1. Si `check_python_version(version_info)` renvoie `False`, `"Python 3.11 ou plus requis (trouvé <v_maj>.<v_min>)."`.
  2. Pour chaque fichier manquant `f`, `"Fichier manquant : <f>"`.
  3. Pour chaque outil manquant `t`, `"Outil manquant : <t>"`.
- Crée si besoin le dossier parent de `report_path` (`report_path.parent.mkdir(parents=True, exist_ok=True)`).
- Écrit le rapport en UTF-8 dans `report_path` avec `with open(report_path, "w", encoding="utf-8") as ...` :
  - Si aucun problème : `"OK : installation conforme.\n"`
  - Sinon : `"PROBLÈMES DÉTECTÉS :\n"` suivi d'une ligne `"- <erreur>\n"` par problème.
- Renvoie la liste des problèmes.

## Exemples

```python
>>> check_python_version((3, 11, 5))
True
>>> check_python_version((3, 10, 4))
False
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/64-diagnostic-installation
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
