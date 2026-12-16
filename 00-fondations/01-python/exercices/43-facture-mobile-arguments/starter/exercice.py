"""Exercice : calculer des commissions mobile money avec des valeurs par défaut.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/43-facture-mobile-arguments
"""


def compute_commission(amount: int, rate: float = 0.015, min_fee: int = 100) -> int:
    """Calcule la commission d'un transfert mobile money.

    Args:
        amount: montant transféré (strictement positif).
        rate: taux de commission décimal (par défaut 0.015, soit 1,5 %).
        min_fee: frais minimum en FCFA (par défaut 100).

    Returns:
        Montant entier de la commission, au moins égal à min_fee.

    Raises:
        ValueError: si amount <= 0, rate < 0 ou min_fee < 0.
    """
    # Contrôles fournis. Garde ces lignes.
    if amount <= 0:
        raise ValueError("Le montant doit être strictement positif.")
    if rate < 0:
        raise ValueError("Le taux ne peut pas être négatif.")
    if min_fee < 0:
        raise ValueError("Les frais minimums ne peuvent pas être négatifs.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : calcule round(amount * rate) avec un minimum de min_fee.")


def build_transfer_label(
    sender: str,
    receiver: str,
    currency: str = "XOF",
    urgent: bool = False,
) -> str:
    """Construit le libellé d'un transfert d'argent.

    Args:
        sender: nom de l'expéditeur.
        receiver: nom du destinataire.
        currency: code devise (par défaut 'XOF').
        urgent: indique si le transfert est prioritaire (par défaut False).

    Returns:
        Libellé formaté avec ou sans préfixe [URGENT].
    """
    raise NotImplementedError("À toi de jouer : formate le libellé selon la devise et urgent.")


def total_with_fees(
    amounts: list[int],
    rate: float = 0.015,
    min_fee: int = 100,
) -> int:
    """Calcule le total à encaisser (montants + commissions) pour une liste de transferts.

    Args:
        amounts: liste des montants transférés (chacun strictement positif).
        rate: taux de commission transmis à compute_commission.
        min_fee: frais minimum transmis à compute_commission.

    Returns:
        Somme totale des montants et de leurs commissions.

    Raises:
        ValueError: si un montant est inférieur ou égal à 0, ou si rate/min_fee < 0.
    """
    # Contrôles fournis. Garde ces lignes.
    if rate < 0:
        raise ValueError("Le taux ne peut pas être négatif.")
    if min_fee < 0:
        raise ValueError("Les frais minimums ne peuvent pas être négatifs.")
    for amount in amounts:
        if amount <= 0:
            raise ValueError("Chaque montant doit être strictement positif.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : additionne chaque montant et sa commission.")
