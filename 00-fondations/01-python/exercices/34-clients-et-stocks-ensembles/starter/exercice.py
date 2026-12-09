"""Exercice : clients et stocks avec des ensembles.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/34-clients-et-stocks-ensembles
"""


def unique_items(items: list[str]) -> set[str]:
    """Renvoie l'ensemble des libellés uniques et non vides après nettoyage.

    Args:
        items: liste brute de libellés (pouvant contenir des doublons ou des espaces).

    Returns:
        Un ensemble (set) de chaînes nettoyées et non vides.
    """
    raise NotImplementedError("À toi de jouer : nettoie chaque élément et ajoute-le à un set.")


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
    raise NotImplementedError("À toi de jouer : utilise & et - sur des ensembles.")


def combined_catalog(market_a: set[str], market_b: set[str]) -> list[str]:
    """Réunit les produits de deux marchés et renvoie la liste triée sans doublon.

    Args:
        market_a: ensemble des produits du premier marché.
        market_b: ensemble des produits du second marché.

    Returns:
        La liste triée par ordre alphabétique de l'union des deux ensembles.
    """
    raise NotImplementedError("À toi de jouer : calcule l'union et trie le résultat.")
