"""Exercice : registre de commandes avec des données imbriquées.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/33-registres-commandes-imbriquees
"""


def compute_orders_total(orders: list[dict]) -> int:
    """Calcule le montant total de toutes les commandes en FCFA.

    Chaque commande est un dictionnaire avec les clés :
    'client', 'product', 'quantity', 'unit_price'.

    Args:
        orders: liste de dictionnaires de commandes.

    Returns:
        La somme des (quantity * unit_price) en FCFA.

    Raises:
        ValueError: si une quantité ou un prix unitaire est négatif.
    """
    for order in orders:
        if order["quantity"] < 0 or order["unit_price"] < 0:
            raise ValueError("Une quantité ou un prix est négatif.")
    raise NotImplementedError("À toi de calculer le montant des commandes.")


def aggregate_quantities_by_product(orders: list[dict]) -> dict[str, int]:
    """Regroupe les quantités commandées par nom de produit.

    Args:
        orders: liste de dictionnaires de commandes.

    Returns:
        Un dictionnaire {produit: quantite_totale}.
    """
    raise NotImplementedError("À toi de jouer : cumule les quantités par produit.")


def orders_for_client(orders: list[dict], client: str) -> list[dict]:
    """Renvoie la liste des commandes passées par un client donné.

    Args:
        orders: liste de dictionnaires de commandes.
        client: nom exact du client recherché.

    Returns:
        Une nouvelle liste contenant une copie de chaque commande du client.
    """
    raise NotImplementedError("À toi de jouer : filtre les commandes du client.")
