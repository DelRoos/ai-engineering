---
id: "0.2-ex26"
titre: "Marquer et gérer les versions avec git tag"
module: "0.2"
objectifs: [O4]
difficulte: 2
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-24
---

# Marquer et gérer les versions avec git tag

**Objectif évalué** : O4 (créer des tags légers et annotés, poser un tag rétroactif, filtrer avec `git tag -l` et supprimer un tag local avec `git tag -d`).

## Contexte

Koffi et Aïcha livrent la première version stable du site de la coopérative de Kara à la présidente. Ils veulent poser des repères fixes (`v1.0.0`, `v0.1.0` sur un ancien commit) et nettoyer les tags temporaires (`v1.1-test`).

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `create_release_tag(repo_dir, tag_name, message=None, target_commit=None)`

- Valide que `repo_dir` est un dépôt Git et `tag_name` est une chaîne non vide sans espace (lève `ValueError` sinon).
- Si `message` est fourni (`is not None`), valide qu'il est non vide et crée un tag annoté (`git tag -a <tag_name> -m <message> [target_commit]`). Sinon, crée un tag léger (`git tag <tag_name> [target_commit]`).
- Renvoie `{"tag_name": ..., "annotated": bool, "target_hash": ..., "show_output": ...}` (via `git rev-list -n 1 <tag_name>` et `git show <tag_name>`).

### 2. `list_and_filter_tags(repo_dir, pattern=None)`

- Renvoie la liste triée des tags locaux (`git tag`, ou `git tag -l <pattern>` si `pattern` est fourni).
- Si `pattern` est fourni mais vide, lève `ValueError`.

### 3. `delete_local_tag(repo_dir, tag_name)`

- Supprime le tag local avec `git tag -d <tag_name>` (lève `ValueError` s'il n'existe pas) et renvoie `{"deleted_tag": tag_name, "remaining_tags": [...]}`.

Dans les trois fonctions, un dossier qui n'est pas un dépôt Git lève `ValueError`. Un `tag_name` égal à `None` aussi.

## Exemples

```python
>>> res = create_release_tag(repo_dir, "v1.0.0", message="Première version stable")
>>> res["annotated"]
True
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/26-tags-de-version
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
