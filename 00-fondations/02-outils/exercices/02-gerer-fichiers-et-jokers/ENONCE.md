---
id: "0.2-ex02"
titre: "Jokers du shell et gestion des fichiers"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Jokers du shell et gestion des fichiers

**Objectif évalué** : O1 (gérer des fichiers et dossiers avec `mkdir`, `touch`, `cp`, `mv`, `rmdir`, `rm` et sélectionner des fichiers avec les jokers `*`, `?`, `[...]`).

## Contexte

Koffi et Aïcha organisent les pages Markdown du site `cooperative-kara`. Ils doivent trier des brouillons nommés `karite-1.md`, `karite-2.md`, `karite-10.md`, dupliquer des dossiers et nettoyer les anciens fichiers sans effacer ce qu'il faut garder.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `expand_glob(filenames, pattern)`

Simule l'expansion des jokers Bash (`*`, `?`, `[abc]`) dans un dossier, en respectant la casse :

- Si `pattern` ne commence pas par `"."`, ignore les noms de `filenames` qui commencent par `"."` (les fichiers cachés).
- Utilise `fnmatch.fnmatchcase` pour garder la sensibilité à la casse (y compris sous Windows).
- Renvoie la liste triée des noms correspondants (`[]` si aucun).

### 2. `apply_file_command(root, command)`

Exécute une commande shell simple dans le dossier `root` (objet `Path`) et renvoie `"OK"` :

- Découpe `command` avec `shlex.split(command)` ; lève `ValueError` si la commande est vide ou inconnue.
- `mkdir [-p] <dossiers...>` : crée les dossiers (avec `parents=True, exist_ok=True` uniquement si `-p` est présent).
- `touch <fichiers...>` : crée les fichiers vides.
- `cp [-r] <source> <destination>` : copie un fichier, ou un dossier si `-r` est présent (lève `IsADirectoryError` si `source` est un dossier sans `-r`).
- `mv <source> <destination>` : déplace ou renomme un fichier ou dossier (sans besoin de `-r`).
- `rmdir <dossiers...>` : supprime des dossiers vides (lève `OSError` si non vide).
- `rm [-r] <cibles...>` : supprime des fichiers, ou des dossiers si `-r` est présent (lève `IsADirectoryError` sur un dossier sans `-r`).

## Exemples

```python
>>> expand_glob(["a.md", "b.md", ".gitignore"], "*")
['a.md', 'b.md']
>>> apply_file_command(tmp_path, "mkdir -p pages scripts")
'OK'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/02-gerer-fichiers-et-jokers
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
