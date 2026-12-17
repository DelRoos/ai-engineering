"""Calculs de prix et mise en forme en francs CFA."""

from __future__ import annotations

from .models import Product


def calculate_line_total(
    product: Product, quantity: int, discount_percent: float = 0.0
) -> int:
    """Calcule le montant d'une ligne de vente après remise éventuelle."""
    if not isinstance(product, Product):
        raise TypeError("product doit être une instance de Product.")
    if quantity <= 0:
        raise ValueError("La quantité doit être strictement positive.")
    if discount_percent < 0.0 or discount_percent > 50.0:
        raise ValueError("La remise doit être comprise entre 0 et 50 %.")
    raw_total = product.unit_price * quantity
    return round(raw_total * (1.0 - discount_percent / 100.0))


def format_fcfa(amount: int) -> str:
    """Formate un montant entier avec des espaces comme séparateurs de milliers."""
    if amount < 0:
        raise ValueError("Le montant ne peut pas être négatif.")
    return f"{amount:,} FCFA".replace(",", " ")
