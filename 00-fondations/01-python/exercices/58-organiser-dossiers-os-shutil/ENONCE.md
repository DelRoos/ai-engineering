---
id: "0.1-ex58"
titre: "Organiser des dossiers avec os et shutil"
module: "0.1"
objectifs: [O5]
difficulte: 3
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Organiser des dossiers avec os et shutil

**Objectif évalué** : O5 (parcourir, copier, archiver et nettoyer des dossiers avec `os` et `shutil`).

## Contexte

À Bamako, Moussa accumule des fichiers divers (tableaux CSV, notes `.txt` ou `.md`, reçus PDF) dans son dossier de téléchargements. Il veut un script qui trie une copie de ces fichiers par catégorie et qui sait archiver puis nettoyer un dossier de travail.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `organize_by_extension(source_dir, target_dir)`

- Parcours les éléments directs de `source_dir` avec `os.listdir(source_dir)`.
- Ignore les sous-dossiers (ne traite que `os.path.isfile(...)`).
- Classe chaque fichier selon son extension en minuscules (`os.path.splitext(name)[1].lower()`) :
  - `.csv` → catégorie `"tableaux"`
  - `.txt` ou `.md` → catégorie `"textes"`
  - toute autre extension → catégorie `"autres"`
- Crée `target_dir/<categorie>` avec `os.makedirs(..., exist_ok=True)` et copie le fichier avec `shutil.copy2`.
- Renvoie un dictionnaire `{categorie: nombre_de_fichiers}` (uniquement les catégories ayant au moins un fichier).

### 2. `archive_and_clean(folder, backup_dir)`

- Si `backup_dir` existe déjà (`os.path.exists(backup_dir)`), supprime-le d'abord avec `shutil.rmtree(backup_dir)`.
- Copie tout l'arbre de `folder` vers `backup_dir` avec `shutil.copytree(folder, backup_dir)`.
- Compte le nombre total de fichiers copiés dans `backup_dir` (par exemple avec `os.walk(backup_dir)`).
- Supprime `folder` avec `shutil.rmtree(folder)` et renvoie le nombre de fichiers archivés.

## Exemples

```python
>>> organize_by_extension("telechargements", "trie")
{'tableaux': 1, 'textes': 2, 'autres': 1}
>>> archive_and_clean("brouillons", "archive_2026")
3
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/58-organiser-dossiers-os-shutil
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
