"""Solution de référence : lecture, filtrage et export de prix de marché en CSV.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

import csv
from pathlib import Path
from typing import Any


def load_market_prices(csv_path: str | Path) -> list[dict[str, Any]]:
    """Lit un fichier CSV (séparateur ';', UTF-8) et convertit les types numériques."""
    rows: list[dict[str, Any]] = []
    # newline="" est recommandé par le module csv pour gérer correctement les fins de ligne.
    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter=";")
        for raw_row in reader:
            rows.append(
                {
                    "product": raw_row["product"].strip(),
                    "market": raw_row["market"].strip(),
                    "price": int(raw_row["price"]),
                    "quantity_kg": float(raw_row["quantity_kg"]),
                }
            )
    return rows


def export_expensive_products(
    csv_path: str | Path,
    output_csv: str | Path,
    min_price: int,
) -> int:
    """Exporte dans un nouveau CSV les produits dont price >= min_price."""
    rows = load_market_prices(csv_path)
    filtered = [row for row in rows if row["price"] >= min_price]

    out_path = Path(output_csv)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["product", "market", "price", "quantity_kg"]
    with open(out_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames, delimiter=";")
        writer.writeheader()
        writer.writerows(filtered)
    return len(filtered)


def average_price_by_product(csv_path: str | Path) -> dict[str, float]:
    """Calcule le prix moyen (arrondi à 2 décimales) pour chaque produit."""
    grouped: dict[str, list[int]] = {}
    for row in load_market_prices(csv_path):
        grouped.setdefault(row["product"], []).append(row["price"])

    return {
        product: round(sum(prices) / len(prices), 2)
        for product, prices in grouped.items()
    }
