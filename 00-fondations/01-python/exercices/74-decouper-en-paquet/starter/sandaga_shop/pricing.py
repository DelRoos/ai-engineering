"""Calculs de prix et mise en forme en francs CFA."""

from __future__ import annotations

from .models import Product


def calculate_line_total(
    product: Product, quantity: int, discount_percent: float = 0.0
) -> int:
    """Calcule le montant d'une ligne de vente après remise éventuelle."""
    raise NotImplementedError("À toi de jouer : calcule le total de la ligne.")


def format_fcfa(amount: int) -> str:
    """Formate un montant entier avec des espaces comme séparateurs de milliers."""
    raise NotImplementedError("À toi de jouer : formate le montant en FCFA.")
