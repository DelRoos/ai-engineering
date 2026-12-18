"""Exercice : fiches de récolte avec namedtuple et comparaison de séquences.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/40-fiches-recolte-namedtuple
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
    # Contrôles fournis. Garde ces lignes.
    if not product:
        raise ValueError("Le nom du produit ne peut pas être vide.")
    if kg < 0 or price_per_kg < 0:
        raise ValueError("La masse et le prix au kg doivent être positifs ou nuls.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : valide les entrées puis renvoie Harvest(...).")


def total_harvest_value(harvests: list[Harvest]) -> int:
    """Calcule la valeur totale en FCFA d'une liste de récoltes.

    Args:
        harvests: liste de fiches Harvest.

    Returns:
        Somme des produits kg * price_per_kg.
    """
    raise NotImplementedError("À toi de jouer : additionne h.kg * h.price_per_kg.")


def compare_batches(batch_a: list[int] | tuple[int, ...], batch_b: list[int] | tuple[int, ...]) -> int:
    """Compare lexicographiquement deux séquences numériques (listes ou tuples).

    Args:
        batch_a: première séquence d'entiers.
        batch_b: seconde séquence d'entiers.

    Returns:
        -1 si batch_a < batch_b, 0 si égales, 1 si batch_a > batch_b.
    """
    raise NotImplementedError("À toi de jouer : convertis en tuple puis compare.")


def best_ranked_team(teams: list[tuple[int, int, str]]) -> tuple[int, int, str]:
    """Renvoie la meilleure équipe selon l'ordre lexicographique (points, diff_buts, nom).

    Args:
        teams: liste non vide de tuples (points, goal_diff, name).

    Returns:
        Le tuple maximal selon la comparaison de séquences.

    Raises:
        ValueError: si teams est vide.
    """
    # Contrôles fournis. Garde ces lignes.
    if not teams:
        raise ValueError("La liste des équipes ne peut pas être vide.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : vérifie que teams n'est pas vide puis utilise max().")
