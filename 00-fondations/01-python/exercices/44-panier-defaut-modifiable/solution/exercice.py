"""Solution de référence : éviter le piège des valeurs par défaut modifiables.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def add_item_to_basket(item: str, basket: list[str] | None = None) -> list[str]:
    """Ajoute un article à un panier sans partager de liste par défaut entre appels.

    Args:
        item: nom de l'article à ajouter.
        basket: panier existant ou None pour en créer un nouveau.

    Returns:
        Le panier contenant le nouvel article.
    """
    # On crée une nouvelle liste à chaque appel quand aucun panier n'est fourni
    if basket is None:
        basket = []
    basket.append(item)
    return basket


def register_sale(
    product: str,
    quantity: int,
    ledger: dict[str, int] | None = None,
) -> dict[str, int]:
    """Enregistre une vente dans un registre sans partager de dictionnaire par défaut.

    Args:
        product: nom du produit vendu.
        quantity: quantité vendue (strictement positive).
        ledger: registre existant ou None pour en créer un nouveau.

    Returns:
        Le registre mis à jour.

    Raises:
        ValueError: si quantity <= 0.
    """
    if quantity <= 0:
        raise ValueError("La quantité vendue doit être strictement positive.")

    if ledger is None:
        ledger = {}
    ledger[product] = ledger.get(product, 0) + quantity
    return ledger


def collect_tags(
    new_tags: list[str],
    existing: set[str] | None = None,
) -> set[str]:
    """Ajoute des étiquettes à un ensemble sans partager d'ensemble par défaut.

    Args:
        new_tags: liste de nouvelles étiquettes à ajouter.
        existing: ensemble existant ou None pour en créer un nouveau.

    Returns:
        L'ensemble contenant les étiquettes.
    """
    if existing is None:
        existing = set()
    existing.update(new_tags)
    return existing
