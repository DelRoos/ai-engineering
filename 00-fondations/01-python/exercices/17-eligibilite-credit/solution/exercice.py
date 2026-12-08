"""Solution de référence : combiner des conditions avec and, or et not.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    return is_regular and not has_unpaid_debt and amount > 0 and amount <= 5000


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
    # Les parenthèses garantissent que "not is_vip" s'applique aux deux cas
    return not is_vip and (amount > 20000 or (is_weekend and amount >= 10000))
