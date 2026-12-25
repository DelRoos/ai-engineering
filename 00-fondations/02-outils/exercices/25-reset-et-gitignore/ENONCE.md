---
id: "0.2-ex25"
titre: "Maîtriser git reset et protéger son dépôt avec .gitignore"
module: "0.2"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-24
---

# Maîtriser git reset et protéger son dépôt avec .gitignore

**Objectif évalué** : O4 (choisir entre `git reset --soft`, `--mixed` et `--hard`, écrire un `.gitignore` Python/secrets et retirer un fichier déjà suivi avec `git rm --cached`).

## Contexte

Dans le dépôt de la coopérative de Kara, Koffi veut annuler un commit local selon trois modes (`--soft`, `--mixed`, `--hard`), puis Aïcha doit empêcher `.venv/`, `__pycache__/`, `*.log` et `.env` d'entrer dans Git — y compris quand `.env` a déjà été enregistré dans un commit par erreur.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `reset_last_commit(repo_dir, mode="mixed", target="HEAD~1")`

- Valide que `repo_dir` est un dépôt Git, `mode` vaut `"soft"`, `"mixed"` ou `"hard"`, et `target` est non vide (lève `ValueError` sinon).
- Exécute `git reset --<mode> <target>`.
- Renvoie `{"mode": mode, "head_hash": ..., "orig_head_hash": ..., "staged_files": [...], "unstaged_files": [...]}` (listes triées issues de `git status --porcelain`).

### 2. `write_python_gitignore(repo_dir, extra_patterns=None)`

- Valide que `repo_dir` existe.
- Écrit `.gitignore` contenant `.venv/`, `__pycache__/`, `*.pyc`, `*.log`, `.env`, `.vscode/` suivis des motifs non vides de `extra_patterns` sans doublons, terminé par `"\n"`, et renvoie ce texte.

### 3. `untrack_secret_file(repo_dir, secret_path, commit_message="Stop tracking secret file")`

- Vérifie que `secret_path` est suivi (`git ls-files --error-unmatch`).
- L'ajoute dans `.gitignore` s'il n'y est pas déjà, exécute `git rm --cached -- <secret_path>`, `git add .gitignore` et `git commit -m <commit_message>`.
- Renvoie `{"untracked_file": secret_path, "still_on_disk": bool, "still_tracked": bool, "ignored_by_git": bool, "commit_hash": ...}`.

## Exemples

```python
>>> write_python_gitignore("/tmp/kara", extra_patterns=["*.csv"])
'.venv/\n__pycache__/\n*.pyc\n*.log\n.env\n.vscode/\n*.csv\n'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/25-reset-et-gitignore
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
