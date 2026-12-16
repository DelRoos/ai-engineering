"""Solution de référence : itérateurs et générateurs au marché de Sandaga.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from collections.abc import Iterable, Iterator


def take_first_items(iterable: Iterable[int], count: int) -> list[int]:
    """Récupère au plus `count` éléments depuis un itérable avec iter et next."""
    if count < 0:
        raise ValueError("Le nombre d'éléments doit être positif ou nul.")

    iterator = iter(iterable)
    result: list[int] = []
    # On avance manuellement avec next() jusqu'à atteindre count ou la fin.
    while len(result) < count:
        try:
            result.append(next(iterator))
        except StopIteration:
            break
    return result


def stream_valid_sales(amounts: Iterable[int], min_amount: int = 0) -> Iterator[int]:
    """Produit un à un les montants strictement supérieurs à `min_amount`."""
    for amount in amounts:
        if amount > min_amount:
            yield amount


def sum_discounted_sales(amounts: Iterable[int], discount_rate: float) -> int:
    """Calcule le total des ventes d'au moins 100 FCFA après remise via une expression génératrice."""
    if discount_rate < 0 or discount_rate >= 1:
        raise ValueError("Le taux de remise doit être compris dans [0, 1[.")

    return sum(
        round(amount * (1 - discount_rate))
        for amount in amounts
        if amount >= 100
    )
