"""Exercice : bilan de la journée et copie de prix.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/27-bilan-journee-liste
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
    # Contrôles fournis. Garde ces lignes.
    if not amounts:
        raise ValueError("La liste des ventes ne doit pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : utilise len, min, max et sum.")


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
    # Contrôles fournis. Garde ces lignes.
    if discount < 0:
        raise ValueError("La réduction ne peut pas être négative.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : copie la liste avant de baisser les prix.")
