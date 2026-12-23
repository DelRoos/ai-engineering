---
id: "0.2-ex16"
titre: "Conditions et boucles en shell"
module: "0.2"
objectifs: [O2]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Conditions et boucles en shell

**Objectif évalué** : O2 (évaluer des conditions bash sur fichiers, chaînes et entiers, auditer des scripts `if`/`for`/`while`, et construire une boucle de vérification).

## Contexte

À Lomé, Koffi et Aïcha contrôlent automatiquement les fiches Markdown du site de la coopérative de karité de Kara avant chaque mise en ligne : le dossier des pages doit exister, le stock minimal doit être atteint, et chaque fichier `.md` doit être non vide.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `evaluate_shell_condition(expr, env=None)`

Évalue une expression `[ ... ]` ou `[[ ... ]]` dans un environnement simulé `env = {"files": {...}, "vars": {...}}`, où chaque entrée de `files` vaut `{"type": "file"|"dir", "size": int}` :

- Lève `ValueError` si `expr` est vide, n'est pas délimitée par `[ ... ]` ou `[[ ... ]]`, manque d'espaces juste après `[`/`[[` ou juste avant `]`/`]]`, ou utilise `&&`/`||` directement dans `[ ... ]`.
- Substitue les variables `$var` et `${var}` depuis `env["vars"]` (chaîne vide si absente).
- Gère `!` (négation), `&&`, `||` (dans `[[ ... ]]`), les tests fichiers `-e`, `-f`, `-d`, `-s`, les tests chaînes `-z`, `-n`, `=`, `==`, `!=` (avec motif glob `*.md` si la droite est sans guillemets dans `[[ ... ]]`) et les comparaisons entières `-eq`, `-ne`, `-lt`, `-le`, `-gt`, `-ge` (lève `ValueError` si non entier).

### 2. `audit_conditions_and_loops(script_text)`

Analyse un script (lève `ValueError` si vide) et renvoie une liste de diagnostics `{"line": numero, "code": code, "content": ligne}` :

- `"missing_bracket_space"` : `[` collé à un mot ou `]` collé au mot précédent ;
- `"string_op_for_number"` : opérateur `>` ou `<` utilisé à l'intérieur de `[[ ... ]]` ;
- `"unclosed_if"` (ligne `0`) : nombre de `if` différent du nombre de `fi` ;
- `"unclosed_loop"` (ligne `0`) : nombre de `for`/`while` différent du nombre de `done`.

### 3. `build_check_pages_script(pages_dir, min_stock)`

Génère un script bash valide (lève `ValueError` si `pages_dir` est vide ou si `min_stock` n'est pas un entier `>= 0`) contenant :

- `#!/usr/bin/env bash` et `set -euo pipefail` ;
- la vérification `-d` du dossier, la comparaison `-lt <min_stock>` sur le stock, et une boucle `for fichier in .../*.md; do ... done` testant `-f` et `-s`.

## Exemples

```python
>>> env = {"files": {"pages": {"type": "dir", "size": 0}}, "vars": {"stock": 45}}
>>> evaluate_shell_condition('[[ -d "pages" && "$stock" -ge 20 ]]', env)
True
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/16-conditions-et-boucles-shell
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
