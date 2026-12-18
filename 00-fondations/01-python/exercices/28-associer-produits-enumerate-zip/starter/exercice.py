"""Exercice : numéroter le menu et calculer un panier avec enumerate et zip.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/28-associer-produits-enumerate-zip
"""


def format_menu(products: list[str]) -> list[str]:
    """Numérote chaque produit à partir de 1 sous la forme '1. Nom'.

    Args:
        products: liste des noms de produits disponibles à l'étal.

    Returns:
        Liste de chaînes numérotées à partir de 1.
    """
    raise NotImplementedError("À toi de jouer : utilise enumerate(products, start=1).")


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
        raise ValueError("Les deux listes doivent avoir la même taille.")
    if any(q < 0 for q in quantities) or any(p < 0 for p in unit_prices):
        raise ValueError("Une quantité ou un prix est négatif.")
    raise NotImplementedError("À toi de calculer le total avec zip.")
