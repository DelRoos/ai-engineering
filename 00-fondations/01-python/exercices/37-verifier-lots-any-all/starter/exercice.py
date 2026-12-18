"""Exercice : vérifier des lots et synthétiser avec any et all.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/37-verifier-lots-any-all
"""


def all_lots_valid(lots: list[dict[str, int]]) -> bool:
    """Vérifie que tous les lots ont une quantité > 0 et un prix unitaire >= 0.

    Args:
        lots: liste de dictionnaires contenant "quantity" et "unit_price".

    Returns:
        True si la liste est non vide et tous les lots sont valides, False sinon.
    """
    raise NotImplementedError("À toi de jouer : pense au cas de la liste vide et utilise all().")


def has_urgent_order(orders: list[dict], threshold: int) -> bool:
    """Indique s'il existe au moins une commande urgente d'au moins threshold FCFA.

    Args:
        orders: liste de dictionnaires avec les clés "amount" (int) et "urgent" (bool).
        threshold: montant minimal en FCFA (positif ou nul).

    Returns:
        True si au moins une commande est urgente et atteint le seuil, False sinon.

    Raises:
        ValueError: si threshold < 0.
    """
    # Contrôles fournis. Garde ces lignes.
    if threshold < 0:
        raise ValueError("Le seuil ne peut pas être négatif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : utilise any() sur les commandes.")


def summarize_stock_alerts(stock: dict[str, int], min_qty: int) -> tuple[bool, list[str]]:
    """Détecte les ruptures de stock et liste les produits sous le seuil min_qty.

    Args:
        stock: dictionnaire {produit: quantite}.
        min_qty: seuil minimal de stock souhaité (positif ou nul).

    Returns:
        Un tuple (alerte_rupture, produits_bas) où :
        - alerte_rupture vaut True si au moins un produit a une quantité <= 0 ;
        - produits_bas est la liste triée des produits dont la quantité < min_qty.

    Raises:
        ValueError: si min_qty < 0.
    """
    # Contrôles fournis. Garde ces lignes.
    if min_qty < 0:
        raise ValueError("min_qty ne peut pas être négatif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : combine any() et une compréhension triée.")
