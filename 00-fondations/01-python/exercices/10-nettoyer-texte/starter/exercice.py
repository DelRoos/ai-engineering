"""Exercice : nettoyer du texte et créer un code produit.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/10-nettoyer-texte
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
    raise NotImplementedError("À toi de jouer : nettoie le nom du produit.")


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
    # Contrôles fournis. Garde ces lignes.
    cleaned = label.strip().upper()
    if len(cleaned) == 0:
        raise ValueError("Le libellé du produit ne peut pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : construis le code à partir des indices et de len().")
