"""Solution de référence : réparer le script du cahier de ventes.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    # On additionne les ventes du matin et de l'après-midi, puis on met en forme.
    total_sales = morning_sales + afternoon_sales
    return (
        f"{vendor_name} : {total_sales} FCFA "
        f"(matin {morning_sales}, après-midi {afternoon_sales})"
    )
