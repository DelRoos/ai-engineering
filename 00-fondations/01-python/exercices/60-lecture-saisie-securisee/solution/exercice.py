"""Solution de référence : lecture et calculs sécurisés sur des saisies.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from typing import Any


def parse_int_or_default(text: Any, default: int = 0) -> int:
    """Convertit text en entier, ou renvoie default si la conversion échoue."""
    try:
        # Si text n'est pas une chaîne (ex. None), strip() lève AttributeError.
        cleaned = text.strip() if isinstance(text, str) else text
        return int(cleaned)
    except (ValueError, TypeError):
        return default


def safe_unit_price(
    total_amount: float | str,
    quantity: float | str,
) -> float | None:
    """Calcule le prix unitaire arrondi à 2 décimales, ou None en cas d'erreur."""
    result: float | None = None
    try:
        total = float(total_amount)
        qty = float(quantity)
        result = round(total / qty, 2)
    except (ValueError, TypeError, ZeroDivisionError):
        result = None
    return result


def sum_valid_amounts(entries: list[dict[str, Any]], key: str) -> int:
    """Additionne les montants entiers valides associés à key dans entries."""
    total = 0
    for entry in entries:
        try:
            raw_value = entry[key]
            cleaned = raw_value.strip() if isinstance(raw_value, str) else raw_value
            total += int(cleaned)
        except (KeyError, ValueError, TypeError):
            # On ignore uniquement les entrées absentes ou non convertibles.
            continue
    return total
