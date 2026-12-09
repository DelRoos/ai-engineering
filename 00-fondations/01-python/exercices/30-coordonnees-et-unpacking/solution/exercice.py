"""Solution de référence : fiches de livraison avec des tuples et unpacking.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def create_lot(product: str, quantity: int, unit_price: int) -> tuple[str, int, int]:
    """Crée un tuple immuable représentant un lot de livraison.

    Args:
        product: nom du produit (non vide).
        quantity: quantité livrée (strictement positive).
        unit_price: prix unitaire en FCFA (positif ou nul).

    Returns:
        Un tuple (produit_nettoye, quantite, prix_unitaire).

    Raises:
        ValueError: si le produit est vide, quantity <= 0 ou unit_price < 0.
    """
    cleaned_product = product.strip()
    if not cleaned_product:
        raise ValueError("Le nom du produit ne doit pas être vide.")
    if quantity <= 0:
        raise ValueError("La quantité doit être strictement positive.")
    if unit_price < 0:
        raise ValueError("Le prix unitaire doit être positif ou nul.")
    return (cleaned_product, quantity, unit_price)


def lot_total(lot: tuple[str, int, int]) -> tuple[str, int]:
    """Calcule le montant total d'un lot en déballant le tuple.

    Args:
        lot: tuple (produit, quantite, prix_unitaire).

    Returns:
        Un tuple (produit, montant_total).
    """
    # On déballe les trois valeurs du tuple d'un seul coup
    product, quantity, unit_price = lot
    return (product, quantity * unit_price)


def unpack_summary(lots: list[tuple[str, int, int]]) -> tuple[int, int]:
    """Calcule la quantité totale et la valeur totale d'une liste de lots.

    Args:
        lots: liste de tuples (produit, quantite, prix_unitaire).

    Returns:
        Un tuple (quantite_totale, valeur_totale).
    """
    total_quantity = 0
    total_revenue = 0
    # On utilise _ pour ignorer le nom du produit lors du déballage
    for _, quantity, unit_price in lots:
        total_quantity += quantity
        total_revenue += quantity * unit_price
    return (total_quantity, total_revenue)
