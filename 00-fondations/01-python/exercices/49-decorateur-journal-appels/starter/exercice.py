"""Exercice : compter et valider des appels avec des décorateurs.

Complète les fonctions et décorateurs ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/49-decorateur-journal-appels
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
    raise NotImplementedError("À toi de jouer : crée wrapper avec @functools.wraps(func) et wrapper.calls = 0.")


def ensure_positive_amount(func: Callable[..., float]) -> Callable[..., float]:
    """Décorateur qui vérifie que le premier argument positionnel est > 0.

    Args:
        func: fonction prenant un montant numérique comme premier argument.

    Returns:
        Fonction enveloppée qui lève ValueError si le montant est <= 0 ou absent.
    """
    raise NotImplementedError("À toi de jouer : vérifie args[0] > 0 avant d'appeler func(*args, **kwargs).")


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
    # Contrôle fourni. Garde ces lignes.
    if rate < 0:
        raise ValueError("Le taux de frais ne peut pas être négatif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule round(amount * (1 + rate), 2).")
