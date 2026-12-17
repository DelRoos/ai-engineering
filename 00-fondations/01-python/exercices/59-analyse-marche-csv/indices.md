# Indices — Analyse des prix de marché en CSV

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Passe `delimiter=";"` et `newline=""` lors de l'ouverture pour `csv.DictReader` et `csv.DictWriter`.
2. `csv.DictReader` renvoie toutes les valeurs sous forme de `str` : convertis `price` avec `int(...)` et `quantity_kg` avec `float(...)`.
3. Pour `export_expensive_products`, n'oublie pas `writer.writeheader()` avant `writer.writerows(filtered)`.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Pour `export_expensive_products`, prépare la liste `fieldnames = ["product", "market", "price", "quantity_kg"]`, ouvre le fichier de sortie avec `open(out_path, "w", encoding="utf-8", newline="")`, crée un `csv.DictWriter` avec `delimiter=";"`, puis appelle `writeheader()` et `writerows(filtered)`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `average_price_by_product`, parcours les lignes renvoyées par `load_market_prices(csv_path)` pour regrouper les prix dans un dictionnaire `{produit: [prix, ...]}`, puis calcule `{product: round(sum(prices) / len(prices), 2) for product, prices in grouped.items()}`.

</details>

<details>
<summary>Une erreur KeyError ou des lignes vides dans le CSV sous Windows ?</summary>

- `KeyError` : vérifie que tu passes `delimiter=";"` à `csv.DictReader` (le séparateur par défaut est la virgule `,`).
- Lignes vides en trop à l'écriture : passe `newline=""` à `open(..., "w", encoding="utf-8", newline="")`.

</details>
