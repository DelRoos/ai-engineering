"""Exercice : combiner des conditions avec and, or et not.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/17-eligibilite-credit
"""


def can_buy_on_credit(is_regular: bool, has_unpaid_debt: bool, amount: int) -> bool:
    """Vérifie si un client peut acheter à crédit à l'étal de Fatou.

    Le crédit est autorisé uniquement si le client est un habitué,
    n'a aucune dette impayée, et demande un montant compris entre 1 et 5000 FCFA inclus.

    Args:
        is_regular: True si le client est un habitué.
        has_unpaid_debt: True s'il a déjà une dette impayée.
        amount: montant de l'achat en FCFA.

    Returns:
        True si le crédit est accordé, sinon False.
    """
    raise NotImplementedError("À toi de jouer : combine les conditions avec and et not.")


def needs_manager_approval(amount: int, is_weekend: bool, is_vip: bool) -> bool:
    """Indique si une commande exige l'accord de Fatou.

    L'accord est requis si le client n'est pas VIP et que soit le montant dépasse
    20 000 FCFA, soit c'est le week-end avec un montant d'au moins 10 000 FCFA.

    Args:
        amount: montant de la commande en FCFA.
        is_weekend: True si la commande a lieu le samedi ou le dimanche.
        is_vip: True si le client est VIP.

    Returns:
        True si la validation de Fatou est nécessaire, sinon False.
    """
    raise NotImplementedError("À toi de jouer : utilise not, and, or et des parenthèses.")
