"""Modèles de données pour la boutique de beignets de Sandaga."""

from __future__ import annotations


class Product:
    """Représente un produit vendu au marché de Sandaga."""

    def __init__(self, name: str, unit_price: int) -> None:
        # Vérifie que le nom est non vide et que le prix est strictement positif
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Le nom du produit ne peut pas être vide.")
        if unit_price <= 0:
            raise ValueError("Le prix unitaire doit être strictement positif.")
        self.name = cleaned_name
        self.unit_price = unit_price
