"""Exercice : contrôler une boucle avec break, continue et else.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/22-filtrer-chercher-boucles
"""


def sum_valid_amounts(amounts_csv: str) -> int:
    """Additionne les montants positifs d'une chaîne CSV jusqu'à un éventuel 'STOP'.

    Les entrées vides ou <= 0 sont ignorées (continue).
    Le mot 'STOP' (insensible à la casse) arrête la lecture (break).

    Args:
        amounts_csv: montants séparés par des virgules (ex. "500, -50, 1000, STOP, 200").

    Returns:
        La somme des montants strictement positifs avant 'STOP'.
    """
    raise NotImplementedError("À toi de jouer : utilise continue et break dans ta boucle.")


def find_first_invalid_char(code: str) -> str:
    """Vérifie si un code promo ne contient que des caractères alphanumériques ou '-'.

    Utilise une boucle for avec break et else.

    Args:
        code: code promotionnel à contrôler.

    Returns:
        "Code valide" si tous les caractères sont autorisés,
        sinon "Caractère interdit : <caractère>".
    """
    raise NotImplementedError("À toi de jouer : utilise for, break et else.")
