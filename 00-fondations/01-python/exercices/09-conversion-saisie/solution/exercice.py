"""Solution de référence : conversion de saisies et ticket.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def parse_quantity(raw_quantity: str) -> int:
    """Convertit une quantité saisie en texte vers un entier positif ou nul.

    Args:
        raw_quantity: texte saisi par l'utilisateur (ex. "12").

    Returns:
        La quantité convertie en entier.

    Raises:
        ValueError: si le texte n'est pas un entier valide ou est négatif.
    """
    try:
        quantity = int(raw_quantity.strip())
    except ValueError as exc:
        raise ValueError(f"Quantité invalide : {raw_quantity!r}") from exc
    if quantity < 0:
        raise ValueError(f"La quantité ne peut pas être négative : {quantity}")
    return quantity


def format_line_total(raw_price: str, raw_quantity: str) -> str:
    """Calcule le total d'une ligne de commande à partir de deux saisies texte.

    Args:
        raw_price: prix unitaire saisi en texte (ex. "150.5").
        raw_quantity: quantité saisie en texte (ex. "4").

    Returns:
        Le montant total arrondi à 2 décimales, converti en chaîne de caractères.

    Raises:
        ValueError: si le prix ou la quantité est invalide ou négatif.
    """
    try:
        unit_price = float(raw_price.strip())
    except ValueError as exc:
        raise ValueError(f"Prix invalide : {raw_price!r}") from exc
    if unit_price < 0:
        raise ValueError(f"Le prix ne peut pas être négatif : {unit_price}")
    quantity = parse_quantity(raw_quantity)
    total = round(unit_price * quantity, 2)
    return str(total)
