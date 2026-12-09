"""Solution de référence : résumer les ventes et copier une grille de prix.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def sales_summary(amounts: list[int]) -> list[int]:
    """Calcule le nombre de ventes, le minimum, le maximum et le total.

    Args:
        amounts: liste non vide des montants encaissés en FCFA.

    Returns:
        Une liste [nombre, minimum, maximum, total].

    Raises:
        ValueError: si la liste amounts est vide.
    """
    if not amounts:
        raise ValueError("La liste des ventes ne doit pas être vide.")
    return [len(amounts), min(amounts), max(amounts), sum(amounts)]


def apply_promo_copy(prices: list[int], discount: int) -> list[int]:
    """Renvoie une nouvelle liste de prix réduits sans modifier l'originale.

    Args:
        prices: liste des prix initiaux en FCFA.
        discount: réduction à soustraire à chaque prix (>= 0).

    Returns:
        Une nouvelle liste contenant les prix après réduction (au minimum 0).

    Raises:
        ValueError: si discount est négatif.
    """
    if discount < 0:
        raise ValueError("La réduction ne peut pas être négative.")
    # On copie la liste pour ne pas modifier la grille officielle de Fatou
    discounted = prices.copy()
    for index in range(len(discounted)):
        discounted[index] = max(0, discounted[index] - discount)
    return discounted
