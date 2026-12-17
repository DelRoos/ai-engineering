---
id: "0.1-ex59"
titre: "Analyse des prix de marché en CSV"
module: "0.1"
objectifs: [O5]
difficulte: 3
type: exercice
statut: brouillon
version: 2
mise_a_jour: 2026-12-16
---

# Analyse des prix de marché en CSV

**Objectif évalué** : O5 (lire, filtrer et écrire des fichiers CSV en UTF-8 avec `csv.DictReader` et `csv.DictWriter`).

## Contexte

À Abidjan, Fatou relève les prix de produits vivriers sur plusieurs marchés dans un fichier CSV encodé en UTF-8 et séparé par des points-virgules (`;`), avec les colonnes : `product;market;price;quantity_kg`.

## Ce que tu dois faire

Ouvre le fichier `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `load_market_prices(csv_path)`

- Ouvre `csv_path` en lecture (`"r"`, `encoding="utf-8"`, `newline=""`).
- Utilise `csv.DictReader(file, delimiter=";")`.
- Renvoie une liste de dictionnaires avec :
  - `"product"` : chaîne nettoyée (`.strip()`)
  - `"market"` : chaîne nettoyée (`.strip()`)
  - `"price"` : entier (`int`)
  - `"quantity_kg"` : flottant (`float`)

### 2. `export_expensive_products(csv_path, output_csv, min_price)`

- Charge les données avec `load_market_prices(csv_path)`.
- Garde uniquement les lignes où `price >= min_price`.
- Crée les dossiers parents de `output_csv` si besoin (`Path(output_csv).parent.mkdir(parents=True, exist_ok=True)`).
- Écris le résultat dans `output_csv` avec `csv.DictWriter` (`delimiter=";"`, `encoding="utf-8"`, `newline=""`), en écrivant l'en-tête (`writeheader()`) puis les lignes (`writerows(...)`).
- Renvoie le nombre de lignes exportées.

### 3. `average_price_by_product(csv_path)`

- Regroupe les prix par produit et renvoie un dictionnaire `{produit: prix_moyen}` où chaque moyenne est arrondie à 2 décimales (`round(..., 2)`).

## Exemples

```python
>>> load_market_prices("releve.csv")
[{'product': 'Attiéké', 'market': 'Abobo', 'price': 500, 'quantity_kg': 4.5}]
>>> export_expensive_products("releve.csv", "exports/chers.csv", 500)
1
>>> average_price_by_product("releve.csv")
{'Attiéké': 500.0}
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/01-python/exercices/59-analyse-marche-csv
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
