"""Solution de référence : numéroter le menu et calculer un panier avec enumerate et zip.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def format_menu(products: list[str]) -> list[str]:
    """Numérote chaque produit à partir de 1 sous la forme '1. Nom'.

    Args:
        products: liste des noms de produits disponibles à l'étal.

    Returns:
        Liste de chaînes numérotées à partir de 1.
    """
    lines: list[str] = []
    # start=1 évite d'ajouter + 1 manuellement à chaque tour
    for index, name in enumerate(products, start=1):
        lines.append(f"{index}. {name}")
    return lines


def cart_total(quantities: list[int], unit_prices: list[int]) -> int:
    """Calcule le montant total d'un panier en associant quantités et prix unitaires.

    Args:
        quantities: quantités commandées pour chaque article (>= 0).
        unit_prices: prix unitaires correspondants en FCFA (>= 0).

    Returns:
        La somme totale en FCFA.

    Raises:
        ValueError: si les deux listes n'ont pas la même longueur, ou si une valeur est négative.
    """
    if len(quantities) != len(unit_prices):
        raise ValueError("Les listes de quantités et de prix doivent avoir la même taille.")

    total = 0
    for qty, price in zip(quantities, unit_prices):
        if qty < 0 or price < 0:
            raise ValueError("Les quantités et les prix doivent être positifs ou nuls.")
        total += qty * price
    return total
