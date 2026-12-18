"""Exercice : réparer le script du cahier de ventes.

Complète la fonction ci-dessous sans SyntaxError ni NameError, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/04-corriger-erreurs
"""


def compute_daily_report(vendor_name: str, morning_sales: int, afternoon_sales: int) -> str:
    """Calcule le total de la journée et renvoie la ligne de rapport formatée.

    Args:
        vendor_name: prénom de la vendeuse ou du vendeur.
        morning_sales: ventes du matin en FCFA.
        afternoon_sales: ventes de l'après-midi en FCFA.

    Returns:
        Une phrase résumant le total journalier et le détail matin / après-midi.
    """
    # Écris ici le calcul corrigé dans total.
    total = None
    # Le cadre fourni met en forme le résultat.
    return f"{vendor_name} : {total} FCFA (matin {morning_sales}, après-midi {afternoon_sales})"
