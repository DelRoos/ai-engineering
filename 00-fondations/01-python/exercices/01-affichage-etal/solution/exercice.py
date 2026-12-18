"""L’affiche change avec le produit, le prix et le stock."""


def format_stall_sign(product: str, price_fcfa: int, quantity: int) -> None:
    """Affiche deux lignes pour chaque produit."""
    print("Produit :", product)
    print("Prix :", price_fcfa, "FCFA | Stock :", quantity)
