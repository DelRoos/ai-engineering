"""Caisse d'entraide d'un atelier de couture (règles fictives).

Version fausse : aucun refus.
"""

NOTE_VALUE = 500


class NotEnoughMoneyError(Exception):
    """La caisse ne contient pas assez d'argent."""


def withdraw(fund, amount):
    """Retire amount FCFA de la caisse et renvoie le nouveau solde.

    fund est un dictionnaire : "balance" est le solde en FCFA,
    "withdrawals" est la liste des retraits déjà faits.
    """
    fund["balance"] -= amount
    fund["withdrawals"].append(amount)
    return fund["balance"]
