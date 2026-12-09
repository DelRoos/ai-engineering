"""Solution de référence : générer des grilles et compter des paires avec des boucles imbriquées.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def format_price_table(rows: int, cols: int, unit_price: int = 100) -> str:
    """Construit une grille de prix sur rows lignes et cols colonnes.

    À la ligne i (1..rows) et colonne j (1..cols), le prix vaut i * j * unit_price.
    Les colonnes sont séparées par un espace et les lignes par '\\n'.

    Args:
        rows: nombre de lignes.
        cols: nombre de colonnes.
        unit_price: prix unitaire en FCFA (100 par défaut).

    Returns:
        La grille formatée, ou "" si rows <= 0 ou cols <= 0.
    """
    if rows <= 0 or cols <= 0:
        return ""

    result = ""
    for row in range(1, rows + 1):
        if row > 1:
            result += "\n"
        for col in range(1, cols + 1):
            if col > 1:
                result += " "
            result += str(row * col * unit_price)
    return result


def count_pair_combinations(max_beignets: int, max_jus: int, target_total: int) -> int:
    """Compte les paires (beignets, jus) dont le prix total vaut target_total.

    Un beignet coûte 100 FCFA et un verre de jus de bissap coûte 250 FCFA.
    Les quantités testées vont de 1 à max_beignets et de 1 à max_jus inclus.

    Args:
        max_beignets: quantité maximale de beignets.
        max_jus: quantité maximale de verres de jus.
        target_total: montant exact recherché en FCFA.

    Returns:
        Le nombre de combinaisons exactes.
    """
    count = 0
    for beignets in range(1, max_beignets + 1):
        for jus in range(1, max_jus + 1):
            if beignets * 100 + jus * 250 == target_total:
                count += 1
    return count
