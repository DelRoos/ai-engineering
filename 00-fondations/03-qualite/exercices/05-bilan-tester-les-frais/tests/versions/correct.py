"""Frais de transfert du guichet de Garoua (grille fictive)."""

MIN_AMOUNT = 1_000
MAX_AMOUNT = 400_000
FLAT_LIMIT = 10_000
FLAT_FEE = 100
RATE_PER_THOUSAND = 15
MAX_FEE = 3_000


def compute_fee(amount):
    """Renvoie les frais, en FCFA, pour un transfert de amount FCFA."""
    if amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise ValueError(f"montant hors limites : {amount} FCFA")
    # Le forfait s'applique jusqu'à 10 000 FCFA inclus.
    if amount <= FLAT_LIMIT:
        return FLAT_FEE
    # Des entiers seulement : on ajoute 999 pour arrondir au FCFA supérieur.
    fee = (amount * RATE_PER_THOUSAND + 999) // 1000
    # Les frais ne dépassent jamais le plafond.
    return min(MAX_FEE, fee)
