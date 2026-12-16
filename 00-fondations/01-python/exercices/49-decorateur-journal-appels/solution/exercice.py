"""Solution de référence : compter et valider des appels avec des décorateurs.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

import functools
from collections.abc import Callable


def count_calls(func: Callable[..., object]) -> Callable[..., object]:
    """Décorateur qui compte le nombre d'appels à une fonction via l'attribut .calls.

    Args:
        func: fonction à décorer.

    Returns:
        Fonction enveloppée possédant un attribut entier `calls`.
    """

    @functools.wraps(func)
    def wrapper(*args: object, **kwargs: object) -> object:
        wrapper.calls += 1  # type: ignore[attr-defined]
        return func(*args, **kwargs)

    wrapper.calls = 0  # type: ignore[attr-defined]
    return wrapper


def ensure_positive_amount(func: Callable[..., float]) -> Callable[..., float]:
    """Décorateur qui vérifie que le premier argument positionnel est > 0.

    Args:
        func: fonction prenant un montant numérique comme premier argument.

    Returns:
        Fonction enveloppée qui lève ValueError si le montant est <= 0 ou absent.
    """

    @functools.wraps(func)
    def wrapper(*args: object, **kwargs: object) -> float:
        if not args:
            raise ValueError("Le montant doit être fourni en premier argument.")
        amount = args[0]
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        return func(*args, **kwargs)

    return wrapper


@count_calls
@ensure_positive_amount
def apply_transfer_fee(amount: float, rate: float = 0.02) -> float:
    """Calcule le montant total d'un transfert mobile money avec frais.

    Args:
        amount: montant envoyé (strictement positif).
        rate: taux de frais (par défaut 0.02, soit 2 %).

    Returns:
        Montant total arrondi à 2 décimales.

    Raises:
        ValueError: si amount <= 0 ou si rate < 0.
    """
    if rate < 0:
        raise ValueError("Le taux de frais ne peut pas être négatif.")
    return round(amount * (1 + rate), 2)
