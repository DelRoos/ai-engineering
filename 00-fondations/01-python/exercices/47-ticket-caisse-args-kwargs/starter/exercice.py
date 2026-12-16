"""Exercice : calculer un ticket de caisse avec *args, **kwargs et paramètres spéciaux.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/47-ticket-caisse-args-kwargs
"""


def sum_items(*prices: float) -> float:
    """Calcule la somme d'un nombre variable de prix.

    Args:
        *prices: prix des articles (au moins un, chacun >= 0).

    Returns:
        Total des prix arrondi à 2 décimales.

    Raises:
        ValueError: si aucun prix n'est fourni ou si un prix est négatif.
    """
    # Contrôles fournis. Garde ces lignes.
    if not prices:
        raise ValueError("Il faut fournir au moins un prix.")
    for price in prices:
        if price < 0:
            raise ValueError("Chaque prix doit être positif ou nul.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule round(sum(prices), 2).")


def apply_checkout_options(
    subtotal: float,
    /,
    *,
    discount: float = 0.0,
    delivery_fee: float = 0.0,
) -> float:
    """Applique une remise et des frais de livraison à un sous-total.

    Args:
        subtotal: sous-total de la commande (positionnel uniquement, >= 0).
        discount: remise en monnaie locale (nommé uniquement, entre 0 et subtotal).
        delivery_fee: frais de livraison (nommé uniquement, >= 0).

    Returns:
        Montant final arrondi à 2 décimales.

    Raises:
        ValueError: si subtotal < 0, discount < 0, discount > subtotal ou delivery_fee < 0.
    """
    # Contrôles fournis. Garde ces lignes.
    if subtotal < 0:
        raise ValueError("Le sous-total ne peut pas être négatif.")
    if discount < 0 or discount > subtotal:
        raise ValueError("La remise doit être comprise entre 0 et le sous-total.")
    if delivery_fee < 0:
        raise ValueError("Les frais de livraison ne peuvent pas être négatifs.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule subtotal - discount + delivery_fee.")


def format_receipt(
    customer: str,
    *items: tuple[str, float],
    **metadata: str,
) -> dict[str, object]:
    """Construit le dictionnaire récapitulatif d'un ticket de caisse.

    Args:
        customer: nom du client (non vide).
        *items: paires (libellé, prix) des articles achetés.
        **metadata: informations complémentaires (ville, mode de paiement...).

    Returns:
        Dictionnaire contenant 'customer', 'item_count', 'total' et 'metadata'.

    Raises:
        ValueError: si customer est vide ou si un prix d'article est négatif.
    """
    # Contrôle fourni. Garde ces lignes.
    cleaned_customer = customer.strip()
    if not cleaned_customer:
        raise ValueError("Le nom du client ne peut pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : additionne les prix et renvoie le dictionnaire.")
