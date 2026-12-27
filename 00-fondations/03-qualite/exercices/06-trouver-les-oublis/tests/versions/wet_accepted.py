"""Version fausse : un sac trop humide est accepté. Les deux prix sont faux aussi.

Les prix servent à juger les deux tests donnés, sans lancer pytest une fois de plus.
"""

MAX_MOISTURE = 12
DRY_MOISTURE = 8
MOISTURE_CUT = 100
HEAVY_SACK = 60
HEAVY_BONUS = 2_000


def compute_payment(weight, grade, moisture):
    """Renvoie la somme, en FCFA, payée pour un sac de weight kg."""
    price = 1_050
    if grade == 2:
        price = 850
    if moisture > DRY_MOISTURE:
        price = price - MOISTURE_CUT
    payment = weight * price
    if weight >= HEAVY_SACK:
        payment = payment + HEAVY_BONUS
    return payment
