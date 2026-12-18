"""Exercice : ticket de caisse avec les f-strings.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/13-ticket-fstring
"""


def format_amount_fcfa(amount: float) -> str:
    """Formate un montant en FCFA avec séparateur de milliers et sans décimales.

    Args:
        amount: montant en francs CFA (ex. 12500 ou 12500.0).

    Returns:
        Le montant formaté suivi de " FCFA" (ex. "12,500 FCFA").
    """
    raise NotImplementedError("À toi de jouer : formate le montant avec :,.0f.")


def format_receipt(product: str, quantity: int, unit_price: float) -> str:
    """Génère un ticket de caisse sur 3 lignes avec alignement et formatage.

    Args:
        product: nom du produit (ex. "Beignets").
        quantity: quantité achetée (entier >= 0).
        unit_price: prix unitaire en FCFA (nombre >= 0).

    Returns:
        Le ticket sur 3 lignes séparées par '\\n'.

    Raises:
        ValueError: si la quantité ou le prix unitaire est négatif.
    """
    # Contrôles fournis. Garde ces lignes.
    if quantity < 0 or unit_price < 0:
        raise ValueError("La quantité et le prix unitaire doivent être positifs ou nuls.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : assemble les 3 lignes avec les f-strings.")
