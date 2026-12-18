---
id: "0.2-ex04"
titre: "Lire et filtrer des fichiers avec cat et grep"
module: "0.2"
objectifs: [O2]
difficulte: 2
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-18
---

# Lire et filtrer des fichiers avec cat et grep

**Objectif évalué** : O2 (numéroter un fichier comme `cat -n`, filtrer des lignes avec `grep` et ses options `-i`, `-n`, `-v`, `-c`, `-r` et les motifs `^`, `$`, `.`, `*`).

## Contexte

La présidente de la coopérative de Kara demande à Koffi et Aïcha de retrouver tous les tarifs contenant `karite` ou finissant par `FCFA` dans `catalogue.md` et dans l'ensemble du dossier `pages/`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `number_lines(lines)`

Simule `cat -n` : renvoie une liste de chaînes au format `f"{numero}: {ligne}"`, numérotées à partir de `1`.

### 2. `grep_lines(lines, pattern, ignore_case=False, invert=False, line_numbers=False, count_only=False)`

Simule `grep` sur une liste de lignes :

- Utilise `re.search` (avec `re.IGNORECASE` si `ignore_case=True`, comme `-i`).
- Si `invert=True` (`-v`), garde uniquement les lignes qui **ne** correspondent **pas**.
- Si `count_only=True` (`-c`), renvoie le nombre entier de lignes retenues.
- Sinon, renvoie la liste des lignes retenues ; si `line_numbers=True` (`-n`), préfixe chacune par `f"{numero}:{ligne}"` (sans espace après `:`).

### 3. `grep_directory(root, pattern, ignore_case=False, invert=False)`

Simule `grep -rn` sur un dossier `root` (objet `Path`) :

- Parcours tous les fichiers ordinaires de `root` (`root.rglob("*")`, triés par chemin).
- Renvoie la liste des lignes correspondantes au format `f"{chemin_relatif_posix}:{numero}:{ligne}"`.

## Exemples

```python
>>> grep_lines(["# Kara", "Savon : 600 FCFA"], "FCFA$", line_numbers=True)
['2:Savon : 600 FCFA']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/04-lire-et-chercher-grep
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
