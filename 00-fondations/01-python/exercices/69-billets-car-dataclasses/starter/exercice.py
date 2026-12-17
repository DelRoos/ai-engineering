"""Exercice : billets de car et manifestes avec dataclasses.

Complète les deux dataclasses ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/69-billets-car-dataclasses
"""

from dataclasses import asdict, dataclass, field


@dataclass(frozen=True)
class BusTicket:
    """Billet de car en lecture seule entre deux villes."""

    reference: str
    route: str
    price: int
    express: bool = False

    def label(self) -> str:
        """Renvoie une étiquette lisible du billet."""
        raise NotImplementedError(
            "À toi de jouer : renvoie '[Express] <ref> - <route> (<price> FCFA)' ou '<ref> - <route> (<price> FCFA)'."
        )


@dataclass
class TripManifest:
    """Manifeste regroupant les billets d'un départ."""

    driver: str
    route: str
    tickets: list[BusTicket] = field(default_factory=list)

    def add_ticket(self, ticket: BusTicket) -> None:
        """Ajoute un billet au manifeste après vérification du type."""
        raise NotImplementedError(
            "À toi de jouer : vérifie isinstance(ticket, BusTicket) sinon TypeError, puis ajoute à self.tickets."
        )

    def total_revenue(self) -> int:
        """Calcule la recette totale du départ en FCFA."""
        raise NotImplementedError(
            "À toi de jouer : additionne les prix des billets dans self.tickets."
        )

    def to_dict(self) -> dict:
        """Exporte le manifeste et ses billets sous forme de dictionnaire."""
        raise NotImplementedError(
            "À toi de jouer : utilise asdict(self) du module dataclasses."
        )
