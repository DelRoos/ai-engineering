"""Solution de référence : bilan des ventes en parcourant un dictionnaire.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def total_revenue(sales: dict[str, int]) -> int:
    """Calcule le chiffre d'affaires total à partir des ventes par produit.

    Args:
        sales: dictionnaire {produit: montant_total_fcfa}.

    Returns:
        La somme des montants en FCFA (0 si le dictionnaire est vide).
    """
    total = 0
    for amount in sales.values():
        total += amount
    return total


def best_selling_product(sales: dict[str, int]) -> str:
    """Renvoie le nom du produit ayant généré le plus grand montant de ventes.

    En cas d'égalité, renvoie le premier produit rencontré dans le dictionnaire.

    Args:
        sales: dictionnaire non vide {produit: montant_total_fcfa}.

    Returns:
        Le nom du produit le plus rentable.

    Raises:
        ValueError: si le dictionnaire sales est vide.
    """
    if not sales:
        raise ValueError("Le dictionnaire des ventes ne doit pas être vide.")
    best_product = ""
    best_amount: int | None = None
    for product, amount in sales.items():
        if best_amount is None or amount > best_amount:
            best_product = product
            best_amount = amount
    return best_product


def filter_above_threshold(sales: dict[str, int], min_amount: int) -> dict[str, int]:
    """Filtre les produits dont le montant des ventes atteint au moins min_amount.

    Args:
        sales: dictionnaire {produit: montant_total_fcfa}.
        min_amount: seuil minimal en FCFA (>= 0).

    Returns:
        Un nouveau dictionnaire contenant uniquement les produits >= min_amount.

    Raises:
        ValueError: si min_amount est négatif.
    """
    if min_amount < 0:
        raise ValueError("Le seuil minimal doit être positif ou nul.")
    filtered: dict[str, int] = {}
    for product, amount in sales.items():
        if amount >= min_amount:
            filtered[product] = amount
    return filtered
