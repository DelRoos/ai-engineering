"""Synthèse des ventes journalières de la boutique."""

from __future__ import annotations

from .models import Product
from .pricing import calculate_line_total  # noqa: F401


def daily_summary(sales: list[tuple[Product, int]]) -> dict[str, int]:
    """Calcule le nombre total d'articles vendus et la recette en FCFA."""
    raise NotImplementedError("À toi de jouer : calcule la synthèse des ventes.")
