"""Paiement d'un sac de cacao à la coopérative (règles inventées)."""

MAX_MOISTURE = 12
DRY_MOISTURE = 8
MOISTURE_CUT = 100
HEAVY_SACK = 60
HEAVY_BONUS = 2_000


def compute_payment(weight, grade, moisture):
    """Renvoie la somme, en FCFA, payée pour un sac de weight kg."""
    if moisture > MAX_MOISTURE:
        raise ValueError(f"sac trop humide : {moisture} %")
    price = 1_000
    if grade == 2:
        price = 800
    if moisture > DRY_MOISTURE:
        price = price - MOISTURE_CUT
    payment = weight * price
    if weight >= HEAVY_SACK:
        payment = payment + HEAVY_BONUS
    return payment
