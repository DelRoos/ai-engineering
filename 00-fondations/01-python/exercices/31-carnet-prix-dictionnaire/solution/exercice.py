"""Solution de référence : carnet des prix avec un dictionnaire.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def get_price(catalog: dict[str, int], product: str, default: int = 0) -> int:
    """Renvoie le prix d'un produit ou une valeur par défaut s'il est absent.

    Args:
        catalog: dictionnaire {produit: prix_fcfa}.
        product: nom du produit recherché.
        default: prix renvoyé si le produit n'est pas dans catalog (>= 0).

    Returns:
        Le prix du produit ou default.

    Raises:
        ValueError: si default est négatif.
    """
    if default < 0:
        raise ValueError("Le prix par défaut doit être positif ou nul.")
    return catalog.get(product, default)


def register_default_product(catalog: dict[str, int], product: str, price: int) -> int:
    """Enregistre un produit uniquement s'il n'existe pas encore dans le catalogue.

    Args:
        catalog: dictionnaire {produit: prix_fcfa} (modifié sur place si absent).
        product: nom du produit (non vide).
        price: prix en FCFA à enregistrer si le produit est absent (>= 0).

    Returns:
        Le prix final du produit dans le catalogue.

    Raises:
        ValueError: si product est vide ou si price est négatif.
    """
    if not product.strip():
        raise ValueError("Le nom du produit ne doit pas être vide.")
    if price < 0:
        raise ValueError("Le prix doit être positif ou nul.")
    # setdefault ajoute la clé seulement si elle n'existe pas encore
    return catalog.setdefault(product, price)


def apply_price_updates(
    catalog: dict[str, int], updates: dict[str, int]
) -> dict[str, int]:
    """Renvoie un nouveau catalogue avec les mises à jour de prix appliquées.

    Args:
        catalog: dictionnaire initial {produit: prix_fcfa}.
        updates: dictionnaire des nouveaux prix ou nouveaux produits.

    Returns:
        Un nouveau dictionnaire mis à jour (catalog n'est pas modifié).

    Raises:
        ValueError: si un prix dans updates est négatif.
    """
    for price in updates.values():
        if price < 0:
            raise ValueError("Les prix mis à jour doivent être positifs ou nuls.")
    updated = catalog.copy()
    updated.update(updates)
    return updated
