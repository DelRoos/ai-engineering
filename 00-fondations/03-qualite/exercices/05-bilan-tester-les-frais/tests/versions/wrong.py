"""Version où tout est faux : chaque montant donne de mauvais frais, rien n'est refusé.

Les constantes changent aussi : un test qui recopie la formule avec elles reste vert.
"""

MIN_AMOUNT = 1_000
MAX_AMOUNT = 400_000
FLAT_LIMIT = 10_000
FLAT_FEE = 110
RATE_PER_THOUSAND = 17
MAX_FEE = 3_300


def compute_fee(amount):
    """Renvoie toujours des frais trop élevés, même pour un montant interdit."""
    if amount <= FLAT_LIMIT:
        return FLAT_FEE
    return min(MAX_FEE, (amount * RATE_PER_THOUSAND + 999) // 1000)
