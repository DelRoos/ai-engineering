"""Solution de référence : tester l'appartenance avec in.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

DELIVERY_ZONES = ("sandaga", "plateau", "médina", "ouakam", "parcelles")


def is_delivery_zone(district: str) -> bool:
    """Vérifie si un quartier de Dakar fait partie des zones de livraison.

    Args:
        district: nom du quartier saisi (casse et espaces tolérés).

    Returns:
        True si le quartier nettoyé est dans DELIVERY_ZONES, sinon False.
    """
    cleaned = district.strip().lower()
    # "in" sur un tuple vérifie l'égalité avec l'un des éléments
    return cleaned in DELIVERY_ZONES


def check_promo_code(code: str) -> str:
    """Évalue un code promo saisi par un client.

    Args:
        code: code promotionnel brut.

    Returns:
        "remise 20%" si "VIP" apparaît dans le code nettoyé d'au moins 6 caractères,
        "remise 10%" si "DAKAR" ou "TABASKI" y apparaît,
        sinon "aucune remise".
    """
    cleaned = code.strip().upper()
    if "VIP" in cleaned and len(cleaned) >= 6:
        return "remise 20%"
    if "DAKAR" in cleaned or "TABASKI" in cleaned:
        return "remise 10%"
    return "aucune remise"
