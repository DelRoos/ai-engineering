"""Exercice : lecture et calculs sécurisés sur des saisies.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/60-lecture-saisie-securisee
"""

from typing import Any


def parse_int_or_default(text: Any, default: int = 0) -> int:
    """Convertit text en entier, ou renvoie default si la conversion échoue."""
    raise NotImplementedError("À toi de jouer : utilise try/except (ValueError, TypeError).")


def safe_unit_price(
    total_amount: float | str,
    quantity: float | str,
) -> float | None:
    """Calcule le prix unitaire arrondi à 2 décimales, ou None en cas d'erreur."""
    raise NotImplementedError(
        "À toi de jouer : attrape ValueError, TypeError et ZeroDivisionError."
    )


def sum_valid_amounts(entries: list[dict[str, Any]], key: str) -> int:
    """Additionne les montants entiers valides associés à key dans entries."""
    raise NotImplementedError(
        "À toi de jouer : ignore les entrées qui lèvent KeyError, ValueError ou TypeError."
    )
