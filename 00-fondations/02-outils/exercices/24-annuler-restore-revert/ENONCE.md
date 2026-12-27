---
id: "0.2-ex24"
titre: "Revenir en arrière avec restore et revert"
module: "0.2"
objectifs: [O4]
difficulte: 2
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-24
---

# Revenir en arrière avec restore et revert

**Objectif évalué** : O4 (annuler des edits non indexés avec `git restore`, désindexer avec `git restore --staged` sans perte sur le disque, et annuler un commit avec `git revert --no-edit`).

## Contexte

Dans la même matinée à Lomé, Aïcha écrase une ligne dans `tarifs.md`, Koffi ajoute un brouillon `notes.txt` dans la staging area par erreur, et un commit déjà validé affiche `25 000 FCFA` au lieu de `2 500 FCFA`. Tu vas automatiser ces trois retours en arrière sûrs.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `discard_working_changes(repo_dir, file_path)`

- Valide que `repo_dir` est un dépôt Git, `file_path` est une chaîne non vide et est **déjà suivi** (`git ls-files --error-unmatch`).
- Exécute `git restore -- <file_path>` et renvoie le contenu restauré du fichier.

### 2. `unstage_preserving_worktree(repo_dir, file_path)`

- Valide que `repo_dir` est un dépôt Git, que `file_path` est une chaîne non vide et que ce fichier existe sur le disque. Un fichier suivi mais supprimé du disque est donc refusé.
- Exécute `git restore --staged -- <file_path>`, lit le code d'état à deux caractères via `git status --porcelain -- <file_path>` et le contenu sur disque.
- Renvoie `{"file": file_path, "status_code": ..., "content_preserved": True, "content": ...}`.

### 3. `revert_commit_safely(repo_dir, commit_ref="HEAD")`

- Valide que `repo_dir` est un dépôt Git, `commit_ref` est une chaîne non vide, et que le working tree ne contient aucune modification non enregistrée dans un commit de fichier suivi (`git status --porcelain --untracked-files=no` vide, sinon `ValueError`). Fais-le même si le fichier modifié n'est pas touché par le commit à annuler.
- Compte les commits avant (`git rev-list --count HEAD`), exécute `git revert --no-edit <commit_ref>`, recompte après, et renvoie `{"reverted_ref": ..., "new_commit_hash": ..., "new_commit_subject": ..., "commit_count_before": int, "commit_count_after": int}`.

Dans les trois fonctions, une valeur refusée lève `ValueError`. `None` n'est pas une chaîne : il est refusé aussi.

## Exemples

```python
>>> # Après un commit fautif sur tarifs.md :
>>> res = revert_commit_safely(repo_dir, "HEAD")
>>> res["commit_count_after"] == res["commit_count_before"] + 1
True
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/24-annuler-restore-revert
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
