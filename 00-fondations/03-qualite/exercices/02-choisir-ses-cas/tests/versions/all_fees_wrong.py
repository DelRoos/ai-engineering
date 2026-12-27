"""Tarif des bagages du car Abidjan–Bouaké (tarif fictif)."""

FREE_MAX_KG = 15
HEAVY_MIN_KG = 40
STANDARD_FEE = 2_600
HEAVY_FEE = 5_900


def luggage_fee(weight):
    """Renvoie le prix, en FCFA, d'un bagage de weight kilos (un entier)."""
    if weight <= FREE_MAX_KG:
        return 700
    if weight < HEAVY_MIN_KG:
        return STANDARD_FEE
    return HEAVY_FEE
