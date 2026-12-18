"""Exercice : regrouper des colis avec defaultdict.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/39-grouper-colis-defaultdict
"""

from collections import defaultdict


def group_parcels_by_city(parcels: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Regroupe les identifiants de colis par ville de destination.

    Args:
        parcels: liste de couples (ville, id_colis).

    Returns:
        Dictionnaire associant chaque ville à la liste de ses identifiants de colis.
    """
    raise NotImplementedError("À toi de jouer : utilise defaultdict(list).")


def sum_weights_by_category(items: list[tuple[str, int]]) -> dict[str, int]:
    """Additionne les poids (en kg) par catégorie de produit.

    Args:
        items: liste de couples (categorie, poids).

    Returns:
        Dictionnaire associant chaque catégorie à son poids total.

    Raises:
        ValueError: si un poids est strictement négatif.
    """
    for category, weight in items:
        if weight < 0:
            raise ValueError(f"Poids négatif interdit pour {category} : {weight}.")
    raise NotImplementedError("À toi de regrouper les poids.")


def unique_senders_by_city(records: list[tuple[str, str]]) -> dict[str, set[str]]:
    """Recense l'ensemble des expéditeurs uniques par ville.

    Args:
        records: liste de couples (ville, expediteur).

    Returns:
        Dictionnaire associant chaque ville à l'ensemble de ses expéditeurs.
    """
    raise NotImplementedError("À toi de jouer : utilise defaultdict(set).")
