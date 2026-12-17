---
id: "0.1-ex56"
titre: "Écrire des reçus de boutique"
module: "0.1"
objectifs: [O5]
difficulte: 2
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Écrire des reçus de boutique

**Objectif évalué** : O5 (écrire dans un fichier en mode création `"w"` et en mode ajout `"a"` avec `with` et `utf-8`).

## Contexte

À Cotonou, Kossi tient une quincaillerie. Il souhaite générer des reçus texte lisibles pour ses clients et enregistrer chaque vente à la suite dans un journal sans effacer l'historique.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `write_receipt(file_path, customer, items)`

- `items` est une liste de tuples `(nom_article, prix)`.
- Calcule le `total` des prix.
- Ouvre `file_path` en mode écriture `"w"` avec `encoding="utf-8"` et écris exactement :
  - `Client : <customer>\n`
  - Pour chaque article : `- <nom_article> : <prix> FCFA\n`
  - `Total : <total> FCFA\n`
- Renvoie `total` (entier).

### 2. `append_sale_log(log_path, date_str, customer, total)`

- Ouvre `log_path` en mode ajout `"a"` avec `encoding="utf-8"`.
- Ajoute une ligne : `<date_str>;<customer>;<total>\n`.

### 3. `count_logged_sales(log_path)`

- Si `log_path` n'existe pas (`not Path(log_path).exists()`), renvoie `0`.
- Sinon, ouvre le fichier en lecture UTF-8 et compte les lignes non vides (après `.strip()`).

## Exemples

```python
>>> write_receipt("recu.txt", "Kossi", [("Marteau", 3500), ("Clous", 500)])
4000
>>> append_sale_log("ventes.log", "2026-12-10", "Kossi", 4000)
>>> count_logged_sales("ventes.log")
1
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/56-ecrire-recus-boutique
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
