"""Exercice : choisir parmi plusieurs cas avec match / case.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/19-menu-caisse-match
"""


def get_payment_fee(method: str) -> int:
    """Renvoie les frais fixes en FCFA selon le moyen de paiement.

    Args:
        method: nom ou code du moyen de paiement (espèces, wave, orange_money/om, carte).

    Returns:
        Les frais en FCFA (0, 100, 150 ou 300).

    Raises:
        ValueError: si le moyen de paiement est inconnu.
    """
    # Ajoute les cas connus avant le dernier cas, déjà fourni.
    match method.strip().lower():
        case _:
            raise ValueError("Moyen inconnu. Vérifie les cas placés avant case _.")


def describe_beignet_pack(pack_code: str) -> str:
    """Renvoie le libellé d'un sachet de beignets à partir de son code.

    Args:
        pack_code: code du sachet ("S", "M" ou "L", casse et espaces tolérés).

    Returns:
        La description complète du sachet ou "Format inconnu".
    """
    raise NotImplementedError("À toi de jouer : utilise match/case pour décrire le sachet.")
