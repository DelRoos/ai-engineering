"""Exercice : bilan des ventes en parcourant un dictionnaire.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/32-bilan-ventes-parcourir-dict
"""


def total_revenue(sales: dict[str, int]) -> int:
    """Calcule le chiffre d'affaires total à partir des ventes par produit.

    Args:
        sales: dictionnaire {produit: montant_total_fcfa}.

    Returns:
        La somme des montants en FCFA (0 si le dictionnaire est vide).
    """
    raise NotImplementedError("À toi de jouer : parcours sales.values().")


def best_selling_product(sales: dict[str, int]) -> str:
    """Renvoie le nom du produit ayant généré le plus grand montant de ventes.

    En cas d'égalité, renvoie le premier produit rencontré dans le dictionnaire.

    Args:
        sales: dictionnaire non vide {produit: montant_total_fcfa}.

    Returns:
        Le nom du produit le plus rentable.

    Raises:
        ValueError: si le dictionnaire sales est vide.
    """
    # Contrôles fournis. Garde ces lignes.
    if not sales:
        raise ValueError("Le dictionnaire des ventes ne doit pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : parcours sales.items() pour trouver le maximum.")


def filter_above_threshold(sales: dict[str, int], min_amount: int) -> dict[str, int]:
    """Filtre les produits dont le montant des ventes atteint au moins min_amount.

    Args:
        sales: dictionnaire {produit: montant_total_fcfa}.
        min_amount: seuil minimal en FCFA (>= 0).

    Returns:
        Un nouveau dictionnaire contenant uniquement les produits >= min_amount.

    Raises:
        ValueError: si min_amount est négatif.
    """
    # Contrôles fournis. Garde ces lignes.
    if min_amount < 0:
        raise ValueError("Le seuil minimal doit être positif ou nul.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : parcours sales.items() et filtre >= min_amount.")
