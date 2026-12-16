"""Exercice : gérer un stock avec des fonctions pures et sans variable globale.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/45-stock-portee-fonctions-pures
"""


def apply_restock(stock: dict[str, int], product: str, quantity: int) -> dict[str, int]:
    """Renvoie un nouveau stock après réapprovisionnement, sans modifier l'original.

    Args:
        stock: dictionnaire associant chaque produit à sa quantité en stock.
        product: nom du produit réapprovisionné.
        quantity: quantité ajoutée (positive ou nulle).

    Returns:
        Nouveau dictionnaire de stock mis à jour.

    Raises:
        ValueError: si quantity < 0.
    """
    # Contrôle fourni. Garde ces lignes.
    if quantity < 0:
        raise ValueError("La quantité ajoutée ne peut pas être négative.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : copie stock avant d'ajouter quantity.")


def filter_low_stock(stock: dict[str, int], threshold: int) -> dict[str, int]:
    """Renvoie les produits dont le stock est strictement inférieur au seuil.

    Args:
        stock: dictionnaire des quantités en stock.
        threshold: seuil d'alerte (positif ou nul).

    Returns:
        Nouveau dictionnaire contenant uniquement les produits sous le seuil.

    Raises:
        ValueError: si threshold < 0.
    """
    # Contrôle fourni. Garde ces lignes.
    if threshold < 0:
        raise ValueError("Le seuil ne peut pas être négatif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : filtre les produits avec qty < threshold.")


def simulate_sales(
    stock: dict[str, int],
    sales: list[tuple[str, int]],
) -> tuple[dict[str, int], int]:
    """Simule une série de ventes sans modifier les entrées.

    Args:
        stock: dictionnaire initial des quantités en stock.
        sales: liste de couples (produit, quantite_demandee).

    Returns:
        Tuple (nouveau_stock, total_unites_vendues).

    Raises:
        ValueError: si une quantité demandée est négative.
    """
    # Contrôle fourni. Garde ces lignes.
    for _, quantity in sales:
        if quantity < 0:
            raise ValueError("Une quantité vendue ne peut pas être négative.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : travaille sur une copie de stock et renvoie (updated, total_sold).")
