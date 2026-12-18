---
id: "0.2-ex01"
titre: "Se repérer dans les dossiers et fichiers cachés"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Se repérer dans les dossiers et fichiers cachés

**Objectif évalué** : O1 (se déplacer dans les dossiers avec `.`, `..`, `~`, `-` et lister les fichiers cachés).

## Contexte

À Lomé, Aïcha et Koffi travaillent sur le projet `karite-kara` sous Ubuntu (WSL). Ils passent sans arrêt du dossier `scripts` au dossier `pages` et doivent vérifier la présence de fichiers cachés (`.gitignore`, `.git`).

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les deux fonctions suivantes :

### 1. `resolve_cd(current_dir, old_dir, target, home="/home/awa")`

Simule la commande `cd <target>` sous Linux et renvoie le couple `(nouveau_dossier, ancien_dossier)` (où `ancien_dossier` devient le `current_dir` de départ) :

- Si `target` est vide (`""`) ou vaut `"~"`, le nouveau dossier est `home`.
- Si `target` commence par `"~/"`, il part de `home` (ex. `"~/projets"` devient `f"{home}/projets"`).
- Si `target == "-"`, il bascule vers `old_dir` (`$OLDPWD`). Si `old_dir` est `None` ou vide, lève `ValueError` avec un message mentionnant `OLDPWD`.
- Si `target` commence par `"/"`, il s'agit d'un chemin absolu ; sinon, il est relatif à `current_dir`.
- Normalise les repères `"."` (dossier courant) et `".."` (dossier parent, sans remonter plus haut que `"/"`).

### 2. `list_visible_entries(entries, show_all=False, almost_all=False)`

Simule l'affichage trié par ordre alphabétique de `ls`, `ls -a` et `ls -A` :

- Si `show_all` est `True` (`ls -a`), inclus toutes les entrées de `entries` ainsi que `"."` et `".."`.
- Sinon, si `almost_all` est `True` (`ls -A`), garde les fichiers cachés (commençant par `"."`) mais exclus `"."` et `".."`.
- Sinon (`ls` simple), exclus toute entrée commençant par `"."`.
- Renvoie la liste triée sans doublons.

## Exemples

```python
>>> resolve_cd("/home/awa/karite/scripts", None, "../pages")
('/home/awa/karite/pages', '/home/awa/karite/scripts')
>>> list_visible_entries(["README.md", ".gitignore", "pages", ".", ".."])
['README.md', 'pages']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/01-se-reperer-et-chemins
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
