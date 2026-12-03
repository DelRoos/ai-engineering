"""Exercice : vérifier le type d'une donnée.

Complète les deux fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/03-diagnostic-types
"""


def get_type_name(value: object) -> str:
    """Renvoie le nom du type Python de la valeur reçue.

    Args:
        value: n'importe quelle valeur Python.

    Returns:
        Le nom du type (par exemple "int", "float", "str" ou "bool").
    """
    raise NotImplementedError("À toi de jouer : renvoie le nom du type de value.")


def is_valid_price(value: object) -> bool:
    """Vérifie qu'une valeur peut représenter un prix (int ou float, mais pas bool).

    Args:
        value: valeur saisie à contrôler.

    Returns:
        True si la valeur est un int ou un float (et pas un booléen), False sinon.
    """
    raise NotImplementedError("À toi de jouer : vérifie si value est un nombre valide.")
