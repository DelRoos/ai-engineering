"""Exercice : tester l'appartenance avec in.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/18-verifier-commande-in
"""

DELIVERY_ZONES = ("sandaga", "plateau", "médina", "ouakam", "parcelles")


def is_delivery_zone(district: str) -> bool:
    """Vérifie si un quartier de Dakar fait partie des zones de livraison.

    Args:
        district: nom du quartier saisi (casse et espaces tolérés).

    Returns:
        True si le quartier nettoyé est dans DELIVERY_ZONES, sinon False.
    """
    raise NotImplementedError("À toi de jouer : teste l'appartenance à DELIVERY_ZONES avec in.")


def check_promo_code(code: str) -> str:
    """Évalue un code promo saisi par un client.

    Args:
        code: code promotionnel brut.

    Returns:
        "remise 20%" si "VIP" apparaît dans le code nettoyé d'au moins 6 caractères,
        "remise 10%" si "DAKAR" ou "TABASKI" y apparaît,
        sinon "aucune remise".
    """
    raise NotImplementedError("À toi de jouer : vérifie les mots-clés dans le code avec in.")
