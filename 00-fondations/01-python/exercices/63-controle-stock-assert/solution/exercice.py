"""Solution de référence : contrôle de stock et invariants avec assert.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def compute_discount_price(unit_price: int, discount_percent: int) -> int:
    """Calcule un prix remisé entier après validation des entrées et invariant."""
    if unit_price < 0:
        raise ValueError("Le prix unitaire ne peut pas être négatif.")
    if not 0 <= discount_percent <= 100:
        raise ValueError("La remise doit être comprise entre 0 et 100 %.")

    final_price = (unit_price * (100 - discount_percent)) // 100
    assert 0 <= final_price <= unit_price, (
        "Invariant violé : le prix remisé doit rester compris entre 0 et le prix initial."
    )
    return final_price


def merge_stock_batches(batches: list[tuple[str, int]]) -> dict[str, int]:
    """Fusionne des lots (produit, quantité) et vérifie que chaque total reste >= 0."""
    assert isinstance(batches, list), "batches doit être une liste de tuples."

    totals: dict[str, int] = {}
    for product, quantity in batches:
        cleaned = product.strip()
        if not cleaned:
            raise ValueError("Le nom d'un produit ne peut pas être vide.")
        if quantity < 0:
            raise ValueError(f"Quantité négative interdite pour {cleaned!r}.")
        totals[cleaned] = totals.get(cleaned, 0) + quantity

    assert all(qty >= 0 for qty in totals.values()), (
        "Invariant violé : aucune quantité cumulée ne peut être négative."
    )
    return totals


def transfer_stock(
    stock: dict[str, int],
    product: str,
    quantity: int,
) -> dict[str, int]:
    """Retire quantity du stock de product dans une nouvelle copie du dictionnaire."""
    if product not in stock:
        raise KeyError(f"Produit inconnu dans le stock : {product!r}")
    if quantity <= 0:
        raise ValueError("La quantité transférée doit être strictement positive.")
    if quantity > stock[product]:
        raise ValueError(
            f"Stock insuffisant pour {product!r} ({stock[product]} disponibles, {quantity} demandés)."
        )

    updated = dict(stock)
    updated[product] -= quantity
    assert updated[product] >= 0, "Invariant violé : le stock ne peut pas devenir négatif."
    return updated
