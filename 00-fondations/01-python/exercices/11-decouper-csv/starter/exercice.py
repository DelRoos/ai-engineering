"""Exercice : découper et recomposer une ligne CSV.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/11-decouper-csv
"""


def normalize_csv_line(raw_line: str) -> str:
    """Normalise une ligne de vente séparée par des points-virgules.

    Attend exactement 3 champs : produit ; prix ; quantité.
    Nettoie chaque champ avec strip() et les recombine avec une virgule.

    Args:
        raw_line: ligne brute (ex. "  beignet ; 100 ; 12 ").

    Returns:
        La ligne normalisée séparée par des virgules (ex. "beignet,100,12").

    Raises:
        ValueError: si la ligne ne contient pas exactement 3 champs ou si un champ est vide.
    """
    raise NotImplementedError("À toi de jouer : découpe avec split(';') et recolle avec join().")


def format_sale_summary(raw_line: str) -> str:
    """Lit une ligne de vente et renvoie un résumé avec le montant total.

    Args:
        raw_line: ligne contenant produit;prix;quantite (ex. "bissap;500;4").

    Returns:
        Une chaîne de la forme "produit | prix | quantite | total".

    Raises:
        ValueError: si le format est invalide ou si prix/quantité ne sont pas des entiers >= 0.
    """
    raise NotImplementedError("À toi de jouer : calcule le total et assemble le résumé avec ' | '.join(...).")
