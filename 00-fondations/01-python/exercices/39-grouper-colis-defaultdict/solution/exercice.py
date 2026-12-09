"""Solution de référence : regrouper des colis avec defaultdict.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from collections import defaultdict


def group_parcels_by_city(parcels: list[tuple[str, str]]) -> dict[str, list[str]]:
    """Regroupe les identifiants de colis par ville de destination.

    Args:
        parcels: liste de couples (ville, id_colis).

    Returns:
        Dictionnaire associant chaque ville à la liste de ses identifiants de colis.
    """
    grouped: defaultdict[str, list[str]] = defaultdict(list)
    for city, parcel_id in parcels:
        grouped[city].append(parcel_id)
    return dict(grouped)


def sum_weights_by_category(items: list[tuple[str, int]]) -> dict[str, int]:
    """Additionne les poids (en kg) par catégorie de produit.

    Args:
        items: liste de couples (categorie, poids).

    Returns:
        Dictionnaire associant chaque catégorie à son poids total.

    Raises:
        ValueError: si un poids est strictement négatif.
    """
    totals: defaultdict[str, int] = defaultdict(int)
    for category, weight in items:
        if weight < 0:
            raise ValueError(f"Poids négatif interdit pour {category} : {weight}.")
        totals[category] += weight
    return dict(totals)


def unique_senders_by_city(records: list[tuple[str, str]]) -> dict[str, set[str]]:
    """Recense l'ensemble des expéditeurs uniques par ville.

    Args:
        records: liste de couples (ville, expediteur).

    Returns:
        Dictionnaire associant chaque ville à l'ensemble de ses expéditeurs.
    """
    senders: defaultdict[str, set[str]] = defaultdict(set)
    for city, sender in records:
        senders[city].add(sender)
    return dict(senders)
