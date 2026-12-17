"""Solution de référence : véhicules de livraison et héritage."""


class DeliveryVehicle:
    """Véhicule de livraison urbaine de base."""

    def __init__(self, plate: str, max_load_kg: int) -> None:
        """Initialise la plaque, la charge maximale et l'historique."""
        if max_load_kg <= 0:
            raise ValueError("La charge maximale doit être strictement positive.")
        self.plate = plate
        self.max_load_kg = max_load_kg
        self.deliveries: list[str] = []

    def can_carry(self, weight_kg: int) -> bool:
        """Indique si le véhicule peut transporter un colis de ce poids."""
        if weight_kg < 0:
            raise ValueError("Le poids du colis ne peut pas être négatif.")
        return weight_kg <= self.max_load_kg

    def delivery_fee(self, distance_km: float) -> int:
        """Calcule les frais de livraison standard en FCFA."""
        if distance_km < 0:
            raise ValueError("La distance ne peut pas être négative.")
        return round(500 + 150 * distance_km)

    def register_delivery(self, destination: str) -> None:
        """Enregistre une destination livrée dans l'historique."""
        cleaned = destination.strip()
        if not cleaned:
            raise ValueError("La destination ne peut pas être vide.")
        self.deliveries.append(cleaned)


class Motorbike(DeliveryVehicle):
    """Moto-cargo adaptée aux rues encombrées."""

    def __init__(
        self, plate: str, max_load_kg: int, helmet_included: bool = True
    ) -> None:
        """Initialise la moto-cargo en appelant le constructeur parent."""
        super().__init__(plate, max_load_kg)
        self.helmet_included = helmet_included

    def delivery_fee(self, distance_km: float) -> int:
        """Calcule le tarif réduit de la moto-cargo en FCFA."""
        if distance_km < 0:
            raise ValueError("La distance ne peut pas être négative.")
        return round(300 + 100 * distance_km)


class RefrigeratedVan(DeliveryVehicle):
    """Camionnette réfrigérée pour produits frais et médicaments."""

    def __init__(self, plate: str, max_load_kg: int, min_temp_c: float) -> None:
        """Initialise la camionnette avec sa température minimale."""
        super().__init__(plate, max_load_kg)
        self.min_temp_c = min_temp_c

    def delivery_fee(self, distance_km: float) -> int:
        """Ajoute un supplément chaîne du froid de 1000 FCFA au tarif de base."""
        return super().delivery_fee(distance_km) + 1000
