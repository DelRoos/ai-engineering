"""Solution de référence : fiches de récolte avec namedtuple et comparaison de séquences.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from collections import namedtuple

Harvest = namedtuple("Harvest", ["product", "kg", "price_per_kg"])


def create_harvest(product: str, kg: int, price_per_kg: int) -> Harvest:
    """Crée une fiche de récolte validée.

    Args:
        product: nom du produit récolté.
        kg: masse en kilogrammes (positive ou nulle).
        price_per_kg: prix par kilogramme en FCFA (positif ou nul).

    Returns:
        Un namedtuple Harvest(product, kg, price_per_kg).

    Raises:
        ValueError: si product est vide, ou si kg < 0 ou price_per_kg < 0.
    """
    if not product:
        raise ValueError("Le nom du produit ne peut pas être vide.")
    if kg < 0 or price_per_kg < 0:
        raise ValueError("La masse et le prix au kg doivent être positifs ou nuls.")

    return Harvest(product=product, kg=kg, price_per_kg=price_per_kg)


def total_harvest_value(harvests: list[Harvest]) -> int:
    """Calcule la valeur totale en FCFA d'une liste de récoltes.

    Args:
        harvests: liste de fiches Harvest.

    Returns:
        Somme des produits kg * price_per_kg.
    """
    return sum(item.kg * item.price_per_kg for item in harvests)


def compare_batches(batch_a: list[int] | tuple[int, ...], batch_b: list[int] | tuple[int, ...]) -> int:
    """Compare lexicographiquement deux séquences numériques (listes ou tuples).

    Args:
        batch_a: première séquence d'entiers.
        batch_b: seconde séquence d'entiers.

    Returns:
        -1 si batch_a < batch_b, 0 si égales, 1 si batch_a > batch_b.
    """
    # On convertit en tuple pour pouvoir comparer indifféremment list et tuple
    seq_a = tuple(batch_a)
    seq_b = tuple(batch_b)
    if seq_a < seq_b:
        return -1
    if seq_a > seq_b:
        return 1
    return 0


def best_ranked_team(teams: list[tuple[int, int, str]]) -> tuple[int, int, str]:
    """Renvoie la meilleure équipe selon l'ordre lexicographique (points, diff_buts, nom).

    Args:
        teams: liste non vide de tuples (points, goal_diff, name).

    Returns:
        Le tuple maximal selon la comparaison de séquences.

    Raises:
        ValueError: si teams est vide.
    """
    if not teams:
        raise ValueError("La liste des équipes ne peut pas être vide.")

    return max(teams)
