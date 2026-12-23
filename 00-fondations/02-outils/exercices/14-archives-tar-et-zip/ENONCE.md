---
id: "0.2-ex14"
titre: "Archives tar.gz, zip et extraction sécurisée"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Archives tar.gz, zip et extraction sécurisée

**Objectif évalué** : O1 (inspecter, créer et extraire proprement des archives `.zip` et `.tar.gz` dans un dossier cible, en bloquant les chemins dangereux).

## Contexte

Pour envoyer le site de la coopérative de karité de Kara sur le serveur et recevoir les exports du catalogue, Koffi et Aïcha manipulent des archives `.tar.gz` et `.zip`. Comme vu dans le cours, ils inspectent toujours une archive avant de l'extraire dans un dossier dédié, afin d'éviter qu'un chemin piégé (`../` ou chemin absolu) n'écrase un fichier ailleurs sur le disque.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions suivantes :

### 1. `list_archive_members(archive_path)`

Liste les chemins contenus dans une archive `.zip`, `.tar.gz` ou `.tgz` sans rien extraire :

- Lève `FileNotFoundError` si `archive_path` n'existe pas.
- Lève `ValueError` si l'extension n'est pas supportée.
- Renvoie la liste triée (`sorted`) des noms de membres.

### 2. `has_unsafe_paths(members)`

Détecte les chemins dangereux dans une liste de noms de membres :

- Un chemin est dangereux s'il est absolu (commence par `"/"`, `"\\"` ou une lettre de lecteur comme `"C:"`) ou s'il contient le segment `".."` (après normalisation des `\` en `/`).
- Renvoie la liste des chemins dangereux détectés.

### 3. `create_tar_gz(source_dir, output_path)`

Crée une archive `.tar.gz` contenant `source_dir` (avec `arcname=source_dir.name`, comme `tar -czf archive.tar.gz dossier`) :

- Lève `ValueError` si `source_dir` n'est pas un dossier existant.
- Renvoie `list_archive_members(output_path)`.

### 4. `safe_extract_archive(archive_path, target_dir)`

- Liste d'abord les membres avec `list_archive_members`.
- Si `has_unsafe_paths(members)` n'est pas vide, lève `ValueError` **sans rien extraire**.
- Sinon, crée `target_dir` si besoin, extrait l'archive dans `target_dir`, et renvoie la liste des membres.

## Exemples

```python
>>> has_unsafe_paths(["kara/README.md", "../secret.env"])
['../secret.env']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/14-archives-tar-et-zip
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
