"""Solution de référence : colis de gare avec __str__, __repr__, __eq__ et __len__."""


class Parcel:
    """Colis expédié depuis la gare routière d'Adjamé."""

    def __init__(self, city: str, fee: int) -> None:
        clean_city = city.strip()
        if not clean_city:
            raise ValueError("La ville de destination ne peut pas être vide.")
        if fee <= 0:
            raise ValueError("Le tarif d'expédition doit être strictement positif.")

        self.city = clean_city
        self.fee = fee

    def __repr__(self) -> str:
        return f"Parcel({self.city!r}, {self.fee!r})"

    def __str__(self) -> str:
        return f"Colis vers {self.city} ({self.fee} FCFA)"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Parcel):
            return NotImplemented
        return (self.city, self.fee) == (other.city, other.fee)


class ParcelBatch:
    """Lot de colis confié à un chauffeur."""

    def __init__(self, driver: str, parcels: list[Parcel] | None = None) -> None:
        clean_driver = driver.strip()
        if not clean_driver:
            raise ValueError("Le nom du chauffeur ne peut pas être vide.")

        self.driver = clean_driver
        self.parcels: list[Parcel] = [] if parcels is None else list(parcels)

    def add(self, parcel: Parcel) -> None:
        """Ajoute un colis au lot après vérification de son type."""
        if not isinstance(parcel, Parcel):
            raise TypeError("Un objet Parcel est attendu.")
        self.parcels.append(parcel)

    def __len__(self) -> int:
        return len(self.parcels)

    def total_fees(self) -> int:
        """Renvoie la somme des tarifs des colis du lot."""
        return sum(parcel.fee for parcel in self.parcels)

    def __str__(self) -> str:
        return f"Lot de {self.driver} : {len(self)} colis ({self.total_fees()} FCFA)"
