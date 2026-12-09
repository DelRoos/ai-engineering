"""Solution de référence : clients et stocks avec des ensembles.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def unique_items(items: list[str]) -> set[str]:
    """Renvoie l'ensemble des libellés uniques et non vides après nettoyage.

    Args:
        items: liste brute de libellés (pouvant contenir des doublons ou des espaces).

    Returns:
        Un ensemble (set) de chaînes nettoyées et non vides.
    """
    result: set[str] = set()
    for item in items:
        cleaned = item.strip()
        if cleaned:
            result.add(cleaned)
    return result


def loyal_and_new_clients(
    day1: list[str], day2: list[str]
) -> tuple[set[str], set[str]]:
    """Identifie les clients fidèles (présents les deux jours) et les nouveaux du jour 2.

    Args:
        day1: noms des clients du jour 1.
        day2: noms des clients du jour 2.

    Returns:
        Un tuple (fideles, nouveaux_jour_2) où :
        - fideles est l'intersection de day1 et day2 ;
        - nouveaux_jour_2 est la différence day2 - day1.
    """
    set1 = set(day1)
    set2 = set(day2)
    loyal = set1 & set2
    new_clients = set2 - set1
    return (loyal, new_clients)


def combined_catalog(market_a: set[str], market_b: set[str]) -> list[str]:
    """Réunit les produits de deux marchés et renvoie la liste triée sans doublon.

    Args:
        market_a: ensemble des produits du premier marché.
        market_b: ensemble des produits du second marché.

    Returns:
        La liste triée par ordre alphabétique de l'union des deux ensembles.
    """
    # L'opérateur | calcule l'union de deux ensembles
    return sorted(market_a | market_b)
