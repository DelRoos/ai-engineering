"""Solution de référence : l'affiche de l'étal de Fatou.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def format_stall_sign(product: str, price_fcfa: int, quantity: int) -> str:
    """Construit le texte de deux lignes affiché sur l'étal de Fatou.

    Args:
        product: nom du produit vendu.
        price_fcfa: prix unitaire en FCFA.
        quantity: nombre d'unités disponibles sur l'étal.

    Returns:
        Une chaîne de deux lignes présentant le produit, son prix et son stock.
    """
    # On prépare séparément chaque ligne de l'affiche pour garder le code lisible.
    first_line = f"Produit : {product}"
    second_line = f"Prix : {price_fcfa} FCFA | Stock : {quantity}"
    return first_line + "\n" + second_line
