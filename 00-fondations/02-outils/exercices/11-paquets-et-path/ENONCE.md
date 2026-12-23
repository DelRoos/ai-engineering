---
id: "0.2-ex11"
titre: "Paquets apt/pip et variable $PATH"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Paquets apt/pip et variable $PATH

**Objectif évalué** : O1 (comprendre comment Bash résout une commande dans `$PATH`, enrichir `$PATH` sans l'écraser, et diagnostiquer une commande `apt`/`pip` avec `sudo`).

## Contexte

Sur leur Ubuntu WSL à Lomé, Koffi et Aïcha installent des outils système (`jq`, `curl`) avec `apt` et des paquets Python (`pytest`) avec `pip`. Quand Aïcha ajoute son script personnel dans `~/.local/bin`, le terminal lui répond d'abord `command not found` (code `127`).

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `resolve_command_in_path(command, path_env, executables_by_dir)`

Simule la recherche d'un exécutable par Bash :

- Lève `ValueError` si `command` est vide.
- Si `command` contient `"/"`, Bash ne parcourt pas `$PATH` (`"searched_in_path": False`) : vérifie directement le dossier et le nom du fichier dans `executables_by_dir`.
- Sinon (`"searched_in_path": True`), parcours les dossiers de `path_env.split(":")` de gauche à droite (un segment vide `""` correspond à `"."`). Le premier dossier qui contient `command` l'emporte.
- Renvoie `{"found": bool, "path": str | None, "exit_code": 0 ou 127, "searched_in_path": bool}`.

### 2. `prepend_to_path(current_path, new_dir)`

Ajoute `new_dir` au début de `current_path` (équivalent de `export PATH="$HOME/.local/bin:$PATH"`).

- Lève `ValueError` si `new_dir` (nettoyé avec `.strip()`) est vide ou contient `":"`.
- Supprime les segments vides et évite les doublons si `new_dir` était déjà dans `current_path`.

### 3. `diagnose_apt_command(command_line, index_updated=True)`

Analyse une commande `apt`, `apt-get` ou `pip` (avec ou sans `sudo`) :

- Lève `ValueError` si la commande est vide, ne contient rien après `sudo`, ou utilise un outil/sous-commande inconnu.
- Pour `pip` : refuse `sudo pip ...` (`"ok": False`, `"suggestion": "pip ..."`) et accepte `pip ...` sans `sudo`.
- Pour `apt` / `apt-get` :
  - `search`, `show`, `list` fonctionnent sans `sudo` (`"ok": True`) ;
  - `update`, `install`, `remove`, `autoremove`, `upgrade` exigent `sudo` (sinon `"ok": False`, `"suggestion": "sudo ..."`) ;
  - `sudo apt install ...` avec `index_updated=False` renvoie `"ok": False` et `"suggestion": "sudo apt update && sudo ..."`.
- Renvoie `{"ok": bool, "manager": "apt" | "pip", "reason": str, "suggestion": str | None}`.

## Exemples

```python
>>> prepend_to_path("/usr/bin:/bin", "/home/aicha/.local/bin")
'/home/aicha/.local/bin:/usr/bin:/bin'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/11-paquets-et-path
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
