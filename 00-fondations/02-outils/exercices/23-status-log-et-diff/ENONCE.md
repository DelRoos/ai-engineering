---
id: "0.2-ex23"
titre: "Analyser status, log, diff et show dans un dépôt Git"
module: "0.2"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-24
---

# Analyser status, log, diff et show dans un dépôt Git

**Objectif évalué** : O4 (distinguer les états `staged`, `unstaged`, `untracked`, lire `git diff` vs `git diff --staged`, et inspecter l'historique avec `git log` et `git show`).

## Contexte

Le dépôt de la coopérative de karité de Kara contient déjà plusieurs commits. Aïcha a indexé certains changements, modifié d'autres fichiers ensuite et veut relire l'historique avant de valider. Tu vas écrire trois fonctions d'inspection Git.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_git_status_porcelain(porcelain_output)`

- Valide que `porcelain_output` est une chaîne et que chaque ligne non vide a le format `XY chemin` (lève `ValueError` sinon).
- Renvoie les listes triées :
  - `"staged"` : colonne 0 dans `{"A", "M", "D", "R"}` ;
  - `"unstaged"` : colonne 1 dans `{"M", "D"}` ;
  - `"untracked"` : préfixe `"??"` ;
  - `"both_modified"` : deux colonnes non vides différentes de `"??"`.

### 2. `inspect_working_and_staged_diffs(repo_dir)`

- Valide que `repo_dir` est un dépôt Git (lève `ValueError` sinon).
- Exécute `git diff` et `git diff --staged` (ainsi que `--name-only`).
- Renvoie `{"unstaged_files": [...], "staged_files": [...], "unstaged_additions": int, "unstaged_deletions": int, "staged_additions": int, "staged_deletions": int, "unstaged_diff": str, "staged_diff": str}` (en excluant les en-têtes `+++` et `---` du comptage).

### 3. `read_commit_history(repo_dir, limit=5, commit_ref="HEAD")`

- Valide que `repo_dir` est un dépôt Git, `limit` est un entier >= 1 (hors `bool`) et `commit_ref` est non vide (lève `ValueError` sinon).
- Exécute `git log --oneline -n <limit>` pour construire `"commits"` (liste de `{"short_hash": ..., "subject": ...}`), puis `git show` sur `commit_ref`.
- Renvoie `{"commits": [...], "inspected_hash": ..., "inspected_author": ..., "inspected_subject": ..., "show_output": ...}`.

## Exemples

```python
>>> parse_git_status_porcelain("MM catalogue.md\n?? notes.txt\n")
{'staged': ['catalogue.md'], 'unstaged': ['catalogue.md'], 'untracked': ['notes.txt'], 'both_modified': ['catalogue.md']}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/23-status-log-et-diff
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
