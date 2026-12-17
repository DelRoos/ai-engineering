"""Modèles de données pour la boutique de beignets de Sandaga."""

from __future__ import annotations


class Product:
    """Représente un produit vendu au marché de Sandaga."""

    def __init__(self, name: str, unit_price: int) -> None:
        raise NotImplementedError("À toi de jouer : valide et stocke name et unit_price.")
