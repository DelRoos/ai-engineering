---
id: "0.2-ex20"
titre: "Git dans VS Code et Source Control"
module: "0.2"
objectifs: [O3]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Git dans VS Code et Source Control

**Objectif évalué** : O3 (analyser le statut Source Control `M`/`U`/`D`, préparer une staging area et un message de commit).

## Contexte

À Lomé, Koffi et Aïcha préparent un commit sur le projet de la coopérative de karité de Kara. VS Code pilote `git` en coulisses et traduit `git status -s` dans les deux sections du panneau **Source Control** (`Changes` et `Staged Changes`). Ils veulent automatiser la lecture de cet état, contrôler la qualité de leurs messages de commit et simuler un tri propre avant de valider.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_source_control_status(porcelain_output)`

Analyse une sortie de `git status -s` (lève `ValueError` si ce n'est pas une chaîne ou si une ligne non vide ne respecte pas le format `XY chemin`) et renvoie un dictionnaire :

- `"changes"` : liste de `{"path": ..., "badge": ...}` pour les fichiers non stagés (`??` devient `"U"` ; sinon utilise la 2e lettre si elle n'est pas un espace, ex. `"M"`, `"D"`) ;
- `"staged_changes"` : liste de `{"path": ..., "badge": ...}` pour les fichiers dont la 1re lettre n'est pas `" "` ni `"?"` ;
- `"both_sections"` : liste triée des chemins présents à la fois dans `staged_changes` et dans `changes` (ex. `MM README.md`) ;
- `"badge_count"` : nombre total de fichiers distincts modifiés ou non suivis.

### 2. `validate_commit_message(message)`

Analyse la première ligne nettoyée (`subject`) d'un message de commit (lève `ValueError` si `message` est vide) et renvoie :

- `"subject"` : la première ligne avec `.strip()` ;
- `"length"` : longueur de `subject` ;
- `"issues"` : liste pouvant contenir (dans cet ordre) :
  - `"vague_message"` si `subject.lower()` vaut `"modif"`, `"modifs"`, `"test"`, `"tests"`, `"fix"`, `"wip"`, `"update"`, `"changement"` ou `"changements"` ;
  - `"too_short"` si `len(subject) < 10` ;
  - `"too_long"` si `len(subject) > 72` ;
  - `"trailing_period"` si `subject.endswith(".")` ;
- `"valid"` : `True` si `issues` est vide.

### 3. `prepare_commit_plan(status_data, files_to_stage, commit_message, discard_files=None)`

Simule la préparation d'un commit dans Source Control :

- Valide `commit_message` avec `validate_commit_message` (lève `ValueError` s'il est invalide).
- Refuse (lève `ValueError`) si un même fichier est dans `files_to_stage` et `discard_files`, si un fichier demandé est introuvable, ou si aucun fichier n'est en attente au moment du commit.
- Déplace chaque fichier de `files_to_stage` depuis `changes` vers `staged_changes` (un badge `"U"` devient `"A"` une fois stagé) et retire les `discard_files` de `changes`.
- Renvoie `{"staged_files": ..., "remaining_changes": ..., "discarded_files": ..., "commit_message": ...}` avec les listes triées.

## Exemples

```python
>>> parse_source_control_status(" M README.md\n?? tarifs.md\n")["badge_count"]
2
>>> validate_commit_message("Add karite price list in tarifs.md")["valid"]
True
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/20-vscode-git-et-diff
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
