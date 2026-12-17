"""Exercice : lecture, filtrage et export de prix de marché en CSV.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/59-analyse-marche-csv
"""

from pathlib import Path
from typing import Any


def load_market_prices(csv_path: str | Path) -> list[dict[str, Any]]:
    """Lit un fichier CSV (séparateur ';', UTF-8) et convertit les types numériques."""
    raise NotImplementedError("À toi de jouer : utilise csv.DictReader avec delimiter=';'.")


def export_expensive_products(
    csv_path: str | Path,
    output_csv: str | Path,
    min_price: int,
) -> int:
    """Exporte dans un nouveau CSV les produits dont price >= min_price."""
    raise NotImplementedError("À toi de jouer : filtre les lignes et écris avec csv.DictWriter.")


def average_price_by_product(csv_path: str | Path) -> dict[str, float]:
    """Calcule le prix moyen (arrondi à 2 décimales) pour chaque produit."""
    raise NotImplementedError("À toi de jouer : regroupe les prix par produit et calcule la moyenne.")
