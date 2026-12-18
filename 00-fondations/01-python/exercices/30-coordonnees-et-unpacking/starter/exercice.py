"""Exercice : fiches de livraison avec des tuples et unpacking.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/30-coordonnees-et-unpacking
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
    # Contrôles fournis. Garde ces lignes.
    cleaned_product = product.strip()
    if not cleaned_product:
        raise ValueError("Le nom du produit ne doit pas être vide.")
    if quantity <= 0:
        raise ValueError("La quantité doit être strictement positive.")
    if unit_price < 0:
        raise ValueError("Le prix unitaire doit être positif ou nul.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : valide les valeurs et renvoie un tuple.")


def lot_total(lot: tuple[str, int, int]) -> tuple[str, int]:
    """Calcule le montant total d'un lot en déballant le tuple.

    Args:
        lot: tuple (produit, quantite, prix_unitaire).

    Returns:
        Un tuple (produit, montant_total).
    """
    raise NotImplementedError("À toi de jouer : déballe le tuple lot.")


def unpack_summary(lots: list[tuple[str, int, int]]) -> tuple[int, int]:
    """Calcule la quantité totale et la valeur totale d'une liste de lots.

    Args:
        lots: liste de tuples (produit, quantite, prix_unitaire).

    Returns:
        Un tuple (quantite_totale, valeur_totale).
    """
    raise NotImplementedError("À toi de jouer : parcours lots en déballant chaque tuple.")
