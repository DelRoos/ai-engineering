---
id: "0.1-ex55"
titre: "Lire un journal de caisse en UTF-8"
module: "0.1"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Lire un journal de caisse en UTF-8

**Objectif évalué** : O5 (lire un fichier texte proprement avec `with` et l'encodage `utf-8`).

## Contexte

À Dakar, Aminata tient un journal de caisse quotidien dans un fichier texte encodé en UTF-8. Chaque ligne utile contient un libellé avec des accents (par exemple `Achat café Touba`) et un montant en FCFA séparés par `|`. Le fichier peut aussi contenir des lignes vides et des commentaires commençant par `#`.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `read_lines_utf8(file_path)`

- Ouvre `file_path` en lecture (`"r"`) avec `with` et `encoding="utf-8"`.
- Nettoie chaque ligne avec `.strip()`.
- Ignore les lignes vides et les lignes qui commencent par `#`.
- Renvoie la liste des lignes utiles.

### 2. `compute_cash_total(file_path)`

- Utilise `read_lines_utf8(file_path)` pour récupérer les lignes utiles.
- Pour chaque ligne, sépare le libellé et le montant avec `.split("|", maxsplit=1)`.
- Convertis le montant en `int` et renvoie la somme totale.

### 3. `count_keyword_entries(file_path, keyword)`

- Nettoie `keyword` avec `.strip().lower()`. S'il est vide, renvoie `0`.
- Compte combien de lignes utiles ont un libellé (la partie avant `|`) qui contient ce mot-clé, sans tenir compte des majuscules/minuscules.

## Exemples

```python
# Contenu du fichier caisse.txt :
# # Matin
# Vente bissap | 1000
# Livraison Plateau | 2500

>>> read_lines_utf8("caisse.txt")
['Vente bissap | 1000', 'Livraison Plateau | 2500']
>>> compute_cash_total("caisse.txt")
3500
>>> count_keyword_entries("caisse.txt", "BISSAP")
1
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/55-lire-journal-caisse
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
