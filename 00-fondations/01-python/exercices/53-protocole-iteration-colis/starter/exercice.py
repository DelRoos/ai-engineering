"""Exercice : protocole d'itération pour les colis à Bobo-Dioulasso.

Complète les classes ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/53-protocole-iteration-colis
"""

from collections.abc import Iterator


class ParcelIterator:
    """Itérateur produisant les numéros de colis de `start` à `end` inclus."""

    def __init__(self, start: int, end: int) -> None:
        raise NotImplementedError("À toi de jouer : initialise start et end.")

    def __iter__(self) -> Iterator[int]:
        raise NotImplementedError("À toi de jouer : renvoie self.")

    def __next__(self) -> int:
        raise NotImplementedError("À toi de jouer : renvoie le numéro suivant ou lève StopIteration.")


class OrderBook:
    """Carnet de commandes ré-itérable ignorant les lignes vides."""

    def __init__(self, orders: list[str]) -> None:
        raise NotImplementedError("À toi de jouer : stocke une copie de orders.")

    def __iter__(self) -> Iterator[str]:
        raise NotImplementedError("À toi de jouer : parcours et nettoie les commandes non vides.")
