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
    # Remplace None par le type de value.
    kind = None
    if kind is None:
        raise NotImplementedError("Remplace None par le type de value dans kind.")
    return kind.__name__


def is_valid_price(value: object) -> bool:
    """Vérifie qu'une valeur peut représenter un prix (int ou float, mais pas bool).

    Args:
        value: valeur saisie à contrôler.

    Returns:
        True si la valeur est un int ou un float (et pas un booléen), False sinon.
    """
    # Remplace None par le résultat du test numérique.
    numeric = None
    # Le cadre fourni écarte les booléens.
    return numeric and not isinstance(value, bool)
