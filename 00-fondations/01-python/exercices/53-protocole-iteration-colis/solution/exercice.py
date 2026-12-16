"""Solution de référence : protocole d'itération pour les colis à Bobo-Dioulasso.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from collections.abc import Iterator


class ParcelIterator:
    """Itérateur produisant les numéros de colis de `start` à `end` inclus."""

    def __init__(self, start: int, end: int) -> None:
        self.current = start
        self.end = end

    def __iter__(self) -> Iterator[int]:
        # Un itérateur doit toujours se renvoyer lui-même dans __iter__.
        return self

    def __next__(self) -> int:
        if self.current > self.end:
            raise StopIteration
        value = self.current
        self.current += 1
        return value


class OrderBook:
    """Carnet de commandes ré-itérable ignorant les lignes vides."""

    def __init__(self, orders: list[str]) -> None:
        # On copie la liste pour éviter les modifications externes inattendues.
        self._orders = list(orders)

    def __iter__(self) -> Iterator[str]:
        # Chaque appel à iter(book) crée un nouveau générateur.
        for order in self._orders:
            cleaned = order.strip()
            if cleaned:
                yield cleaned
