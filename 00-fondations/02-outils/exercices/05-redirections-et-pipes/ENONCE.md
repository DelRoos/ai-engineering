---
id: "0.2-ex05"
titre: "Redirections et pipes du terminal"
module: "0.2"
objectifs: [O2]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Redirections et pipes du terminal

**Objectif évalué** : O2 (rediriger `stdout` et `stderr` avec `>`, `>>`, `2>`, `&>`, `/dev/null` et enchaîner des commandes avec `|` et `tee`).

## Contexte

Koffi et Aïcha veulent enregistrer l'inventaire des pages de `cooperative-kara` dans un journal, jeter les avertissements inutiles dans `/dev/null` et enchaîner plusieurs filtres pour extraire les tarifs à afficher tout en les sauvegardant avec `tee`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `simulate_redirection(stdout_text, stderr_text, stdout_target=None, stdout_append=False, stderr_target=None, stderr_append=False, combine=False, workdir=None)`

Simule la redirection des deux flux de sortie et renvoie `(ecran_stdout, ecran_stderr)` :

- Si `combine=True` (comme `&>` ou `> f 2>&1`) et `stdout_target` est fourni : réunis `stdout_text + stderr_text`. Si `stdout_target != "/dev/null"`, écris (ou ajoute si `stdout_append=True`) dans `workdir / stdout_target`. Renvoie `("", "")`.
- Sinon, traite `stdout` et `stderr` séparément :
  - Si `target` est `None`, le flux reste à l'écran.
  - Si `target == "/dev/null"`, le flux est jeté (`""` à l'écran, aucun fichier créé).
  - Sinon, écris (ou ajoute si `append=True`) dans `workdir / target` et renvoie `""` pour ce flux à l'écran.
- Si tu dois écrire dans un fichier alors que `workdir` est `None`, lève `ValueError`.

### 2. `run_pipeline(lines, commands, tee_file=None, tee_append=False)`

Enchaîne les opérations de `commands` (liste de couples `(op, arg)`) sur `lines` :

- `("grep", motif)` : garde les lignes contenant `motif` (sensible à la casse).
- `("grep_i", motif)` : garde les lignes contenant `motif` (insensible à la casse).
- `("grep_v", motif)` : garde les lignes **ne** contenant **pas** `motif`.
- `("head", n)` : garde les `int(n)` premières lignes (lève `ValueError` si `< 0`).
- Toute autre opération lève `ValueError`.
- Si `tee_file` est fourni, écris (ou ajoute si `tee_append=True`) les lignes finales jointes par `"\n"` (suivies de `"\n"` si la liste n'est pas vide), puis renvoie la liste.

## Exemples

```python
>>> run_pipeline(["Savon 600 FCFA", "Beurre 2500 FCFA"], [("grep", "Savon")])
['Savon 600 FCFA']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/05-redirections-et-pipes
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
