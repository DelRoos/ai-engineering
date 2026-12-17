"""Exercice : colis de gare avec __str__, __repr__, __eq__ et __len__.

Complète les classes ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/68-colis-gare-methodes-speciales
"""


class Parcel:
    """Colis expédié depuis la gare routière d'Adjamé."""

    def __init__(self, city: str, fee: int) -> None:
        raise NotImplementedError(
            "À toi de jouer : valide city et fee puis initialise self.city et self.fee."
        )

    def __repr__(self) -> str:
        raise NotImplementedError(
            "À toi de jouer : renvoie f'Parcel({self.city!r}, {self.fee!r})'."
        )

    def __str__(self) -> str:
        raise NotImplementedError(
            "À toi de jouer : renvoie 'Colis vers <city> (<fee> FCFA)'."
        )

    def __eq__(self, other: object) -> bool:
        raise NotImplementedError(
            "À toi de jouer : renvoie NotImplemented si other n'est pas un Parcel, sinon compare city et fee."
        )


class ParcelBatch:
    """Lot de colis confié à un chauffeur."""

    def __init__(self, driver: str, parcels: list[Parcel] | None = None) -> None:
        raise NotImplementedError(
            "À toi de jouer : valide driver et initialise self.parcels avec une nouvelle liste."
        )

    def add(self, parcel: Parcel) -> None:
        """Ajoute un colis au lot après vérification de son type."""
        raise NotImplementedError(
            "À toi de jouer : vérifie isinstance(parcel, Parcel) sinon TypeError, puis ajoute à self.parcels."
        )

    def __len__(self) -> int:
        raise NotImplementedError(
            "À toi de jouer : renvoie le nombre de colis dans self.parcels."
        )

    def total_fees(self) -> int:
        """Renvoie la somme des tarifs des colis du lot."""
        raise NotImplementedError(
            "À toi de jouer : additionne les attributs fee de chaque colis."
        )

    def __str__(self) -> str:
        raise NotImplementedError(
            "À toi de jouer : renvoie 'Lot de <driver> : <len> colis (<total> FCFA)'."
        )
