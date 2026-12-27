"""Caisse d'entraide d'un atelier de couture (règles fictives).

Version fausse : les raisons des deux refus de montant sont inversées.
"""

NOTE_VALUE = 500


class NotEnoughMoneyError(Exception):
    """La caisse ne contient pas assez d'argent."""


def withdraw(fund, amount):
    """Retire amount FCFA de la caisse et renvoie le nouveau solde.

    fund est un dictionnaire : "balance" est le solde en FCFA,
    "withdrawals" est la liste des retraits déjà faits.
    """
    if amount <= 0:
        raise ValueError("montant refusé : il doit être un multiple de 500 FCFA")
    if amount % NOTE_VALUE != 0:
        raise ValueError("montant refusé : il doit être plus grand que 0 FCFA")
    if amount > fund["balance"]:
        raise NotEnoughMoneyError(
            f"solde insuffisant : {fund['balance']} FCFA en caisse"
        )
    fund["balance"] -= amount
    fund["withdrawals"].append(amount)
    return fund["balance"]
