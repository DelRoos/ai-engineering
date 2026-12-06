"""Solution de référence : nettoyer du texte et créer un code produit.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def clean_product_name(raw_name: str) -> str:
    """Nettoie un nom de produit saisi au marché.

    Enlève les espaces autour, remplace les tirets bas '_' par des espaces
    et met le texte en minuscules.

    Args:
        raw_name: nom brut du produit (ex. "  Beignet_Mil ").

    Returns:
        Le nom nettoyé en minuscules (ex. "beignet mil").
    """
    # On retire les espaces inutiles aux extrémités puis on remplace '_' et on passe en minuscules
    return raw_name.strip().replace("_", " ").lower()


def make_code(label: str) -> str:
    """Construit un code court à partir d'un libellé de produit.

    Le code a la forme : première lettre + dernière lettre en majuscules,
    suivies d'un tiret et de la longueur du libellé nettoyé (ex. "BT-7").

    Args:
        label: libellé du produit (ex. "beignet").

    Returns:
        Le code généré (ex. "BT-7").

    Raises:
        ValueError: si le libellé est vide ou ne contient que des espaces.
    """
    cleaned = label.strip().upper()
    if len(cleaned) == 0:
        raise ValueError("Le libellé du produit ne peut pas être vide.")
    # On assemble la première lettre, la dernière lettre et la longueur
    return f"{cleaned[0]}{cleaned[-1]}-{len(cleaned)}"
