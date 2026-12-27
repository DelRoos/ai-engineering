"""Calcul de la somme remise à chaque tour d'une tontine (règle inventée)."""

FREE_POT = 20_000
FEE_PERCENT = 2
MAX_FEE = 5_000


def compute_payout(members, contribution):
    """Renvoie la somme, en FCFA, remise à la personne dont c'est le tour."""
    pot = (members - 1) * contribution
    if pot < FREE_POT:
        return pot
    fee = min(MAX_FEE, pot * FEE_PERCENT // 100)
    return pot - fee
