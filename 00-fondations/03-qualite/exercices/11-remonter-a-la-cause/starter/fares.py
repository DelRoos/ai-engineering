"""Prix des billets au départ de Thiès (tarifs fictifs)."""

FARES = {"Dakar": 1_500, "Mbour": 1_200, "Tivaouane": 500, "Touba": 2_000}


def compute_price(town, tickets):
    """Renvoie le prix, en FCFA, de plusieurs billets pour une ville."""
    if tickets < 1:
        raise ValueError(f"nombre de billets interdit : {tickets}")
    return FARES[town] * tickets
