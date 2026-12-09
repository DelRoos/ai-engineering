"""Solution de référence : contrôler une boucle avec break, continue et else.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    total = 0
    for raw_part in amounts_csv.split(","):
        part = raw_part.strip()
        if part == "":
            continue
        if part.upper() == "STOP":
            break
        amount = int(part)
        if amount < 0:
            continue
        total += amount
    return total


def find_first_invalid_char(code: str) -> str:
    """Vérifie si un code promo ne contient que des caractères alphanumériques ou '-'.

    Utilise une boucle for avec break et else.

    Args:
        code: code promotionnel à contrôler.

    Returns:
        "Code valide" si tous les caractères sont autorisés,
        sinon "Caractère interdit : <caractère>".
    """
    invalid_char = ""
    for char in code:
        if not (char.isalnum() or char == "-"):
            invalid_char = char
            break
    else:
        # Exécuté uniquement si la boucle s'est terminée sans break
        return "Code valide"
    return f"Caractère interdit : {invalid_char}"
