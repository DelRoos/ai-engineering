"""Solution de référence : combiner des itinéraires et des équipes avec itertools.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from itertools import chain, combinations, islice, product


def merge_routes(routes: list[list[str]]) -> list[str]:
    """Enchaîne plusieurs tournées en une seule liste plate de villes.

    Args:
        routes: liste de tournées (listes de noms de villes).

    Returns:
        Liste unique contenant toutes les villes dans l'ordre.
    """
    return list(chain.from_iterable(routes))


def driver_pairs(drivers: list[str]) -> list[tuple[str, str]]:
    """Génère tous les binômes possibles de chauffeurs, sans ordre ni répétition.

    Args:
        drivers: liste des noms de chauffeurs.

    Returns:
        Liste de tuples (chauffeur_1, chauffeur_2).
    """
    if len(set(drivers)) != len(drivers):
        raise ValueError("Chaque chauffeur doit avoir un identifiant unique.")
    return list(combinations(drivers, 2))


def schedule_slots(vehicles: list[str], periods: list[str]) -> list[tuple[str, str]]:
    """Construit toutes les paires (véhicule, créneau) possibles.

    Args:
        vehicles: liste des véhicules disponibles.
        periods: liste des créneaux horaires.

    Returns:
        Produit cartésien sous forme de liste de tuples (vehicule, creneau).
    """
    return list(product(vehicles, periods))


def first_n_deliveries(routes: list[list[str]], n: int) -> list[str]:
    """Extrait les n premières livraisons en parcourant les tournées à la suite.

    Args:
        routes: liste de tournées (listes de destinations).
        n: nombre maximal de livraisons à extraire (positif ou nul).

    Returns:
        Liste d'au plus n destinations.

    Raises:
        ValueError: si n < 0.
    """
    if n < 0:
        raise ValueError("Le nombre n ne peut pas être négatif.")

    return list(islice(chain.from_iterable(routes), n))
