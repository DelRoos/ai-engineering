"""Solution de référence : mettre en forme un ticket avec les f-strings.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def format_amount_fcfa(amount: float) -> str:
    """Formate un montant en FCFA avec séparateur de milliers et sans décimales.

    Args:
        amount: montant en francs CFA (ex. 12500 ou 12500.0).

    Returns:
        Le montant formaté suivi de " FCFA" (ex. "12,500 FCFA").
    """
    return f"{amount:,.0f} FCFA"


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
    if quantity < 0 or unit_price < 0:
        raise ValueError("La quantité et le prix unitaire doivent être positifs ou nuls.")
    total = quantity * unit_price
    # Alignement à gauche (<12), à droite (>3), 2 décimales (.2f) et milliers (,.0f)
    line_1 = f"Produit : {product:<12} | Qté : {quantity:>3}"
    line_2 = f"Prix u. : {unit_price:.2f} FCFA"
    line_3 = f"Total   : {total:,.0f} FCFA"
    return f"{line_1}\n{line_2}\n{line_3}"
