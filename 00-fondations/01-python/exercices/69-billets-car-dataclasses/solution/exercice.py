"""Solution de référence : billets de car et manifestes avec dataclasses."""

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
        prefix = "[Express] " if self.express else ""
        return f"{prefix}{self.reference} - {self.route} ({self.price} FCFA)"


@dataclass
class TripManifest:
    """Manifeste regroupant les billets d'un départ."""

    driver: str
    route: str
    tickets: list[BusTicket] = field(default_factory=list)

    def add_ticket(self, ticket: BusTicket) -> None:
        """Ajoute un billet au manifeste après vérification du type."""
        if not isinstance(ticket, BusTicket):
            raise TypeError("Un objet BusTicket est attendu.")
        self.tickets.append(ticket)

    def total_revenue(self) -> int:
        """Calcule la recette totale du départ en FCFA."""
        return sum(ticket.price for ticket in self.tickets)

    def to_dict(self) -> dict:
        """Exporte le manifeste et ses billets sous forme de dictionnaire."""
        return asdict(self)
