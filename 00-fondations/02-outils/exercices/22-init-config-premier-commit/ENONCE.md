---
id: "0.2-ex22"
titre: "Initialiser un dépôt Git, le configurer et créer le premier commit"
module: "0.2"
objectifs: [O4]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-24
---

# Initialiser un dépôt Git, le configurer et créer le premier commit

**Objectif évalué** : O4 (créer un dépôt Git local sur `main`, configurer l'identité locale et enregistrer un premier instantané sélectif).

## Contexte

À Lomé, Koffi et Aïcha décident d'abandonner leurs copies manuelles (`site_v1`, `site_v2_final`) pour passer à Git sur le projet de la coopérative de karité de Kara. Pour automatiser la mise en place propre de leurs dépôts locaux, ils écrivent trois fonctions Python qui pilotent `git` avec `subprocess`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `init_and_configure_repo(repo_dir, user_name, user_email, default_branch="main")`

- Valide que `user_name` est non vide, `user_email` contient `"@"` et `default_branch` est non vide sans espace (lève `ValueError` sinon).
- Crée `repo_dir` si besoin, lance `git init -b <default_branch>`, puis configure au niveau `--local` : `user.name`, `user.email` et `core.editor` à `"nano"`.
- Renvoie un dictionnaire avec : `"repo_path"` (`str`), `"git_dir_exists"` (`bool`), `"branch"`, `"user_name"` et `"user_email"`.

### 2. `stage_and_commit(repo_dir, files_to_stage, message)`

- Valide que `repo_dir` contient `.git/`, `files_to_stage` est une liste non vide de chemins existants dans le dépôt et `message` est non vide (lève `ValueError` sinon).
- Ajoute **uniquement** `files_to_stage` avec `git add -- ...`, puis valide avec `git commit -m <message>`.
- Renvoie `{"commit_hash": ..., "short_hash": ..., "message": ..., "committed_files": [...]}` (liste triée).

### 3. `inspect_repo_zones(repo_dir)`

- Valide que `repo_dir` est un dépôt Git (lève `ValueError` sinon).
- Analyse `git status --porcelain -uall` et `git ls-files` pour renvoyer les listes triées :
  `{"staged": [...], "unstaged": [...], "untracked": [...], "tracked": [...]}`.

## Exemples

```python
>>> info = init_and_configure_repo("/tmp/site-kara", "Koffi", "koffi@kara-karite.tg")
>>> info["branch"]
'main'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/22-init-config-premier-commit
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
