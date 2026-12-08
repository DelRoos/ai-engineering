"""Solution de référence : choisir parmi plusieurs cas avec match / case.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    match method.strip().lower():
        case "especes" | "espèces":
            return 0
        case "wave":
            return 100
        case "orange_money" | "om":
            return 150
        case "carte":
            return 300
        case _:
            raise ValueError(f"Moyen de paiement inconnu : {method!r}")


def describe_beignet_pack(pack_code: str) -> str:
    """Renvoie le libellé d'un sachet de beignets à partir de son code.

    Args:
        pack_code: code du sachet ("S", "M" ou "L", casse et espaces tolérés).

    Returns:
        La description complète du sachet ou "Format inconnu".
    """
    match pack_code.strip().upper():
        case "S":
            return "Petit sachet (5 beignets) — 500 FCFA"
        case "M":
            return "Sachet moyen (12 beignets) — 1000 FCFA"
        case "L":
            return "Grand sachet (25 beignets) — 2000 FCFA"
        case _:
            return "Format inconnu"
