---
id: "0.2-ex10"
titre: "Droits sur les fichiers et chmod"
module: "0.2"
objectifs: [O1]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Droits sur les fichiers et chmod

**Objectif évalué** : O1 (lire les droits `ls -l`, convertir et appliquer des modes `chmod` octaux et symboliques, et diagnostiquer une erreur `Permission denied`).

## Contexte

À Lomé, Koffi et Aïcha préparent la mise en ligne du site de la coopérative de karité de Kara. Entre les scripts de déploiement (`deploy.sh`), les fichiers de configuration (`config.env`) et les dossiers d'archives, ils doivent vérifier les droits affichés par `ls -l` et comprendre pourquoi le système renvoie parfois `Permission denied`.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `parse_ls_permissions(ls_line)`

Analyse le premier champ d'une ligne issue de `ls -l` (par exemple `"-rwxr-xr-x 1 aicha karite 142 Dec 23 09:15 deploy.sh"`).

- Lève `ValueError` si la ligne est vide, si le champ de droits ne fait pas 10 caractères, si le premier caractère n'est pas `-`, `d` ou `l`, ou si un caractère de droit est invalide.
- Renvoie un dictionnaire avec :
  - `"type"` : `"fichier"` (`-`), `"dossier"` (`d`) ou `"lien"` (`l`) ;
  - `"u"`, `"g"`, `"o"` : les trois blocs de 3 caractères (ex. `"rwx"`, `"r-x"`) ;
  - `"octal"` : la représentation octale sur 3 chiffres (ex. `"755"`).

### 2. `apply_chmod(current_octal, mode)`

Applique une commande `chmod` à un mode octal de départ (3 chiffres entre `'0'` et `'7'`).

- Si `mode` est un mode octal sur 3 chiffres (ex. `"755"`), il remplace directement tous les droits.
- Sinon, `mode` est une suite de clauses symboliques séparées par des virgules (ex. `"u+x,go-w"`, `"a+r"`, `"g=rx"`, `"o="` avec cible parmi `u`, `g`, `o`, `a`, opérateur `+`, `-` ou `=`, et droits parmi `r`, `w`, `x`).
- Lève `ValueError` si `current_octal` ou `mode` est invalide.

### 3. `diagnose_permission_denied(entry_type, octal_mode, relation, action)`

Diagnostique si une `action` est autorisée pour `relation` (`"u"`, `"g"` ou `"o"`) sur un `"fichier"` (`"read"`, `"write"`, `"execute"`) ou un `"dossier"` (`"ls"`, `"read"`, `"write"`, `"cd"`, `"execute"`).

- Lève `ValueError` si un paramètre est invalide (par exemple `"cd"` sur un `"fichier"`).
- Renvoie un dictionnaire avec :
  - `"allowed"` : `True` ou `False` ;
  - `"missing_bit"` : `None` si autorisé, sinon `"r"`, `"w"` ou `"x"` ;
  - `"suggested_chmod"` : `None` si autorisé, sinon `f"{relation}+{missing_bit}"` (ex. `"u+x"`).

## Exemples

```python
>>> parse_ls_permissions("-rw-r--r-- 1 koffi karite 210 Dec 23 09:20 config.env")
{'type': 'fichier', 'u': 'rw-', 'g': 'r--', 'o': 'r--', 'octal': '644'}
>>> apply_chmod("644", "u+x")
'744'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/10-droits-et-chmod
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
