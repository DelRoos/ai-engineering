"""Exercice : véhicules de livraison et héritage.

Complète les trois classes ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/70-vehicules-livraison-heritage
"""


class DeliveryVehicle:
    """Véhicule de livraison urbaine de base."""

    def __init__(self, plate: str, max_load_kg: int) -> None:
        """Initialise la plaque, la charge maximale et l'historique."""
        raise NotImplementedError(
            "À toi de jouer : vérifie max_load_kg > 0 sinon ValueError, puis initialise plate, max_load_kg et deliveries."
        )

    def can_carry(self, weight_kg: int) -> bool:
        """Indique si le véhicule peut transporter un colis de ce poids."""
        raise NotImplementedError(
            "À toi de jouer : refuse weight_kg < 0 avec ValueError, sinon compare à self.max_load_kg."
        )

    def delivery_fee(self, distance_km: float) -> int:
        """Calcule les frais de livraison standard en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : refuse distance_km < 0 avec ValueError, sinon renvoie round(500 + 150 * distance_km)."
        )

    def register_delivery(self, destination: str) -> None:
        """Enregistre une destination livrée dans l'historique."""
        raise NotImplementedError(
            "À toi de jouer : nettoie destination avec .strip(), refuse si vide, sinon ajoute à self.deliveries."
        )


class Motorbike(DeliveryVehicle):
    """Moto-cargo adaptée aux rues encombrées."""

    def __init__(
        self, plate: str, max_load_kg: int, helmet_included: bool = True
    ) -> None:
        """Initialise la moto-cargo en appelant le constructeur parent."""
        raise NotImplementedError(
            "À toi de jouer : appelle super().__init__(plate, max_load_kg) et stocke self.helmet_included."
        )

    def delivery_fee(self, distance_km: float) -> int:
        """Calcule le tarif réduit de la moto-cargo en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : refuse distance_km < 0 avec ValueError, sinon renvoie round(300 + 100 * distance_km)."
        )


class RefrigeratedVan(DeliveryVehicle):
    """Camionnette réfrigérée pour produits frais et médicaments."""

    def __init__(self, plate: str, max_load_kg: int, min_temp_c: float) -> None:
        """Initialise la camionnette avec sa température minimale."""
        raise NotImplementedError(
            "À toi de jouer : appelle super().__init__(plate, max_load_kg) et stocke self.min_temp_c."
        )

    def delivery_fee(self, distance_km: float) -> int:
        """Ajoute un supplément chaîne du froid de 1000 FCFA au tarif de base."""
        raise NotImplementedError(
            "À toi de jouer : appelle super().delivery_fee(distance_km) et ajoute 1000."
        )
