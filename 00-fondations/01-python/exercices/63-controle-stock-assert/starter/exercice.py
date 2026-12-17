"""Exercice : contrôle de stock et invariants avec assert.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/63-controle-stock-assert
"""


def compute_discount_price(unit_price: int, discount_percent: int) -> int:
    """Calcule un prix remisé entier après validation des entrées et invariant."""
    raise NotImplementedError(
        "À toi de jouer : valide avec ValueError puis vérifie l'invariant avec assert."
    )


def merge_stock_batches(batches: list[tuple[str, int]]) -> dict[str, int]:
    """Fusionne des lots (produit, quantité) et vérifie que chaque total reste >= 0."""
    raise NotImplementedError(
        "À toi de jouer : vérifie le type avec assert, valide chaque lot avec ValueError."
    )


def transfer_stock(
    stock: dict[str, int],
    product: str,
    quantity: int,
) -> dict[str, int]:
    """Retire quantity du stock de product dans une nouvelle copie du dictionnaire."""
    raise NotImplementedError(
        "À toi de jouer : gère KeyError/ValueError et retourne une nouvelle copie."
    )
