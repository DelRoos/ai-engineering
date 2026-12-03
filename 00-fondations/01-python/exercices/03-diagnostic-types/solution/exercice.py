"""Solution de référence : vérifier le type d'une donnée.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def get_type_name(value: object) -> str:
    """Renvoie le nom du type Python de la valeur reçue.

    Args:
        value: n'importe quelle valeur Python.

    Returns:
        Le nom du type (par exemple "int", "float", "str" ou "bool").
    """
    # type(value) renvoie la classe de la valeur ; __name__ donne son nom en texte.
    return type(value).__name__


def is_valid_price(value: object) -> bool:
    """Vérifie qu'une valeur peut représenter un prix (int ou float, mais pas bool).

    Args:
        value: valeur saisie à contrôler.

    Returns:
        True si la valeur est un int ou un float (et pas un booléen), False sinon.
    """
    # En Python, bool hérite de int : on exclut donc explicitement les booléens.
    return isinstance(value, (int, float)) and not isinstance(value, bool)
