"""Exercice : conversion de saisies et ticket.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/09-conversion-saisie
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
    raise NotImplementedError("À toi de jouer : convertis la quantité en entier.")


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
    raise NotImplementedError("À toi de jouer : convertis les saisies et renvoie le total en texte.")
