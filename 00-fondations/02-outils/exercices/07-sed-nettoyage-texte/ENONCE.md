---
id: "0.2-ex07"
titre: "Nettoyer et transformer du texte avec sed"
module: "0.2"
objectifs: [O2]
difficulte: 1
type: exercice
statut: brouillon
version: 1
mise_a_jour: 2026-12-23
---

# Nettoyer et transformer du texte avec sed

**Objectif évalué** : O2 (substituer des motifs avec `sed` et les flags `g` et `I`, supprimer des lignes avec `/motif/d` ou `N,Md`, extraire une plage avec `-n 'N,Mp'`, et modifier sur place avec sauvegarde `-i.bak`).

## Contexte

Koffi et Aïcha doivent nettoyer les pages Markdown du site de la coopérative de karité de Kara : passer les liens `http://` en `https://`, corriger `karite` en `karité` quelle que soit la casse, retirer les lignes `BROUILLON` et sauvegarder les fichiers avant modification sur place.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les quatre fonctions suivantes :

### 1. `sed_substitute(lines, pattern, replacement, global_replace=False, ignore_case=False)`

Simule `sed 's/pattern/replacement/[g][I]'` sur chaque ligne :

- Si `global_replace=False`, remplace uniquement la **première** occurrence par ligne (`count=1`).
- Si `global_replace=True`, remplace **toutes** les occurrences (`count=0`).
- Si `ignore_case=True`, ignore la casse (`re.IGNORECASE`).

### 2. `sed_delete(lines, pattern=None, line_range=None)`

Simule `sed '/pattern/d'` et `sed 'debut,fin d'` :

- Lève `ValueError` si `pattern` et `line_range` sont tous les deux `None`, ou si `line_range` est invalide (`start < 1` ou `end < start`).
- Supprime toute ligne qui correspond à `pattern` (via `re.search`) ou dont le numéro (à partir de `1`) est compris entre `start` et `end` inclus.

### 3. `sed_print_range(lines, start, end)`

Simule `sed -n 'start,end p'` :

- Lève `ValueError` si `start < 1` ou `end < start`.
- Renvoie la liste des lignes dont le numéro (à partir de `1`) est compris entre `start` et `end` inclus.

### 4. `sed_in_place_backup(file_path, pattern, replacement, backup_ext=".bak")`

Simule `sed -i.bak 's/pattern/replacement/g' file_path` :

- Lève `ValueError` si `backup_ext` est vide.
- Enregistre le contenu original dans `file_path.name + backup_ext` dans le même dossier.
- Remplace toutes les occurrences de `pattern` par `replacement` sur chaque ligne et réécrit `file_path` (en conservant un `\n` final s'il existait).
- Renvoie le `Path` du fichier de sauvegarde.

## Exemples

```python
>>> sed_substitute(["karite et Karite"], "karite", "karité", global_replace=True, ignore_case=True)
['karité et karité']
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/07-sed-nettoyage-texte
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
