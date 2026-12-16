"""Exercice : itérateurs et générateurs au marché de Sandaga.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/52-generateur-ventes-sandaga
"""

from collections.abc import Iterable, Iterator


def take_first_items(iterable: Iterable[int], count: int) -> list[int]:
    """Récupère au plus `count` éléments depuis un itérable avec iter et next."""
    raise NotImplementedError("À toi de jouer : utilise iter() et next() pour prendre count éléments.")


def stream_valid_sales(amounts: Iterable[int], min_amount: int = 0) -> Iterator[int]:
    """Produit un à un les montants strictement supérieurs à `min_amount`."""
    raise NotImplementedError("À toi de jouer : écris un générateur avec yield.")


def sum_discounted_sales(amounts: Iterable[int], discount_rate: float) -> int:
    """Calcule le total des ventes positives après remise via une expression génératrice."""
    raise NotImplementedError("À toi de jouer : utilise sum() avec une expression génératrice.")
