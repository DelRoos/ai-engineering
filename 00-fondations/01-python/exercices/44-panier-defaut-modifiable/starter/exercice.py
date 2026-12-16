"""Exercice : éviter le piège des valeurs par défaut modifiables.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/44-panier-defaut-modifiable
"""


def add_item_to_basket(item: str, basket: list[str] | None = None) -> list[str]:
    """Ajoute un article à un panier sans partager de liste par défaut entre appels.

    Args:
        item: nom de l'article à ajouter.
        basket: panier existant ou None pour en créer un nouveau.

    Returns:
        Le panier contenant le nouvel article.
    """
    raise NotImplementedError("À toi de jouer : crée une nouvelle liste si basket is None.")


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
    # Contrôle fourni. Garde ces lignes.
    if quantity <= 0:
        raise ValueError("La quantité vendue doit être strictement positive.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : crée un dict si ledger is None, puis cumule quantity.")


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
    raise NotImplementedError("À toi de jouer : crée un set() si existing is None, puis ajoute new_tags.")
