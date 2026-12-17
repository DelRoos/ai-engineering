"""Synthèse des ventes journalières de la boutique."""

from __future__ import annotations

from .models import Product
from .pricing import calculate_line_total


def daily_summary(sales: list[tuple[Product, int]]) -> dict[str, int]:
    """Calcule le nombre total d'articles vendus et la recette en FCFA."""
    if not sales:
        raise ValueError("La liste des ventes ne peut pas être vide.")
    items_sold = 0
    total_fcfa = 0
    for product, quantity in sales:
        line_total = calculate_line_total(product, quantity)
        items_sold += quantity
        total_fcfa += line_total
    return {"items_sold": items_sold, "total_fcfa": total_fcfa}
